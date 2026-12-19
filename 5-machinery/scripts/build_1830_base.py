"""Build the 1830 base text in the later chapters and verses (w272), from the proofread transcription.

Inputs (read-only): the wiki's 1830 transcription, readers-bofm's v0 (only for where verses begin), and
2-evidence/align-1830/proofread.tsv (readings settled against the page images).
Output, to the folder given with --out (never inside a repository: nothing on the 1830 text publishes until Stan has
seen it): <Book>.txt in v0's format (reference line, verse text), headings.tsv, paragraphs.tsv, boundaries.tsv (verse
starts that fell inside a difference, to be read by a person), words.tsv (the one word table every later layer is keyed
to: a running number, the verse, the place in the verse, the character span in the verse text, and the word as printed)
and manifest.json (counts and the SHA-256 of every file written here; notes kept beside them are not part of it).
The 1830 punctuation, capitals and spellings are kept (w273, w274). Words never come from the 2020 text.

--readings FILE applies a private list of readings to the finished verses (w364; atu-nlp-wiki writes it): book, verse, n (the
number in the verse of the first word changed), now, print, source. "now" must be the words standing there. --readings-for
gives the SHA-256 of the manifest.json the list was made for (the text without readings); any other text is refused, in its
punctuation and paragraphs too, because the position of an added word can be checked in no other way. The list is refused inside a repository, its hash goes in the
manifest, and nothing of its wording is printed.

Usage: py -3 -I 5-machinery/scripts/build_1830_base.py --out DIR [--readings FILE --readings-for HASH] [book ...]
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_1830 as A  # noqa: E402

ORDER = ("1_Nephi 2_Nephi Jacob Enos Jarom Omni Words_of_Mormon Mosiah Alma Helaman 3_Nephi 4_Nephi Mormon Ether "
         "Moroni").split()
# verse starts read by a person: the 1830 sentence opens one word before the place the alignment gives (the word is checked)
STARTS = {("1_Nephi", "8:19"): "and", ("1_Nephi", "10:3"): "how", ("1_Nephi", "19:21"): "for"}
# the headings that are more than "CHAPTER N.", each read by a person (2026-12-19): {(book, verse after it): words in it}.
# Any other heading must be exactly the chapter line, so no verse text can be filed under a heading unnoticed.
LONG = {("1_Nephi", "1:1"): 165, ("2_Nephi", "1:1"): 30, ("Jacob", "1:1"): 33, ("Mosiah", "9:1"): 34, ("Mosiah", "23:1"): 24,
        ("Alma", "1:1"): 70, ("Alma", "5:1"): 28, ("Alma", "7:1"): 19, ("Alma", "9:1"): 50, ("Alma", "17:1"): 44,
        ("Alma", "21:1"): 17, ("Alma", "36:1"): 10, ("Alma", "38:1"): 10, ("Alma", "39:1"): 10, ("Alma", "45:1"): 34,
        ("Helaman", "1:1"): 108, ("Helaman", "7:1"): 55, ("Helaman", "13:1"): 11, ("3_Nephi", "1:1"): 50,
        ("3_Nephi", "11:1"): 36, ("4_Nephi", "1:1"): 13, ("Moroni", "9:1"): 11}
# leftovers of the transcription that are not words (a page number, a doubled stop): (book, text as transcribed, text wanted);
# each must occur once, and the words must stay the same, because proofread.tsv counts words
CLEAN = [("Alma", "348\nBOOK OF ALMA.", "\nBOOK OF ALMA."), ("Alma", "Nephihah..", "Nephihah.")]
PROOF = A.HUB / "2-evidence" / "align-1830" / "proofread.tsv"


def tokens(raw):
    """[(word, start, end)] in the raw text, the same words as align_1830.words."""
    low = raw.translate(A.APOS).lower()
    assert len(low) == len(raw), "a character changed length when lowered"
    return [(m.group(), m.start(), m.end()) for m in A.WORD.finditer(low)]


def corrections():
    """{(book, word index): (words replaced, printed words)} for readings where the page differs from the transcription."""
    with PROOF.open(encoding="utf-8") as f:              # a missing file stops the build
        return distinct((r["book"], int(r["word"]), r["transcription"].split(), r["base"])
                        for r in csv.DictReader(f, delimiter="\t") if r["base"] != r["transcription"])


def distinct(rows):
    """{(book, word index): (words, new text)}; two corrections that share a word stop the build."""
    out, taken = {}, set()
    for book, j, old, new in rows:
        words = {(book, k) for k in range(j, j + max(1, len(old)))}
        if words & taken:
            raise SystemExit(f"refused: two corrections at word {j} of {book}")
        taken |= words
        out[book, j] = (old, new)
    return out


WORDS = "word\tbook\tverse\tn\tstart\tend\tform"


def table(head, data):
    return head + "\n" + "".join("\t".join(r) + "\n" for r in data)


STRENGTH = ",:;?!."          # marks from weak to strong


def paired(s):
    """Does every bracket in s have its partner, in order?"""
    s = re.sub(r"[^()]", "", s)
    while "()" in s:
        s = s.replace("()", "")
    return not s


def read_into(text, changes, moves=None):
    """The verse text with its readings put in. changes: [(n, now, print)], n counted from 1 in the verse as it stands.
    Words added at the end of a verse go before its closing mark, unless they bring their own. Where words go from between
    two marks, the stronger mark stays. A reading may not lose the end of a sentence, and one that replaces words may not lose
    any mark between them. Every reading has to pass alone, so one cannot make good what another loses. moves collects
    (start, end, where the rest goes on) for each change, for place_after."""
    if len(changes) > 1:
        for c in changes:
            read_into(text, [c])
    tok, out, cur, last = tokens(text), "", 0, 0
    for n, now, new in sorted(changes, key=lambda c: c[0]):
        k, i = len(now.split()), n - 1
        if not now and not new or not last <= i <= len(tok) or i + k > len(tok):
            raise SystemExit("refused: a reading has no words, leaves its verse, or meets another one")
        if [text[a:z] for _, a, z in tok[i:i + k]] != now.split():
            raise SystemExit("refused: a reading's words now are not the words that stand there")
        last = i + max(k, 1)
        marks = lambda s, which: Counter(c for c in s if c in which)  # noqa: E731
        was = text[tok[i][1]:tok[i + k - 1][2]] if k else ""
        if marks(was, STRENGTH + "\u2014()" if new else "()") - marks(new, STRENGTH + "\u2014()"):
            raise SystemExit("refused: a reading loses a mark that stands between the words it replaces")
        if k:
            a, z = tok[i][1], tok[i + k - 1][2]
            if not new:                                   # the words go, and the space before them
                a = len(text[:a].rstrip())
            kept = out + text[cur:a] + new
            if not new and kept and z < len(text) and kept[-1] in STRENGTH and text[z] in STRENGTH:
                if STRENGTH.index(kept[-1]) > STRENGTH.index(text[z]):
                    z += 1                                # the mark after the words is the weaker one
                else:
                    kept = kept[:-1]
            elif not new and kept.endswith("(") and text[z:z + 1] == " ":
                z += 1                                    # no space after an opening bracket
            out, cur = kept, z
            spot = (a, z)
        else:
            own = new[-1] in STRENGTH
            a = tok[i][1] if i < len(tok) else len(text) if own or not tok else max(cur, tok[-1][2])
            out, cur = out + text[cur:a] + (new + " " if i < len(tok) else " " + new), a
            spot = (a, a)
        if moves is not None:
            moves.append((*spot, len(out)))
    out += text[cur:]
    lead = len(out) - len(out.lstrip())
    if moves:
        moves[:] = [(a, z, to - lead) for a, z, to in moves]
    out = out.strip()
    ends = lambda s: len(re.findall(r"[.?!]", s))  # noqa: E731
    if changes and (not tokens(out) or out[0] in STRENGTH + ")" or "()" in out or "( " in out or ends(out) < ends(text)
                    or paired(text) and not paired(out)):
        raise SystemExit("refused: a reading empties a verse or a bracket, parts a pair of brackets, or loses the end of a "
                         "sentence")
    broken = re.compile(r"  | [,;:.?!]|[,;:.?!]{2}|[,;:.?!][A-Za-z]|[.?!] [a-z]|[^A-Za-z ,.;:?!()&'\u2019\u2014-]")
    if changes and len(broken.findall(out)) > len(broken.findall(text)):
        raise SystemExit("refused: a reading breaks the punctuation")
    return out


def place_after(x, moves):
    """Where character x of the old verse (a paragraph's first) stands after the readings."""
    for a, z, _ in moves:
        if a <= x < z or a == z == x:
            raise SystemExit("refused: a reading stands where a paragraph begins; a person must place it")
    return next((to + x - z for a, z, to in reversed(moves) if z <= x), x)


def word_rows(name, rows, start):
    """The lines of words.tsv for one book."""
    out = []
    for ref, t in rows:
        for k, (_, s, e) in enumerate(tokens(t), 1):
            out.append((str(start + len(out) + 1), name, ref, str(k), str(s), str(e), t[s:e]))
    return out


def readings(path):
    """{(book, verse): [(n, now, print)]} from the private list."""
    path = Path(path).resolve()
    if any((p / ".git").exists() for p in path.parents):
        raise SystemExit("refused: the list of readings is inside a repository")
    out = {}
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out.setdefault((r["book"], r["verse"]), []).append((int(r["n"]), r["now"].strip(), r["print"].strip()))
    return out


def is_heading(ws):
    return bool(ws) and ("chapter" in ws[:4] or "ghapter" in ws[:1]) or ws == ["the", "end"]


def lay_out(verses, raws, fixes=None, diff=A.diff, starts=None, long=None):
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
    opens = lambda j: not raw[:tok[j][1]].strip() or bool(re.search(r"\n\s*\n\s*$", raw[:tok[j][1]]))  # noqa: E731
    for op, i1, i2, j1, j2 in ops:
        if is_heading(b[j1:j2]):              # it starts where its paragraph starts; words before that are verse text
            k = next((k for k in range(j1, j2) if opens(k) and is_heading(b[k:j2])), None)
            assert k is not None, f"a heading that does not open a paragraph: {' '.join(b[j1:j2][:8])}"
            assert j2 == len(tok) or opens(j2), f"a heading that ends inside a paragraph: {' '.join(b[k:j2][-8:])}"
            heads.update(range(k, j2))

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
    rows, paras, used = [], [], set()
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
                    used.add(j)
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
        if not re.fullmatch(r"[cg]hapter [ivxl]+|the end", " ".join(b[j:e + 1])):
            assert (long or {}).get(nxt) == e + 1 - j, f"the heading before {nxt} has {e + 1 - j} words and is not in LONG"
        out, cur = "", tok[j][1]
        for i in range(j, e + 1):             # a heading's slips are corrected too
            if i in rep and rep[i][1]:
                assert i + rep[i][1] - 1 <= e, "a correction runs out of its heading"
                out += raw[cur:tok[i][1]] + rep[i][0]
                cur = tok[i + rep[i][1] - 1][2]
                used.add(i)
        head = re.sub(r"\s+", " ", out + raw[cur:tok[e][2] + 1]).strip()
        hs.append((nxt, re.sub(r"^BOOK OF [A-Z]+\. (?=CHAPTER)", "", head)))      # the page's running head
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
    assert used == set(rep), f"corrections that were not applied, at words {sorted(set(rep) - used)}"
    assert len({r for r, _ in rows}) == len(rows), "a verse reference occurs twice"
    bad = [r for r, x in rows if re.search(r"[^A-Za-z ,.;:?!()&'\u2019\u2014-]|\.\.", x)]
    assert not bad, f"a character that is not verse text in {bad}"
    return rows, hs, paras, listed


def rendered(texts, H, P, B, T, counts):
    """{file name: its text} for everything this script writes, the manifest (without a list of readings) last."""
    out = {f"{s}.txt": texts[s] for s in ORDER if s in texts}
    out["headings.tsv"] = table("book\tbefore\theading", H)
    out["paragraphs.tsv"] = table("book\tverse\tplace\toffset", P)
    out["boundaries.tsv"] = table("book\tverse\tcase\t2020\t1830", B)
    out["words.tsv"] = table(WORDS, T)
    man = {"counts": counts, "sha256": {f: sha(t) for f, t in out.items()}}
    return out | {"manifest.json": json.dumps(man, indent=2) + "\n"}


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def calibrate():
    v = [("1:1", A.words("And it came to pass that he went.")), ("1:2", A.words("Now he who was there spake unto them.")),
         ("1:3", A.words("And they went away."))]
    raw = ["CHAPTER I.\n\nAnd it come to pass that he went; yea, he went.\n\nNow he which was there spake unto Tbem (even). And they went away.\n\nCHAPTER II. Af Alma"]
    b = [t[0] for t in tokens(raw[0])]
    rows, hs, paras, listed = lay_out(v, raw, {b.index("tbem"): (["tbem"], "them"), b.index("af"): (["af"], "of")}, long={"end": 4})
    assert rows == [("1:1", "And it come to pass that he went; yea, he went."), ("1:2", "Now he which was there spake unto Them (even)."),
                    ("1:3", "And they went away.")], rows
    assert [h[1] for h in hs] == ["CHAPTER I.", "CHAPTER II. Of Alma"], hs
    assert ("1:2", "start", 0) in paras and ("1:3", "start", 0) not in paras, paras
    two = [("1:1", ["red"]), ("1:2", ["blue"])]
    rows, hs, _, _ = lay_out(two, ["red, &c.\n\nCHAPTER II.\n\nblue."])
    assert rows == [("1:1", "red, &c."), ("1:2", "blue.")] and hs == [("1:2", "CHAPTER II.")], (rows, hs)
    v = "And he went, yea, up the hill."
    assert read_into(v, [(3, "went", "goeth"), (6, "the hill", "unto a mount")]) == "And he goeth, yea, up unto a mount."
    assert read_into(v, [(5, "up", "")]) == "And he went, yea, the hill."
    assert read_into(v, [(1, "", "Now"), (8, "", "Amen.")]) == "Now And he went, yea, up the hill. Amen."
    assert read_into(v, [(8, "", "with them")]) == "And he went, yea, up the hill with them."
    assert read_into(v, [(4, "yea", "")]) == "And he went, up the hill."
    assert read_into("And he went, yea; he ran.", [(4, "yea", "")]) == "And he went; he ran."
    assert read_into("And he went; yea, he ran.", [(4, "yea", "")]) == "And he went; he ran."
    for changes, want in (([(3, "went", "goeth")], "up"), ([(1, "", "Now"), (4, "yea", "")], "up"), ([(1, "And", ""), (6, "the", "a")], "up"),
                          ([(6, "the hill", "unto a mount")], "up")):
        moves = []
        got = read_into(v, changes, moves)
        assert got[place_after(v.index("up"), moves):].startswith(want), (got, moves)
    v = [("1:1", A.words("And it came to pass that he went.")), ("1:2", A.words("Now he who was there spake unto them.")),
         ("1:3", A.words("And they went away."))]
    assert read_into("They ran, jumped, fell.", [(2, "ran jumped fell", "walked, stumbled, fell")]) == "They walked, stumbled, fell."
    assert read_into("He (once ran home) today.", [(2, "once", "")]) == "He (ran home) today."
    made = [rendered({"Enos": f"Enos 1:1\n{t}\n\n"}, [], [], [], word_rows("Enos", [("1:1", t)], 0), {})["manifest.json"]
            for t in ("Go, now.", "Go; now?", "Go, now.")]
    assert made[0] == made[2] != made[1], "two texts with other marks have one name (CodAM)"
    must_stop = {"a lost sentence end (CodAM)": lambda: read_into("Wait. Go now.", [(1, "Wait Go", "Stay here")]),
                 "a removed sentence end": lambda: read_into("Wait. Go now.", [(1, "Wait Go", "")]),
                 "a lost comma in a replacement": lambda: read_into("Wait, then go.", [(1, "Wait then", "Now")]),
                 "a verse that starts with a mark (CodAM)": lambda: read_into("Wait, then go.", [(1, "Wait", "")]),
                 "a verse without words (CodAM)": lambda: read_into("Go.", [(1, "Go", "")]),
                 "an empty bracket (CodAM)": lambda: read_into("He (once) ran.", [(2, "once", "")]),
                 "the second of two commas lost (CodAM)": lambda: read_into("They ran, jumped, fell.", [(2, "ran jumped fell", "walked, stumbled fell")]),
                 "half a pair of brackets (CodAM)": lambda: read_into("He (once ran home) today.", [(1, "He once", "")]),
                 "brackets in the wrong order": lambda: read_into("He (once ran) home.", [(2, "once ran", "once) ran (")]),
                 "a sentence end lost here and made there (CodAM)": lambda: read_into("Wait. Go home now.", [(1, "Wait Go", ""), (3, "home", "Home. Go")]),
                 "a reading at a paragraph's start": lambda: place_after(5, [(5, 5, 9)]),
                 "a reading at the wrong word": lambda: read_into("And he went.", [(2, "went", "x")]),
                 "two readings of one word": lambda: read_into("And he went.", [(1, "And he", "x"), (2, "he", "y")]),
                 "a reading that doubles a mark": lambda: read_into("And he went, yea.", [(2, "he", "he,"), (3, "went", "went,")]),
                 "a reading past the verse": lambda: read_into("And he went.", [(5, "", "x")]),
                 "a correction at the wrong word": lambda: lay_out(v, raw, {3: (["nothere"], "x")}, long={"end": 4}),
                 "a long heading nobody read": lambda: lay_out(v, raw),
                 "verse text on a heading's line": lambda: lay_out(two, ["red. CHAPTER II. Bright blue."]),
                 "verse text after a heading": lambda: lay_out(two, ["red.\n\nCHAPTER II.\n\nBright blue."]),
                 "a verse paragraph under a heading": lambda: lay_out(two, ["red.\n\nCHAPTER II.\n\nBright.\n\nblue."]),
                 "an insertion past the end": lambda: lay_out(two, ["red. blue."], {2: ([], "x")}),
                 "an insertion in a heading": lambda: lay_out(two, ["red.\n\nCHAPTER II.\n\nblue."], {2: ([], "x")}),
                 "a page number": lambda: lay_out(two, ["red. 348 blue."]),
                 "a reference twice": lambda: lay_out([("1:1", ["red"]), ("1:1", ["blue"])], ["red. blue."]),
                 "two corrections of one word": lambda: distinct([("B", 1, ["a", "b"], "x"), ("B", 2, ["b"], "y")])}
    for what, f in must_stop.items():
        try:
            f()
        except (AssertionError, SystemExit):
            continue
        raise SystemExit(f"calibration failed: {what} was accepted")


def book(stem):
    f, v = A.book_pair(stem)
    chapters = sorted(A.SRC_1830.glob(f"{stem}_Chapter_*.txt"), key=lambda p: int(re.search(r"_(\d+)$", p.stem).group(1)))
    raws = [c.read_text(encoding="utf-8") for c in chapters or [f]]
    for _, old, new in (x for x in CLEAN if x[0] == stem):
        assert sum(r.count(old) for r in raws) == 1, f"{old!r} does not occur once in {stem}"
        assert A.words(old) == A.words(new), f"{old!r}: the words would change"
        raws = [r.replace(old, new) for r in raws]
    fx = {j: x for (s, j), x in corrections().items() if s == stem}
    return (stem, *lay_out(A.v0_verses(v), raws, fx, starts={v: w for (s, v), w in STARTS.items() if s == stem},
                           long={v: n for (s, v), n in LONG.items() if s == stem}), len(fx))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--readings")
    ap.add_argument("--readings-for")
    ap.add_argument("books", nargs="*")
    args = ap.parse_args()
    calibrate()
    out = Path(args.out).resolve()
    if any((p / ".git").exists() for p in [out, *out.parents]):
        raise SystemExit("refused: the output folder is inside a repository (w272: nothing publishes until Stan has seen it)")
    out.mkdir(parents=True, exist_ok=True)
    if bool(args.readings) != bool(args.readings_for) or args.readings and args.books:
        raise SystemExit("give --readings and --readings-for together, for the whole text")
    R = readings(args.readings) if args.readings else {}
    placed = sum(map(len, R.values()))
    tot = {"verses": 0, "corrections": 0, "headings": 0, "boundaries": 0}
    H, B = [], []
    old, new = ({}, [], []), ({}, [], [])            # texts, paragraphs, words: before the readings and after
    with ProcessPoolExecutor(3) as ex:
        for stem, rows, hs, paras, listed, n in ex.map(book, args.books or ORDER):
            name = stem.replace("_", " ")

            def add(to, rows, paras):
                to[0][stem] = "".join(f"{name} {r}\n{t}\n\n" for r, t in rows)
                to[1].extend((name, *map(str, p)) for p in paras)
                to[2].extend(word_rows(name, rows, len(to[2])))
            add(old, rows, paras)
            for k, (ref, t) in enumerate(rows):
                moves = []
                try:
                    rows[k] = (ref, read_into(t, R.pop((name, ref), []), moves))
                    paras = [(p[0], p[1], place_after(p[2], moves)) if p[0] == ref and p[1] == "inside" else p for p in paras]
                except SystemExit as e:
                    raise SystemExit(f"{name} {ref}: {e}")
            add(new, rows, paras)
            H += [(name, *h) for h in hs]
            B += [(name, *x) for x in listed]
            for k, x in zip(tot, (len(rows), n, len(hs), len(listed))):
                tot[k] += x
    if R and not args.books:
        raise SystemExit(f"refused: readings for {len(R)} verses that are not in the text")
    if args.readings and args.readings_for != sha(
            rendered(old[0], H, old[1], B, old[2], tot | {"words": len(old[2])})["manifest.json"]):
        raise SystemExit("refused: the list of readings was made for another text")
    tot["words"] = len(new[2])
    files = rendered(new[0], H, new[1], B, new[2], tot)
    if args.readings:
        man = json.loads(files["manifest.json"])
        man["counts"]["readings"] = placed
        man["readings_sha256"] = hashlib.sha256(Path(args.readings).read_bytes()).hexdigest()
        files["manifest.json"] = json.dumps(man, indent=2) + "\n"
    for fn, text in files.items():                   # nothing is written until every check has passed
        (out / fn).write_text(text, encoding="utf-8", newline="\n")
    print(tot)


if __name__ == "__main__":
    main()
