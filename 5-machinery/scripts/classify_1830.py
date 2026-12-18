"""Step 2 of REBUILD_ON_1830_BASE (w272): sort every 1830-vs-2020 alignment difference by a rule table.

Input: 2-evidence/align-1830/<book>.tsv from align_1830.py (verse, op, 2020 words, 1830 words).
Classes (a difference is a candidate until proofread; the class says where it goes next):
  relative      who/whom/that <-> which, and "those who" <-> "they/them which" (the 1837 relative edits)
  verb-form     said/saith, has/hath, does/doth, -s/-eth, are/is, were/was and the like (later grammar edits)
  degree        exceedingly <-> exceeding, and similar -ly adverb edits
  spelling      the same word spelled otherwise (shew/show, travelled/traveled, saviour/savior, baptise/baptize)
  function-word an inserted or dropped short word (that, and, yea, the, it, of ...)
  formula       an inserted or dropped 'it came to pass (that)' (later editions dropped many)
  heading       a long 1830-only insert at a chapter boundary (1830 chapter summaries; w275 keeps them)
  residue       anything else: proofread against the 1830 page images before it is accepted (w272, w280, w281)
The first five are expected 1830 readings, which w272 keeps; they still go to Stan's review of the changes before
anything publishes. Calibrated in-script on one known example per class and a plain substitution that must be residue.
Output: 2-evidence/align-1830/classified.tsv and a summary.
Usage: py -3 -I 5-machinery/scripts/classify_1830.py
"""
import csv
import re
from collections import Counter
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
SRC = HUB / "2-evidence" / "align-1830"
REL = {"who", "whom", "that", "which"}
REL_PHRASE = [({"those", "who"}, {"they", "which"}), ({"those", "who"}, {"them", "which"}), ({"those", "whom"}, {"them", "which"})]
VERB_PAIRS = {("said", "saith"), ("has", "hath"), ("does", "doth"), ("are", "is"), ("were", "was"), ("is", "are"), ("was", "were"),
              ("have", "hath"), ("do", "doth"), ("says", "saith"), ("show", "shew"), ("shown", "shewn"), ("showed", "shewed"),
              ("said", "sayeth"), ("say", "saith"), ("did", "done"), ("you", "ye"), ("your", "thy"), ("those", "they"), ("those", "them")}
FORMULA = {("it", "came", "to", "pass", "that"), ("it", "came", "to", "pass"), ("and", "it", "came", "to", "pass", "that")}
FUNC = {"that", "and", "yea", "the", "it", "of", "a", "an", "to", "in", "unto", "for", "he", "they", "i", "behold", "also", "even", "now",
        "therefore", "had", "thereof", "as", "is", "was", "were", "be", "been", "have", "hath", "did", "do", "which", "who", "on", "upon"}
MEANING = {"not", "no", "never", "nor", "neither"}   # an inserted or dropped negative always stays residue


def lev(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def classify(op: str, w2020: str, w1830: str) -> str:
    a, b = w2020.split(), w1830.split()
    if op == "insert" and len(b) > 8:
        return "heading"
    if op == "insert" and (b[:1] == ["chapter"] or b == ["c"] or (len(b) <= 3 and all(re.fullmatch(r"[ivxlc]+", w) for w in b))):
        return "heading"
    if (op == "insert" and tuple(b) in FORMULA) or (op == "delete" and tuple(a) in FORMULA):
        return "formula"
    if set(a) & MEANING or set(b) & MEANING:
        return "residue"
    if op in ("insert", "delete"):
        words = b if op == "insert" else a
        return "function-word" if words and all(w in FUNC for w in words) else "residue"
    if op == "replace":
        sa, sb = set(a), set(b)
        if len(a) == len(b) == 1:
            x, y = a[0], b[0]
            if x in REL and y in REL:
                return "relative"
            if (x, y) in VERB_PAIRS or (y, x) in VERB_PAIRS or (x.endswith("s") and y.endswith("eth") and x[:-1] in y):
                return "verb-form"
            if x.endswith("ly") and x[:-2] == y or y.endswith("ly") and y[:-2] == x:
                return "degree"
            if x[0] == y[0] and lev(x, y) <= 2 and min(len(x), len(y)) >= 4:
                return "spelling"
        if any(sa == p and sb == q or sa == q and sb == p for p, q in REL_PHRASE):
            return "relative"
        if "".join(a) == "".join(b):
            return "spelling"            # a compound written as two words, or the reverse (any thing, to day)
        if len(a) == len(b) and len(a) <= 3 and (sa & REL or sb & REL) and all(
                x == y or (x in REL and y in REL) or (x, y) in VERB_PAIRS or (y, x) in VERB_PAIRS for x, y in zip(a, b)):
            return "relative"            # who were -> which was, those who -> they that
        if len(a) == len(b) and all(x == y or (x, y) in VERB_PAIRS or (y, x) in VERB_PAIRS for x, y in zip(a, b)):
            return "verb-form"
    return "residue"


def calibrate():
    cases = [("replace", "who", "which", "relative"), ("replace", "those who", "they which", "relative"),
             ("replace", "said", "saith", "verb-form"), ("replace", "exceedingly", "exceeding", "degree"),
             ("replace", "traveled", "travelled", "spelling"), ("insert", "", "that", "function-word"),
             ("insert", "", "an account of lehi and his wife sariah and his four sons", "heading"),
             ("replace", "sword", "word", "residue"), ("replace", "fire", "water", "residue"),
             ("replace", "anything", "any thing", "spelling"), ("replace", "who were", "which was", "relative"),
             ("insert", "", "it came to pass that", "formula"), ("insert", "", "chapter ii", "heading"),
             ("delete", "not", "", "residue"), ("insert", "", "not", "residue"), ("replace", "said", "sayeth", "verb-form")]
    for op, a, b, want in cases:
        got = classify(op, a, b)
        assert got == want, f"calibration: {op} {a!r}->{b!r} gave {got}, want {want}"


def main():
    calibrate()
    out, by_book = [], {}
    for f in sorted(SRC.glob("*.tsv")):
        if f.stem == "classified":
            continue
        rows = list(csv.DictReader(f.open(encoding="utf-8"), delimiter="\t"))
        c = Counter()
        for r in rows:
            k = classify(r["op"], r["2020"], r["1830"])
            c[k] += 1
            out.append((f.stem, r["verse"], r["op"], r["2020"], r["1830"], k))
        by_book[f.stem] = c
    with (SRC / "classified.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("book\tverse\top\t2020\t1830\tclass\n")
        for row in out:
            fh.write("\t".join(row) + "\n")
    total = Counter()
    for c in by_book.values():
        total.update(c)
    print(f"{len(out)} differences: " + ", ".join(f"{k} {v}" for k, v in total.most_common()))
    print(f"residue to proofread against the 1830 scan: {total['residue']} in {len({(b, v) for b, v, *_, k in out if k == 'residue'})} verses")


if __name__ == "__main__":
    main()
