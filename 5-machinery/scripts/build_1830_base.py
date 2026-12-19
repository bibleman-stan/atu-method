"""Build the 1830 base text in the later chapters and verses (w272), from the proofread transcription.

Inputs (read-only): the wiki's 1830 transcription, readers-bofm's v0 (only for where verses begin), and
2-evidence/align-1830/proofread.tsv (readings settled against the page images).
Output, to the folder given with --out (never inside a repository: nothing on the 1830 text publishes until Stan has
seen it): <Book>.txt in v0's format (reference line, verse text), headings.tsv, paragraphs.tsv, boundaries.tsv (verse
starts that fell inside a difference, to be read by a person), words.tsv (the one word table every later layer is keyed
to: a running number, the verse, the place in the verse, the character span in the verse text, and the word as printed)
and manifest.json (counts and the SHA-256 of every file written here; notes kept beside them are not part of it).
The 1830 punctuation, capitals and spellings are kept (w273, w274). Words never come from the 2020 text.

Usage: py -3 -I 5-machinery/scripts/build_1830_base.py --out DIR [book ...]
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_1830 as A  # noqa: E402

ORDER = ("1_Nephi 2_Nephi Jacob Enos Jarom Omni Words_of_Mormon Mosiah Alma Helaman 3_Nephi 4_Nephi Mormon Ether "
         "Moroni").split()
# verse starts read by a person: the 1830 sentence opens one word before the place the alignment gives (the word is checked)
STARTS = {("1_Nephi", "8:19"): "and", ("1_Nephi", "10:3"): "how", ("1_Nephi", "19:21"): "for"}
PROOF = A.HUB / "2-evidence" / "align-1830" / "proofread.tsv"


def tokens(raw):
    """[(word, start, end)] in the raw text, the same words as align_1830.words."""
    low = raw.translate(A.APOS).lower()
    assert len(low) == len(raw), "a character changed length when lowered"
    return [(m.group(), m.start(), m.end()) for m in A.WORD.finditer(low)]


def corrections():
    """{(book, word index): (words replaced, printed words)} for readings where the page differs from the transcription."""
    out = {}
    if PROOF.exists():
        for r in csv.DictReader(PROOF.open(encoding="utf-8"), delimiter="\t"):
            if r["base"] != r["transcription"]:
                out[(r["book"], int(r["word"]))] = (r["transcription"].split(), r["base"])
    return out


def is_heading(ws):
    return bool(ws) and ("chapter" in ws[:4] or "ghapter" in ws[:1]) or ws == ["the", "end"]


def lay_out(verses, raws, fixes=None, diff=A.diff, starts=None):
    """verses [(ref, words)], raws [chapter text] -> (rows, headings, paragraphs, boundaries).

    A verse runs from its first word to the word before the next verse's first word. Where the verse's first word sits in
    a difference, the start is taken at the difference's edge or, inside it, word for word, and the place is listed."""
    raw = ""
    for r in raws:
        raw += r.rstrip() + "\n\n"
    tok = tokens(raw)
    a, first = [], []
    for ref, ws in verses:
        first.append(len(a))
        a += ws
    b = [t[0] for t in tok]
    ops = diff(a, b)
    heads = set()
    for op, i1, i2, j1, j2 in ops:
        if is_heading(b[j1:j2]):
            heads.update(range(j1, j2))

    def ended(j):
        """Does a sentence end just before word j?"""
        prev = max([k for k in range(max(0, j - 400), j) if k not in heads], default=None)
        return prev is None or bool(re.search(r"[.!?]", raw[tok[prev][2]:tok[prev + 1][1]]))
    at, listed = [], []
    for (ref, ws), i0 in zip(verses, first):
        shift, pos = 0, None
        for op, i1, i2, j1, j2 in ops:
            if i1 < i0 < i2:
                pos = min(j1 + i0 - i1, j2)
                listed.append((ref, "inside a difference", " ".join(a[i1:i2]), " ".join(b[j1:j2])))
                break
            if i0 == i1:
                if i1 == i2:                      # words only in 1830, at the verse boundary
                    body = [j for j in range(j1, j2) if j not in heads]
                    if body and i0 and not ended(body[0]):
                        pos = j2
                    else:
                        pos = body[0] if body else j2
                    if body and i0:
                        listed.append((ref, "added words at the boundary", "", " ".join(b[j1:j2])))
                else:
                    pos = next((j for j in range(j1, j2) if j not in heads), j2)
                break
            if i2 <= i0:
                shift = j2 - i2
        at.append(i0 + shift if pos is None else pos)
        if ref in (starts or {}):
            assert b[at[-1] - 1] == starts[ref], f"{ref}: the word before the start is {b[at[-1] - 1]!r}, not {starts[ref]!r}"
            at[-1] -= 1
    for k in range(1, len(at)):
        assert at[k] > at[k - 1], f"verse starts out of order at {verses[k][0]}"
    rep, drop = {}, set()
    for j, (old, new) in (fixes or {}).items():
        assert b[j:j + len(old)] == old, f"correction at word {j}: transcription has {b[j:j+len(old)]}, not {old}"
        if old:
            # a corrected word keeps the capital it was printed with
            if raw[tok[j][1]].isupper() and new:
                new = new[0].upper() + new[1:]
            rep[j] = (new, len(old))
        else:
            rep[j] = (new + " ", 0)
    rows, paras = [], []
    ends = at[1:] + [len(tok)]
    for (ref, _), j0, j1 in zip(verses, at, ends):
        body = [j for j in range(j0, j1) if j not in heads]
        assert body, f"{ref} is empty"
        # cut the span into runs without headings
        runs, run = [], [body[0]]
        for j in body[1:]:
            if j != run[-1] + 1:
                runs.append(run)
                run = []
            run.append(j)
        runs.append(run)
        txt = ""
        for run in runs:
            s = tok[run[0]][1]
            while s and raw[s - 1] in "([\u201c\u2018\"'&":
                s -= 1
            nxt = run[-1] + 1
            e = tok[nxt][1] if nxt < len(tok) else len(raw)
            while e and raw[e - 1] in "([\u201c\u2018\"'&" and e > tok[run[-1]][2]:
                e -= 1
            out, cur = "", s
            for j in run:
                if j in rep:
                    new, n = rep[j]
                    out += raw[cur:tok[j][1]] + new
                    cur = tok[j + n - 1][2] if n else tok[j][1]
            txt += out + raw[cur:e]
        for m in re.finditer(r"\n\s*\n", txt.strip()):
            paras.append((ref, "inside", len(re.sub(r"\s+", " ", txt.strip()[:m.start()])) + 1))
        s0 = tok[body[0]][1]
        if re.search(r"\n\s*[(\[\u201c\"&]*$", raw[:s0]) or s0 == 0:
            paras.append((ref, "start", 0))
        rows.append((ref, re.sub(r"\s+", " ", txt).strip()))
    hs, seen = [], set()
    for k, j in enumerate(sorted(heads)):
        if j in seen:
            continue
        e = j
        while e + 1 in heads:
            e += 1
        seen.update(range(j, e + 1))
        nxt = next((verses[i][0] for i, p in enumerate(at) if p > e), "end")
        out, cur = "", tok[j][1]
        for i in range(j, e + 1):             # a heading's slips are corrected too
            if i in rep and rep[i][1]:
                assert i + rep[i][1] - 1 <= e, "a correction runs out of its heading"
                out += raw[cur:tok[i][1]] + rep[i][0]
                cur = tok[i + rep[i][1] - 1][2]
        hs.append((nxt, re.sub(r"\s+", " ", out + raw[cur:tok[e][2] + 1]).strip()))
    # every word of the transcription, corrected, is in exactly one verse or heading
    want = []
    j = 0
    while j < len(tok):
        if j in rep and j not in heads:
            want += A.words(rep[j][0])
            if rep[j][1]:
                j += rep[j][1]
                continue
        if j not in heads:
            want.append(b[j])
        j += 1
    got = [w for _, t in rows for w in A.words(t)]
    assert got == want, "a word was lost or doubled: " + str(next((i, x, y) for i, (x, y) in enumerate(zip(got, want)) if x != y)
                                                             if any(x != y for x, y in zip(got, want)) else (len(got), len(want)))
    return rows, hs, paras, listed


