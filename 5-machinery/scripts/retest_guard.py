"""A commit may not tell where Stan's lines break in a verse that waits for a blind retest, or in an unscored test chapter (w304).

  retest_guard.py --staged        the lines this commit adds (pre-commit)
  retest_guard.py --message FILE  a commit message (commit-msg)
  retest_guard.py --calibrate

Two tests on each line: it quotes one of the verse's frozen breaks ("w w / w w"), or it names the verse within PROX characters of a layout word.
A draw that atu-method or the wiki has recorded as already shown to Stan is out of the self-kappa, so it is not guarded.
Which verses are waiting is itself private: a refusal names the file and line only. A line that states a rule and not his layout may carry
<!-- retest-ok: reason -->. Not caught: a quote set out one line per line. Reads the private folder named in ~/.gold-study.json; with no such
file it says so and passes. Mirrors atu-nlp-wiki admin/retest_guard.py; the gold record is read only, through gold_snapshot's own tests.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gold_snapshot as gs

PROX = 80
LAYOUT = re.compile(r"\b(?:breaks?|broken|breaking|joins?|joined|joining|published|(?:one|own|two|three) lines?|line ends?|ends? (?:a|its|the) line|splits?|splitting|laid out|layout)\b", re.I)
NAMES = {"1 Ne": "1[ -]?Ne(?:phi)?", "2 Ne": "2[ -]?Ne(?:phi)?", "3 Ne": "3[ -]?Ne(?:phi)?", "4 Ne": "4[ -]?Ne(?:phi)?", "W of M": "(?:W of M|Words of Mormon|words-of-mormon)",
         "Hel": "Hel(?:aman)?", "Morm": "Morm(?:on)?", "Moro": "Moro(?:ni)?"}
FILES = {"1 Ne": "1_nephi", "2 Ne": "2_nephi", "3 Ne": "3_nephi", "4 Ne": "4_nephi", "W of M": "words_of_mormon", "Hel": "helaman", "Morm": "mormon", "Moro": "moroni"}


def plain(s: str) -> str:
    s = s.lower().replace("\u2019", "").replace("'", "").replace("|", "/").replace("<br>", "/")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z/ ]", "", s)).strip()


def named(ref: str):
    """The verse, or any verse of the chapter when ref has none, as any of our files writes it."""
    book, cv = ref.rsplit(" ", 1)
    tail = re.escape(cv) + r"(?!\d)" if ":" in cv else re.escape(cv) + r":\d+"
    return re.compile(r"(?<![\w:])" + NAMES.get(book, re.escape(book)) + r"[ .]+" + tail, re.I)


def breaks(words: list, orig: dict) -> set:
    ks = [int(k) for k, v in orig.items() if v == "b"]
    return {plain(" ".join(words[k - 2:k]) + " / " + " ".join(words[k:k + 2])) for k in ks if 2 <= k <= len(words) - 2}


def hits(lines: list, refs: list, quotes: set) -> list:
    """lines: (where, text). Returns the places, never the verse."""
    rx, out = [named(r) for r in refs], []
    for where, t in lines:
        if "retest-ok:" in t:
            continue
        near = any(LAYOUT.search(t[max(0, m.start() - PROX):m.end() + PROX]) for r in rx for m in r.finditer(t))
        if near or any(q in plain(t) for q in quotes):
            out.append(where)
    return out


def guarded() -> tuple:
    """(verses and chapters to guard, quoted breaks), or None when the private folder is not on this machine."""
    c = gs.local_config()
    if not c:
        return None
    gold, S = Path(c["gold"]), gs.read_json_retry(Path(c["gold"]) / gs.STATE)
    shown = {}
    for f in (gold / "backend").glob("retest-exposed-*.json"):
        d = gs.read_json_retry(f)
        for ref, e in d.get("data", d).items():
            shown[ref] = e.get("version") if isinstance(e, dict) else None
    tests = [ch for ch, kind in S["split"].items() if kind == "test" and not gs.scored(gold, ch)]
    draws = [x for x in S.get("retest") or [] if not x.get("done") and not (x["ref"] in shown and shown[x["ref"]] in (None, x.get("version")))]
    quotes, text = set(), {}
    for x in draws:
        if gs.chapter_of(x["ref"]) in tests:
            continue   # its name is guarded; its marks stay unread
        book, cv = x["ref"].rsplit(" ", 1)
        if book not in text:
            text[book], cur = {}, None
            for f in (Path(c["readers_bofm"]) / "data/text-files/v5-pregold").glob(f"[0-9][0-9]-{FILES.get(book, book.lower())}-*.txt"):
                for ln in f.read_text(encoding="utf-8").splitlines():
                    if re.fullmatch(r"\d+:\d+", ln.strip()):
                        cur = ln.strip()
                    elif cur:
                        text[book].setdefault(cur, []).extend(ln.split())
            if not text[book]:
                sys.exit(f"retest guard: no text found for {book}; refusing to pass what it cannot check")
        quotes |= breaks(text[book].get(cv, []), x.get("orig") or {})
    return [x["ref"] for x in draws] + tests, quotes


def added(diff: str) -> list:
    """(file:line, text) of each added line. One the same diff also takes away was only moved, and is already public."""
    out, f, n, gone = [], "", 0, set()
    for l in diff.split("\n"):
        if l.startswith("--- "):
            continue
        if l.startswith("-"):
            gone.add(l[1:])
        elif l.startswith("+++ "):
            f = l[6:]
        elif l.startswith("@@"):
            n = int(re.search(r"\+(\d+)", l).group(1))
        elif l.startswith("+"):
            out.append((f"{f}:{n}", l[1:]))
            n += 1
    return [x for x in out if x[1] not in gone]


def staged() -> list:
    return added(subprocess.run(["git", "diff", "--cached", "-U0", "--no-color", "--no-ext-diff"], capture_output=True, check=True).stdout.decode("utf-8", "replace"))


def calibrate() -> None:
    refs = ["1 Ne 90:4", "Moro 91"]   # no such chapters: a planted verse must not point at a real one
    q = breaks("and it came to pass that I did go".split(), {"5": "b", "1": "b", "7": "x"})
    assert q == {"to pass / that i"}, q
    must = ["1 Ne 90:4 is joined", "the break in 1nephi 90:4", "Moroni 91:2 keeps its own line", "Moro 91:13 was published as two lines", "x: to pass / that I", "to pass | that I", "1 Nephi 90:4: splits"]
    mustnt = ["1 Ne 90:4 names Laban", "1 Ne 90:41 is joined", "1 Ne 91:4 is joined", "Moro 9:12 breaks", "2 Ne 90:4 is joined", "came to pass that I did",
              "1 Ne 90:4 is joined <!-- retest-ok: a rule -->", "1 Ne 90:4 " + "x" * 90 + " joined"]
    assert hits([(i, t) for i, t in enumerate(must)], refs, q) == list(range(len(must))), "must-find"
    d = "--- a/x.md\n+++ b/x.md\n@@ -3 +3,2 @@\n-old 1 Ne 90:4 joined\n+old 1 Ne 90:4 joined\n+1 Ne 90:4 is joined"
    assert added(d) == [("x.md:4", "1 Ne 90:4 is joined")], "a moved line passes, the new one beside it does not"
    assert hits([(i, t) for i, t in enumerate(mustnt)], refs, q) == [], "must-not"


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    calibrate()
    a = sys.argv[1:]
    if a == ["--calibrate"]:
        print("retest guard: calibration passes")
        return 0
    if a != ["--staged"] and not (len(a) == 2 and a[0] == "--message"):
        sys.exit(__doc__)
    g = guarded()
    if g is None:
        print("retest guard: no private gold folder on this machine; skipped")
        return 0
    lines = staged() if a[0] == "--staged" else [(f"message line {n}", t) for n, t in enumerate(Path(a[1]).read_text(encoding="utf-8", errors="replace").splitlines(), 1) if not t.startswith("#")]
    bad = hits(lines, *g)
    if bad:
        print("retest guard: a layout is told for a verse that waits for a blind retest or stands in an unscored test chapter (w304), at:", *bad, sep="\n  ")
        print("Give a count instead of the verse, or mark a line that only states a rule with <!-- retest-ok: reason -->.")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main())
