"""Machine parse of the 1830 base text: no hand corrections, one file per book (m219 step 3, the raw parse).

The method is the live parse's own (readers-bofm bofm_generate._build_parses): Stanza splits each verse into sentences and
words, archaic_normalize gives the parser a modern form of each word, and the parse is mapped back onto the printed words
with their character offsets in the verse. The text comes only from build_1830_base.py's folder, checked against its
manifest. A verse has the same shape as in v0-cache: [[id, head, deprel, upos, lemma, form, start, end], ...] by sentence.

Every word of words.tsv must be covered exactly once by parser tokens inside one verse, in order and with the same letters,
or the run stops: later layers are keyed to words.tsv (atu-nlp-wiki admin/layers-plan.md). Only files named in a manifest are
read, and the output folder may hold no other parse. --check DIR puts a finished parse through the same checks. Nothing is written to readers-bofm.

--no-punct-from DIR parses again with every punctuation token removed (the EDU test's second convention). It takes the
sentences and words of the finished parse in DIR, so only the punctuation differs, and refuses if that parse was made from
another text, parser, model or normalizer. The sentence divisions still come from the punctuated text.

Usage, with readers-bofm's python (it holds Stanza):
  python -B -s 5-machinery/scripts/parse_1830.py --base DIR --out DIR [--no-punct-from DIR] [--threads N] [book ...]
  python -B -s 5-machinery/scripts/parse_1830.py --base DIR --check DIR        (any python; no models needed)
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
    assert len({ref for ref, _ in out}) == len(out), f"{path.name}: a verse reference occurs twice"
    return out


def faults(text, words, sents, punct=True):
    """What is wrong with one verse's parse, [] if nothing. words: [(start, end, form)] from words.tsv."""
    out, last, covered = [], 0, set()
    for s in sents:
        if [t[0] for t in s] != list(range(1, len(s) + 1)):
            out.append("token numbers out of order")
        if sum(t[1] == 0 for t in s) != 1 or any(not 0 <= t[1] <= len(s) or t[1] == t[0] for t in s):
            out.append("a tree without one root, or a head outside it")
        for t in s:
            a, z, form = t[6], t[7], t[5]
            if not last <= a < z <= len(text):
                out.append(f"token {form!r} overlaps the one before it or leaves the verse")
            elif text[a:z] != form:
                out.append(f"token {form!r} stands where the verse has {text[a:z]!r}")
            elif not punct and not any(ch.isalnum() for ch in form):
                out.append(f"punctuation {form!r} is still there")
            last = max(last, z)
            covered.update(range(a, z))
    for a, z, form in words:
        if text[a:z] != form:
            out.append(f"words.tsv has {form!r} where the verse has {text[a:z]!r}")
        elif not covered >= set(range(a, z)):
            out.append(f"no token covers {form!r}")
    inside = {k for a, z, _ in words for k in range(a, z)}
    if any(ch.isalnum() and k not in inside for k, ch in enumerate(text)):
        out.append("letters of the verse are in no word of words.tsv")
    return out


def load_text(base):
    """(manifest, {book: [(ref, text)]}, {(book, ref): [(start, end, form)]}), from manifest files only, checked."""
    man = json.loads((base / "manifest.json").read_text(encoding="utf-8"))
    bad = [f for f, h in man["sha256"].items() if not (base / f).exists() or sha(base / f) != h]
    bad += [p.name for p in base.glob("*.txt") if p.name not in man["sha256"]]
    if bad or "words.tsv" not in man["sha256"]:
        raise SystemExit(f"refused: these base files do not match the manifest: {bad or ['words.tsv']}")
    texts = {f[:-4].replace("_", " "): verses_of(base / f) for f in sorted(man["sha256"]) if f.endswith(".txt")}
    words = defaultdict(list)
    with (base / "words.tsv").open(encoding="utf-8") as f:
        for k, r in enumerate(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE), 1):
            at = words[r["book"], r["verse"]]
            if int(r["word"]) != k or int(r["n"]) != len(at) + 1:
                raise SystemExit(f"refused: words.tsv is out of order at row {k}")
            at.append((int(r["start"]), int(r["end"]), r["form"]))
    refs = {(b, v) for b, vs in texts.items() for v, _ in vs}
    if refs != set(words):
        raise SystemExit(f"refused: words.tsv and the text have different verses: {sorted(refs ^ set(words))[:5]}")
    return man, texts, words


def load_parse(folder, books):
    """(manifest, {book: {ref: sentences}}) of a finished parse, from manifest files only, checked."""
    man = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    names = {b.replace(" ", "_") + ".json" for b in books}
    bad = [f for f, h in man["sha256"].items() if not (folder / f).exists() or sha(folder / f) != h]
    bad += sorted(names - set(man["sha256"])) + [p.name for p in folder.glob("*.json")
                                                if p.name != "manifest.json" and p.name not in man["sha256"]]
    if bad:
        raise SystemExit(f"refused: these files of the parse in {folder.name} do not match its manifest: {bad}")
    return man, {b: json.loads((folder / (b.replace(" ", "_") + ".json")).read_text(encoding="utf-8")) for b in books}


def without_punct(sents):
    """[(form, start, end)] by sentence, without the tokens that hold no letter or digit; a sentence left empty goes."""
    kept = [[(t[5], t[6], t[7]) for t in s if any(ch.isalnum() for ch in t[5])] for s in sents]
    return [s for s in kept if s]


