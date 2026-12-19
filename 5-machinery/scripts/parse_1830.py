"""Machine parse of the 1830 base text: no hand corrections, one file per book (m219 step 3, the raw parse).

The method is the live parse's own (readers-bofm bofm_generate._build_parses): Stanza splits each verse into sentences and
words, archaic_normalize gives the parser a modern form of each word, and the parse is mapped back onto the printed words
with their character offsets in the verse. The text comes only from build_1830_base.py's folder, checked against its
manifest. A verse has the same shape as in v0-cache: [[id, head, deprel, upos, lemma, form, start, end], ...] by sentence.

Every word of words.tsv must be covered by parser tokens inside one verse, or the run stops: later layers are keyed to
words.tsv (atu-nlp-wiki admin/layers-plan.md). Nothing is written to readers-bofm.

Usage, with readers-bofm's python (it holds Stanza):
  python -B -s 5-machinery/scripts/parse_1830.py --base DIR --out DIR [--threads N] [book ...]
"""
import argparse
import csv
import hashlib
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
READER = HUB.parent / "readers-bofm" / "5-machinery" / "scripts"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verses_of(path):
    """[("c:v", text)] from a base file: a reference line, the verse on the next line, a blank line."""
    out = []
    for block in path.read_text(encoding="utf-8").strip().split("\n\n"):
        ref, text = block.split("\n", 1)
        assert "\n" not in text, f"{ref}: more than one line"
        out.append((ref.rsplit(" ", 1)[1], text))
    return out


def uncovered(words, sents):
    """Words (start, end) whose characters are not all inside parser tokens."""
    chars = set()
    for s in sents:
        for t in s:
            chars.update(range(t[6], t[7]))
    return [w for w in words if not set(range(w[0], w[1])) <= chars]


def calibrate():
    toks = [[[1, 0, "root", "VERB", "go", "went", 0, 4], [2, 1, "advmod", "ADV", "away", "away", 5, 9]]]
    assert uncovered([(0, 4), (5, 9)], toks) == []
    assert uncovered([(0, 4), (5, 9), (10, 14)], toks) == [(10, 14)], "a word no token covers was missed"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("books", nargs="*")
    a = ap.parse_args()
    calibrate()
    base, out = Path(a.base).resolve(), Path(a.out).resolve()
    if any((p / ".git").exists() for p in [out, *out.parents]):
        raise SystemExit("refused: the output folder is inside a repository (w272: nothing publishes until Stan has seen it)")
    man = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    bad = [f for f, h in man["sha256"].items() if sha(base / f) != h]
    if bad:
        raise SystemExit(f"refused: these base files do not match the manifest: {bad}")
    import stanza
    import torch
    torch.set_num_threads(a.threads)
    sys.path.insert(0, str(READER))
    from archaic_normalize import normalize
    tok = stanza.Pipeline("en", processors="tokenize", verbose=False, download_method=None)
    parse = stanza.Pipeline("en", processors="tokenize,pos,lemma,depparse", tokenize_pretokenized=True, verbose=False,
                            download_method=None)
    words = defaultdict(list)
    with (base / "words.tsv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            words[r["book"], r["verse"]].append((int(r["start"]), int(r["end"])))
    out.mkdir(parents=True, exist_ok=True)
    tot = {"verses": 0, "sentences": 0, "tokens": 0}
    for path in sorted(base.glob("*.txt")):
        if a.books and path.stem not in a.books:
            continue
        t0, name, verses = time.time(), path.stem.replace("_", " "), verses_of(path)
        split, flat = [], []
        for _, text in verses:
            ss = [s.words for s in tok(text).sentences if s.words]
            split.append(ss)
            flat += [[normalize(w.text) for w in ws] for ws in ss]
        done = iter(parse(flat).sentences)
        book = {}
        for (ref, text), ss in zip(verses, split):
            rows = []
            for ws in ss:
                p = next(done).words
                assert len(p) == len(ws), f"{name} {ref}: the parse has {len(p)} words for {len(ws)}"
                rows.append([[y.id, y.head, y.deprel, y.upos, y.lemma, x.text, x.start_char, x.end_char] for x, y in zip(ws, p)])
            miss = uncovered(words[name, ref], rows)
            assert not miss, f"{name} {ref}: no token covers {[text[s:e] for s, e in miss]}"
            book[ref] = rows
            tot["verses"] += 1
            tot["sentences"] += len(rows)
            tot["tokens"] += sum(map(len, rows))
        assert next(done, None) is None, f"{name}: parsed sentences left over"
        (out / f"{path.stem}.json").write_text(json.dumps(book, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"{name}: {len(book)} verses, {time.time() - t0:.0f} s", flush=True)
    models = Path(stanza.resources.common.DEFAULT_MODEL_DIR) / "en"
    info = {"text_manifest_sha256": sha(base / "manifest.json"), "stanza": stanza.__version__, "torch": torch.__version__,
            "models": {str(p.relative_to(models)).replace("\\", "/"): sha(p) for p in sorted(models.rglob("*.pt"))},
            "normalizer_sha256": sha(READER / "archaic_normalize.py"), "hand_corrections": 0, "counts": tot,
            "sha256": {p.name: sha(p) for p in sorted(out.glob("*.json")) if p.name != "manifest.json"}}
    (out / "manifest.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(tot)


if __name__ == "__main__":
    main()
