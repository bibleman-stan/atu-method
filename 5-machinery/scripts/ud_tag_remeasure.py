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
import re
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


# ---- participle slice and recall probe (atu-nlp-wiki 2026-12-18, oversight item 4 follow-up) ----
CACHE = BOFM / "data" / "parses" / "v0-cache"
FEATS = BOFM / "data" / "parses" / "v0-feats"
POUT = OUT / "participles"


def cache_sentences():
    """(book, verse, sentence index, tokens, feats) from the live parse and the feats side cache, aligned by
    verse, sentence and token id. tokens: [id, head, deprel, upos, lemma, form, start, end];
    feats: [id, xpos, feats, upos, disagree]."""
    for f in sorted(CACHE.glob("*.json")):
        cache = json.loads(f.read_text(encoding="utf-8"))
        fpath = FEATS / f.name
        feats = json.loads(fpath.read_text(encoding="utf-8")) if fpath.exists() else {}
        for verse, sents in cache.items():
            fs = feats.get(verse, [])
            for si, toks in enumerate(sents):
                ft = {r[0]: r for r in (fs[si] if si < len(fs) else [])}
                yield f.stem, verse, si, toks, ft


def is_participle(ft_row) -> bool:
    return bool(ft_row) and not ft_row[4] and ft_row[2] is not None and re.search(r"VerbForm=(Part|Ger)", ft_row[2]) is not None


def render(toks, dep_id=None, head_id=None, numbered=False):
    out = []
    for t in toks:
        w = t[5]
        if numbered:
            w = f"{w}_{t[0]}"
        if t[0] == dep_id:
            w = f"[{w}]"
        elif t[0] == head_id:
            w = f"<{w}>"
        out.append(w)
    return " ".join(out)


