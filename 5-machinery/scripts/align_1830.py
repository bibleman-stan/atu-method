"""Step 1 of REBUILD_ON_1830_BASE (w272: the 1830 wording is the base text): align the 1830 transcription to v0, word by word.

Inputs (read-only):
  - the wiki's 1830 Wikisource transcription, atu-nlp-wiki derived/datasets/bom-1830-wikisource/<Book>.txt
    (the 1830 printing's own chapters, no verses, unproofread);
  - readers-bofm data/text-files/v0-bofm-original (the 2020 text, verse-numbered).
For each book: both texts are tokenised to lowercase words (punctuation dropped for the alignment only), aligned
with difflib, and every difference is listed with the v0 verse it falls in. A difference is a candidate, not a verdict:
step 2 classifies it (an edition change after 1830 that w272 keeps, a transcription error to proof against the page
images, a w280 departure, a w281 copy variant).

Output: 2-evidence/align-1830/<book>.tsv (verse, op, 2020 words, 1830 words) and a per-book summary on stdout.
Calibrated in-script on a known pair (a word replaced and a word inserted must both be found; identical text none).
Usage: py -3 -I 5-machinery/scripts/align_1830.py [book ...]
"""
import difflib
import re
import sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
SRC_1830 = HUB.parent.parent / "work" / "atu-nlp-wiki" / "derived" / "datasets" / "bom-1830-wikisource"
V0 = HUB.parent / "readers-bofm" / "data" / "text-files" / "v0-bofm-original"
OUT = HUB / "2-evidence" / "align-1830"
WORD = re.compile(r"[a-z]+(?:'[a-z]+)?")
APOS = str.maketrans({"\u2019": "'", "\u2018": "'"})


def words(text: str) -> list:
    return WORD.findall(text.translate(APOS).lower())


def v0_verses(path: Path) -> list:
    """[(ref, [words])] from a v0 book file: a line that is only 'c:v' starts a verse."""
    out, ref, buf = [], None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        m = re.fullmatch(r".*?(\d+:\d+)", s)
        if m and len(s) < 40:
            if ref:
                out.append((ref, words(" ".join(buf))))
            ref, buf = m.group(1), []
        elif ref:
            buf.append(s)
    if ref:
        out.append((ref, words(" ".join(buf))))
    return out


def diff(a: list, b: list) -> list:
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return [(op, i1, i2, j1, j2) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]


def calibrate():
    a = "and it came to pass that he went".split()
    b = "and it came to pass that she went forth".split()
    ops = diff(a, b)
    assert [o[0] for o in ops] == ["replace", "insert"], f"must-find a replace and an insert, got {ops}"
    assert diff(a, a) == [], "must-not: identical text"


def book_pair(stem: str):
    f1830 = SRC_1830 / f"{stem}.txt"
    v0 = next((p for p in V0.glob("*.txt") if stem.lower().replace("_", "") in p.name.lower().replace("_", "").replace("-", "")), None)
    return f1830 if f1830.exists() else None, v0


def align_book(stem: str):
    f1830, fv0 = book_pair(stem)
    if not f1830 or not fv0:
        return None
    verses = v0_verses(fv0)
    a, owner = [], []
    for ref, ws in verses:
        a += ws
        owner += [ref] * len(ws)
    chapters = sorted(SRC_1830.glob(f"{stem}_Chapter_*.txt"), key=lambda p: int(re.search(r"_(\d+)$", p.stem).group(1)))
    b = []
    for c in chapters or [f1830]:
        b += words(c.read_text(encoding="utf-8"))
    rows = []
    for op, i1, i2, j1, j2 in diff(a, b):
        ref = owner[i1] if i1 < len(owner) else (owner[-1] if owner else "?")
        rows.append((ref, op, " ".join(a[i1:i2]), " ".join(b[j1:j2])))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{stem}.tsv").write_text("verse\top\t2020\t1830\n" + "".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    return len(a), len(b), len(rows), len({r[0] for r in rows}), len(verses)


def main():
    calibrate()
    stems = sys.argv[1:] or sorted(p.stem for p in SRC_1830.glob("*.txt") if "_Chapter_" not in p.stem)
    for stem in stems:
        r = align_book(stem)
        if r is None:
            print(f"{stem}: no pair found")
            continue
        n2020, n1830, ndiff, nverses, total = r
        print(f"{stem}: 2020 words {n2020}, 1830 words {n1830}; {ndiff} differences in {nverses} of {total} verses")


if __name__ == "__main__":
    main()