def calibrate():
    v = [("1:1", A.words("And it came to pass that he went.")), ("1:2", A.words("Now he who was there spake unto them.")),
         ("1:3", A.words("And they went away."))]
    raw = ["CHAPTER I.\n\nAnd it come to pass that he went; yea, he went.\n\nNow he which was there spake unto Tbem (even). And they went away.\n\nCHAPTER II. Af Alma"]
    b = [t[0] for t in tokens(raw[0])]
    rows, hs, paras, listed = lay_out(v, raw, {b.index("tbem"): (["tbem"], "them"), b.index("af"): (["af"], "of")})
    assert rows == [("1:1", "And it come to pass that he went; yea, he went."), ("1:2", "Now he which was there spake unto Them (even)."),
                    ("1:3", "And they went away.")], rows
    assert [h[1] for h in hs] == ["CHAPTER I.", "CHAPTER II. Of Alma"], hs
    assert ("1:2", "start", 0) in paras and ("1:3", "start", 0) not in paras, paras
    try:
        lay_out(v, raw, {3: (["nothere"], "x")})
    except AssertionError:
        return
    raise SystemExit("calibration failed: a correction at the wrong word was accepted")


def book(stem):
    f, v = A.book_pair(stem)
    chapters = sorted(A.SRC_1830.glob(f"{stem}_Chapter_*.txt"), key=lambda p: int(re.search(r"_(\d+)$", p.stem).group(1)))
    raws = [c.read_text(encoding="utf-8") for c in chapters or [f]]
    fx = {j: x for (s, j), x in corrections().items() if s == stem}
    return (stem, *lay_out(A.v0_verses(v), raws, fx, starts={v: w for (s, v), w in STARTS.items() if s == stem}), len(fx))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("books", nargs="*")
    args = ap.parse_args()
    calibrate()
    out = Path(args.out).resolve()
    if any((p / ".git").exists() for p in [out, *out.parents]):
        raise SystemExit("refused: the output folder is inside a repository (w272: nothing publishes until Stan has seen it)")
    out.mkdir(parents=True, exist_ok=True)
    tot = {"verses": 0, "corrections": 0, "headings": 0, "boundaries": 0}
    H, P, B, T = [], [], [], []
    with ProcessPoolExecutor(3) as ex:
        for stem, rows, hs, paras, listed, n in ex.map(book, args.books or ORDER):
            name = stem.replace("_", " ")
            (out / f"{stem}.txt").write_text("".join(f"{name} {r}\n{t}\n\n" for r, t in rows), encoding="utf-8", newline="\n")
            for ref, t in rows:
                for k, (_, s, e) in enumerate(tokens(t), 1):
                    T.append((str(len(T) + 1), name, ref, str(k), str(s), str(e), t[s:e]))
            H += [(name, *h) for h in hs]
            P += [(name, *map(str, p)) for p in paras]
            B += [(name, *x) for x in listed]
            for k, x in zip(tot, (len(rows), n, len(hs), len(listed))):
                tot[k] += x
    for fn, head, data in (("headings.tsv", "book\tbefore\theading", H), ("paragraphs.tsv", "book\tverse\tplace\toffset", P),
                           ("boundaries.tsv", "book\tverse\tcase\t2020\t1830", B),
                           ("words.tsv", "word\tbook\tverse\tn\tstart\tend\tform", T)):
        (out / fn).write_text(head + "\n" + "".join("\t".join(r) + "\n" for r in data), encoding="utf-8", newline="\n")
    tot["words"] = len(T)
    # only the files this script writes: a note kept in the same folder must not change the text's identity
    files = [p for s in ORDER if (p := out / f"{s}.txt").exists()] + [
        out / f for f in ("headings.tsv", "paragraphs.tsv", "boundaries.tsv", "words.tsv")]
    man = {"counts": tot, "sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    (out / "manifest.json").write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(tot)


if __name__ == "__main__":
    main()