def participle_sample():
    pools = {"acl": [], "advcl": []}
    allsent = []
    for book, verse, si, toks, ft in cache_sentences():
        allsent.append((book, verse, si, toks, ft))
        for t in toks:
            if t[2] in pools and is_participle(ft.get(t[0])):
                pools[t[2]].append((book, verse, si, toks, t[0]))
    rng = random.Random(SEED + 1)
    POUT.mkdir(parents=True, exist_ok=True)
    obj_pool = [(b, v, s, toks, t[0]) for b, v, s, toks, ft in allsent for t in toks if t[2] == "obj"]
    for tag, pool in pools.items():
        items = rng.sample(pool, min(N, len(pool)))
        decoy_at = rng.randrange(len(items) + 1)
        seq = items[:decoy_at] + [None] + items[decoy_at:]
        lines, key = [], {}
        for n, entry in enumerate(seq, 1):
            planted = entry is None
            book, verse, si, toks, tid = rng.choice(obj_pool) if planted else entry
            by = {t[0]: t for t in toks}
            dep = by[tid]
            hid = dep[1]
            lines.append(f"### {n}\n{render(toks, tid, hid)}\n\nDependent [{dep[5]}] attaches to head <{by[hid][5] if hid else 'ROOT'}> as **{tag}**.\n")
            key[str(n)] = {"book": book, "verse": verse, "sent": si, "token": tid, "deprel": dep[2], "head": hid, "planted": planted}
        (POUT / f"part-{tag}-packet.md").write_text(
            f"# UD label check: {tag} on participle heads ({len(seq)} items; live parse)\n\n"
            "Each dependent is a participle (-ing or past participle form). Is it correctly attached to the head in <angle brackets> with the relation shown, "
            "under UD English (EWT, UD v2)? acl = the participle clause modifies a noun; advcl = it modifies a verb or clause; it might also be amod, xcomp, conj, "
            'a main verb, etc. Answer in JSON: {"<n>": {"ok": true|false, "label": "<correct relation>", "head": "<correct head word>", "note": "<short reason>"}}. '
            "The text is the Book of Mormon (early-modern English).\n\n" + "\n".join(lines), encoding="utf-8")
        (POUT / f"part-{tag}-key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"participle {tag}: pool {len(pool)}, sampled {len(items)}, planted at {decoy_at + 1}")
    # recall probe: sentences sampled by text, readers mark every participle clause
    cand = [s for s in allsent if len(s[3]) >= 8]
    picked = rng.sample(cand, N)
    lines, key = [], {}
    for n, (book, verse, si, toks, ft) in enumerate(picked, 1):
        lines.append(f"### {n}\n{render(toks, numbered=True)}\n")
        key[str(n)] = {"book": book, "verse": verse, "sent": si,
                       "parse": {str(t[0]): [t[2], t[1]] for t in toks},
                       "participles": [t[0] for t in toks if is_participle(ft.get(t[0]))]}
    (POUT / "recall-packet.md").write_text(
        f"# Participle clauses: mark every one ({N} sentences)\n\n"
        "Each word carries its number (word_7). In each sentence, find EVERY participle clause: a participle (-ing form, or a past participle) "
        "that heads a clause of its own (not part of a verb phrase with an auxiliary such as 'was going' or 'had seen', and not a plain adjective). "
        "For each, give the participle's number, whether the clause describes a noun (acl) or the verb/clause (advcl), and the number of the word it attaches to. "
        'Answer in JSON: {"<sentence n>": [{"tok": <number>, "kind": "acl"|"advcl", "head": <number>}, ...]} - an empty list where there is none. '
        "The text is the Book of Mormon (early-modern English).\n\n" + "\n".join(lines), encoding="utf-8")
    (POUT / "recall-key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"recall: {N} sentences from {len(cand)}")


def participle_score():
    rows = []
    for tag in ("acl", "advcl"):
        key = json.loads((POUT / f"part-{tag}-key.json").read_text(encoding="utf-8"))
        rd = {r: json.loads((POUT / f"part-{tag}-reader-{r}.json").read_text(encoding="utf-8")) for r in "AB"
              if (POUT / f"part-{tag}-reader-{r}.json").exists()}
        if len(rd) < 2:
            rows.append(f"participle {tag}: waiting ({sorted(rd)})"); continue
        real = [n for n, k in key.items() if not k["planted"]]
        planted = [n for n, k in key.items() if k["planted"]]
        both = sum(1 for n in real if rd["A"][n]["ok"] and rd["B"][n]["ok"])
        neither = sum(1 for n in real if not rd["A"][n]["ok"] and not rd["B"][n]["ok"])
        caught = all(not rd[r][n]["ok"] for r in "AB" for n in planted)
        lo, hi = wilson(both, both + neither)
        rows.append(f"participle {tag}: agreed correct {both}/{both + neither} = {both / max(1, both + neither):.0%} (Wilson {lo:.0%}-{hi:.0%}); "
                    f"disagree {len(real) - both - neither}; planted caught: {'yes' if caught else 'NO'}")
    key = json.loads((POUT / "recall-key.json").read_text(encoding="utf-8"))
    rd = {r: json.loads((POUT / f"recall-reader-{r}.json").read_text(encoding="utf-8")) for r in "AB"
          if (POUT / f"recall-reader-{r}.json").exists()}
    if len(rd) < 2:
        rows.append(f"recall: waiting ({sorted(rd)})")
    else:
        agreed = []
        for n, k in key.items():
            a = {(int(c["tok"]), c["kind"]): c for c in rd["A"].get(n, [])}
            b = {(int(c["tok"]), c["kind"]): c for c in rd["B"].get(n, [])}
            for tk in a.keys() & b.keys():
                agreed.append((n, tk, a[tk]["head"], b[tk]["head"], k["parse"].get(str(tk[0]))))
        lab = sum(1 for n, (tok, kind), ha, hb, p in agreed if p and p[0] == kind)
        full = sum(1 for n, (tok, kind), ha, hb, p in agreed if p and p[0] == kind and int(ha) == int(hb) == int(p[1]))
        lo, hi = wilson(lab, len(agreed))
        flo, fhi = wilson(full, len(agreed))
        rows.append(f"recall: {len(agreed)} participle clauses marked by both readers; the parse gives the same label to {lab} = "
                    f"{lab / max(1, len(agreed)):.0%} (Wilson {lo:.0%}-{hi:.0%}), label and head {full} = {full / max(1, len(agreed)):.0%} (Wilson {flo:.0%}-{fhi:.0%})")
    print("\n".join(rows))


# ---- recall probe at size (atu-nlp-wiki 2026-12-18): 200 sentences by text, conj and copula heads allowed ----
ROUT = OUT / "recall200"
RECALL_N, RECALL_PACKETS = 200, 4


def recall_sample():
    allsent = [s for s in cache_sentences() if len(s[3]) >= 8]
    rng = random.Random(SEED + 2)
    picked = rng.sample(allsent, RECALL_N)
    ROUT.mkdir(parents=True, exist_ok=True)
    per = RECALL_N // RECALL_PACKETS
    for p in range(RECALL_PACKETS):
        lines, key = [], {}
        for n, (book, verse, si, toks, ft) in enumerate(picked[p * per:(p + 1) * per], 1):
            lines.append(f"### {n}\n{render(toks, numbered=True)}\n")
            key[str(n)] = {"book": book, "verse": verse, "sent": si, "parse": {str(t[0]): [t[2], t[1]] for t in toks}}
        (ROUT / f"recall-{p + 1}-packet.md").write_text(
            f"# Participle clauses: mark every one ({per} sentences, packet {p + 1} of {RECALL_PACKETS})\n\n"
            "Each word carries its number (word_7). In each sentence, find EVERY participle clause: a participle (-ing form, or a past "
            "participle) heading a clause of its own - not part of a verb phrase with an auxiliary ('was going', 'had seen'), not a plain "
            "adjective ('broken hearts'), not an -ing noun ('the cursing'). For each give, in UD English (EWT, UD v2) terms:\n"
            "- tok: the clause's head word number. Usually the participle; but for 'being' + a noun or adjective, give the noun or "
            "adjective (UD makes 'being' its copula).\n"
            "- kind: acl (the clause describes a noun), advcl (it modifies a verb or clause), or conj (it is coordinated with an "
            "earlier participle clause, as in 'astonished and struck').\n"
            "- head: the number of the word it attaches to (for conj, the earlier participle clause's head).\n"
            'Answer in JSON: {"<sentence n>": [{"tok": <n>, "kind": "acl"|"advcl"|"conj", "head": <n>}, ...]} - an empty list where '
            "there is none. The text is the Book of Mormon (early-modern English).\n\n" + "\n".join(lines), encoding="utf-8")
        (ROUT / f"recall-{p + 1}-key.json").write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"recall200: {RECALL_N} sentences from {len(allsent)} in {RECALL_PACKETS} packets")


def recall_score():
    agreed, waiting = [], []
    for p in range(1, RECALL_PACKETS + 1):
        key = json.loads((ROUT / f"recall-{p}-key.json").read_text(encoding="utf-8"))
        rd = {r: json.loads((ROUT / f"recall-{p}-reader-{r}.json").read_text(encoding="utf-8")) for r in "AB"
              if (ROUT / f"recall-{p}-reader-{r}.json").exists()}
        if len(rd) < 2:
            waiting.append(p); continue
        for n, k in key.items():
            a = {(int(c["tok"]), c["kind"]): int(c["head"]) for c in rd["A"].get(n, [])}
            b = {(int(c["tok"]), c["kind"]): int(c["head"]) for c in rd["B"].get(n, [])}
            for tk in a.keys() & b.keys():
                agreed.append((p, n, tk, a[tk], b[tk], k["parse"].get(str(tk[0]))))
    if waiting:
        print(f"recall200: waiting for packets {waiting}")
        return
    lab = [x for x in agreed if x[5] and x[5][0] == x[2][1]]
    full = [x for x in lab if x[3] == x[4] == x[5][1]]
    lo, hi = wilson(len(lab), len(agreed))
    flo, fhi = wilson(len(full), len(agreed))
    print(f"recall200: {len(agreed)} participle clauses both readers marked; parse gives the same label to {len(lab)} = "
          f"{len(lab) / max(1, len(agreed)):.0%} (Wilson {lo:.0%}-{hi:.0%}); label and head {len(full)} = "
          f"{len(full) / max(1, len(agreed)):.0%} (Wilson {flo:.0%}-{fhi:.0%})")
    for p, n, (tok, kind), ha, hb, par in agreed:
        if not (par and par[0] == kind):
            print(f"  miss: packet {p} s{n} tok{tok} readers {kind}->{ha} | parse {par}")


if __name__ == "__main__":
    calibrate()
    {"sample": sample, "score": score, "participle": participle_sample, "participle-score": participle_score,
     "recall": recall_sample, "recall-score": recall_score}[sys.argv[1]]()
