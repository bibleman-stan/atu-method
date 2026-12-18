"""Per-tag accuracy of the live BoFM parse (atu-nlp-wiki oversight 2026-12-18, item 2 (b)).

The only per-construction accuracy figures on record (m109, 2026-12-03: relatives 66%, complements 58%)
predate the parse folds. Every shipped seam class reads these labels (2-evidence/seam-classes-parse-tags.md),
so until they are remeasured every parse-dependent count is provisional.

  sample  - 60 tokens per tag (seeded), from readers-bofm data/parses/v0-cache-conllu at HEAD, one packet per
            tag in the private review folder. Line-blind: the reader sees the sentence and the marked dependent
            and head, never a line break. A planted mislabel per packet checks the reader.
  score   - two independent readers per packet; per tag: each reader's accuracy, agreed-correct accuracy with
            a Wilson 95% interval, disagreement rate; the planted items must be caught.

Calibrated in-script: Wilson(50, 60) matches the closed form; sampling is deterministic for a seed.
Usage: py -3 -I 5-machinery/scripts/ud_tag_remeasure.py sample | score
"""
import json
import math
import random
import subprocess
import sys
from pathlib import Path

BOFM = Path(__file__).resolve().parents[2].parent / "readers-bofm"
CONLLU = BOFM / "data" / "parses" / "v0-cache-conllu"
OUT = Path("C:/Users/bibleman/Dropbox/bom-reader-private/reviews/ud-remeasure-2026-12-18")
TAGS = ["acl:relcl", "acl", "ccomp", "advcl", "xcomp", "obl", "obj"]   # acl = acl without a subtype
N, SEED = 60, 20261218
DECOY_LABEL = {"acl:relcl": "obj", "acl": "nsubj", "ccomp": "amod", "advcl": "det", "xcomp": "case", "obl": "nsubj", "obj": "advmod"}


def wilson(k: int, n: int, z: float = 1.96) -> tuple:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def sentences():
    for f in sorted(CONLLU.glob("*.conllu")):
        sent, meta = [], {}
        for line in f.open(encoding="utf-8"):
            line = line.rstrip("\n")
            if not line:
                if sent:
                    yield f.stem, meta, sent
                sent, meta = [], {}
            elif line.startswith("#"):
                if " = " in line:
                    k, v = line[1:].split(" = ", 1)
                    meta[k.strip()] = v
            else:
                cols = line.split("\t")
                if cols[0].isdigit():
                    sent.append(cols)
        if sent:
            yield f.stem, meta, sent


def matches(tag: str, deprel: str) -> bool:
    return deprel == tag if ":" in tag else deprel == tag


def sample():
    head = subprocess.run(["git", "-C", str(BOFM), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    pools = {t: [] for t in TAGS}
    for book, meta, sent in sentences():
        for cols in sent:
            for t in TAGS:
                if matches(t, cols[7]):
                    pools[t].append((book, meta.get("sent_id", "?"), sent, int(cols[0])))
    rng = random.Random(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    for t in TAGS:
        items = rng.sample(pools[t], N)
        decoy_at = rng.randrange(N + 1)
        lines, key = [], {}
        for n, entry in enumerate(items[:decoy_at] + [None] + items[decoy_at:], 1):
            if entry is None:   # planted: a real token from another tag's pool, shown with this packet's tag
                book, sid, sent, i = rng.choice(pools["obj" if t != "obj" else "obl"])
                shown, planted = t, True
            else:
                book, sid, sent, i = entry
                shown, planted = t, False
            dep = sent[i - 1]
            h = int(dep[6])
            words = " ".join(f"[{c[1]}]" if int(c[0]) == i else (f"<{c[1]}>" if int(c[0]) == h else c[1]) for c in sent)
            head_word = sent[h - 1][1] if h > 0 else "ROOT"
            lines.append(f"### {n}\n{words}\n\nDependent [{dep[1]}] ({dep[3]}) attaches to head <{head_word}> as **{shown}**.\n")
            key[str(n)] = {"book": book, "sent_id": sid, "token": i, "form": dep[1], "deprel": dep[7], "head": h,
                           "head_form": head_word, "planted": planted}
        name = t.replace(":", "-")
        (OUT / f"{name}-packet.md").write_text(
            f"# UD label check: {t} ({N + 1} items; live parse, readers-bofm {head})\n\n"
            "For each item: is the dependent in [brackets] correctly attached to the head in <angle brackets> with the "
            "relation shown, under UD English conventions (EWT, UD v2)? Answer per item in JSON: "
            '{"<n>": {"ok": true|false, "label": "<correct relation if not ok>", "head": "<correct head word if the head is wrong, else same>", "note": "<short reason>"}}. '
            "Judge the label and the head; ignore the tag shown on other words. The text is the Book of Mormon (early-modern English register).\n\n"
            + "\n".join(lines), encoding="utf-8")
        (OUT / f"{name}-key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{t}: pool {len(pools[t])}, sampled {N}, planted at {decoy_at + 1}")
    (OUT / "README.md").write_text(f"Sampled {N} per tag from readers-bofm {head} v0-cache-conllu, seed {SEED}. "
                                   "Readers write <tag>-reader-<A|B>.json. Score with ud_tag_remeasure.py score.\n", encoding="utf-8")


def score():
    rows = []
    for t in TAGS:
        name = t.replace(":", "-")
        key = json.loads((OUT / f"{name}-key.json").read_text(encoding="utf-8"))
        rd = {r: json.loads((OUT / f"{name}-reader-{r}.json").read_text(encoding="utf-8")) for r in "AB"
              if (OUT / f"{name}-reader-{r}.json").exists()}
        if len(rd) < 2:
            rows.append(f"{t}: waiting for readers ({sorted(rd)})")
            continue
        real = [n for n, k in key.items() if not k["planted"]]
        planted = [n for n, k in key.items() if k["planted"]]
        caught = all(not rd[r].get(n, {}).get("ok", True) for r in "AB" for n in planted)
        okA = sum(1 for n in real if rd["A"].get(n, {}).get("ok"))
        okB = sum(1 for n in real if rd["B"].get(n, {}).get("ok"))
        both = sum(1 for n in real if rd["A"].get(n, {}).get("ok") and rd["B"].get(n, {}).get("ok"))
        neither = sum(1 for n in real if not rd["A"].get(n, {}).get("ok") and not rd["B"].get(n, {}).get("ok"))
        dis = len(real) - both - neither
        lo, hi = wilson(both, both + neither)
        rows.append(f"{t}: agreed correct {both}/{both + neither} = {both / max(1, both + neither):.0%} "
                    f"(Wilson 95% {lo:.0%}-{hi:.0%}); reader A {okA}/{len(real)}, B {okB}/{len(real)}; "
                    f"disagree {dis}; planted caught by both: {'yes' if caught else 'NO - packet invalid'}")
    print("\n".join(rows))


def calibrate():
    lo, hi = wilson(50, 60)
    # hand-derived from the closed form: p = 50/60, z = 1.96 -> centre 0.81325, half-width 0.09359
    assert abs(lo - 0.7197) < 0.0005 and abs(hi - 0.9068) < 0.0005, (lo, hi)
    assert random.Random(SEED).sample(range(100), 3) == random.Random(SEED).sample(range(100), 3)


if __name__ == "__main__":
    calibrate()
    {"sample": sample, "score": score}[sys.argv[1]]()