def calibrate():
    text, ws = "went, away", [(0, 4, "went"), (6, 10, "away")]
    a, p, z = [1, 0, "root", "VERB", "go", "went", 0, 4], [2, 1, "punct", "PUNCT", ",", ",", 4, 5], [3, 1, "advmod", "ADV", "away", "away", 6, 10]
    assert faults(text, ws, [[a, p, z]]) == [] and faults(text, ws, [[a, p, z]], punct=False)
    assert faults(text, ws, [[a, p, z]][:0]) and faults(text, ws, [[a, p]]), "a word no token covers was missed"
    for k, v in ((0, 2), (1, 1), (1, 9), (5, "gone"), (6, 1), (7, 5)):        # a wrong number, root, head, form and span
        assert faults(text, ws, [[a[:k] + [v] + a[k + 1:], p, z]]), f"a wrong value in column {k} was missed"
    assert faults(text, ws, [[a, p, z], [a]]), "a word parsed twice was missed"
    assert faults(text, ws[:1], [[a, p, z]]), "a word missing from words.tsv was missed"
    s = [[1, 0, "", "", "", "Nephi", 0, 5], [2, 1, "", "", "", "\u2019s", 5, 7], [3, 1, "", "", "", ";)", 7, 9]]
    assert without_punct([s, [s[2]]]) == [[("Nephi", 0, 5), ("\u2019s", 5, 7)]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--out")
    ap.add_argument("--check")
    ap.add_argument("--no-punct-from")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("books", nargs="*")
    a = ap.parse_args()
    calibrate()
    base = Path(a.base).resolve()
    man, texts, words = load_text(base)
    if a.check:
        pm, done = load_parse(Path(a.check).resolve(), texts)
        if pm["text_manifest_sha256"] != sha(base / "manifest.json"):
            raise SystemExit("refused: the parse was made from another text")
        n = 0
        for name, vs in texts.items():
            if list(done[name]) != [ref for ref, _ in vs]:
                raise SystemExit(f"refused: {name} has other verses")
            for ref, text in vs:
                bad = faults(text, words[name, ref], done[name][ref], "punctuation_removed_from" not in pm)
                if bad:
                    raise SystemExit(f"refused: {name} {ref}: {bad}")
                n += 1
        print(f"checked: {n} verses, no fault")
        return
    if not a.out:
        raise SystemExit("give --out or --check")
    out = Path(a.out).resolve()
    if any((p / ".git").exists() for p in [out, *out.parents]):
        raise SystemExit("refused: the output folder is inside a repository (w272: nothing publishes until Stan has seen it)")
    if list(out.glob("*.json")):
        raise SystemExit("refused: the output folder already holds a parse; move it away first")
    todo = {b: vs for b, vs in texts.items() if not a.books or b.replace(" ", "_") in a.books}
    if a.books and len(todo) != len(set(a.books)):
        raise SystemExit("refused: a book named is not in the text")
    import stanza
    import torch
    models = Path(stanza.resources.common.DEFAULT_MODEL_DIR) / "en"
    made_with = {"text_manifest_sha256": sha(base / "manifest.json"), "stanza": stanza.__version__, "torch": torch.__version__,
                 "models": {str(p.relative_to(models)).replace("\\", "/"): sha(p) for p in sorted(models.rglob("*.pt"))},
                 "normalizer_sha256": sha(READER / "archaic_normalize.py")}
    first = Path(a.no_punct_from).resolve() if a.no_punct_from else None
    if first:
        fm, earlier = load_parse(first, todo)
        bad = [k for k, v in made_with.items() if fm[k] != v]
        if bad or first == out or "punctuation_removed_from" in fm:
            raise SystemExit(f"refused: the parse in {first.name} is not the matching punctuated parse: {bad}")
    torch.set_num_threads(a.threads)
    sys.path.insert(0, str(READER))
    from archaic_normalize import normalize
    tok = None if first else stanza.Pipeline("en", processors="tokenize", verbose=False, download_method=None)
    parse = stanza.Pipeline("en", processors="tokenize,pos,lemma,depparse", tokenize_pretokenized=True, verbose=False,
                            download_method=None)
    out.mkdir(parents=True, exist_ok=True)
    tot = {"verses": 0, "sentences": 0, "tokens": 0}
    wrote = []
    for name, verses in todo.items():
        t0, stem = time.time(), name.replace(" ", "_")
        split, flat = [], []
        old = earlier[name] if first else None
        assert old is None or list(old) == [ref for ref, _ in verses], f"{name}: the first parse has other verses"
        for ref, text in verses:
            if first:
                ss = without_punct(old[ref])
            else:
                ss = [[(w.text, w.start_char, w.end_char) for w in s.words] for s in tok(text).sentences if s.words]
            split.append(ss)
            flat += [[normalize(w[0]) for w in ws] for ws in ss]
        done = iter(parse(flat).sentences)
        book = {}
        for (ref, text), ss in zip(verses, split):
            rows = []
            for ws in ss:
                p = next(done).words
                assert len(p) == len(ws), f"{name} {ref}: the parse has {len(p)} words for {len(ws)}"
                rows.append([[y.id, y.head, y.deprel, y.upos, y.lemma, *x] for x, y in zip(ws, p)])
            bad = faults(text, words[name, ref], rows, not first)
            assert not bad, f"{name} {ref}: {bad}"
            book[ref] = rows
            tot["verses"] += 1
            tot["sentences"] += len(rows)
            tot["tokens"] += sum(map(len, rows))
        assert next(done, None) is None, f"{name}: parsed sentences left over"
        wrote.append(out / f"{stem}.json")
        wrote[-1].write_text(json.dumps(book, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"{name}: {len(book)} verses, {time.time() - t0:.0f} s", flush=True)
    info = {**made_with, "hand_corrections": 0, "counts": tot,
            "sha256": {p.name: sha(p) for p in wrote}}
    if first:
        info["punctuation_removed_from"] = sha(first / "manifest.json")
    (out / "manifest.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(tot)


if __name__ == "__main__":
    main()
