"""Find what earlier gates said near a verse: run it on every verse before a hold release. lens_packet.py calls it for a packet.

Why: m204 released 2 Ne 12:5, 2 Ne 6:9 and Alma 56:44 at layouts an earlier gate had turned down. Nothing
brought the earlier verdicts up (found 2026-12-18). This finds passages; it does not judge them. The words around a verse can
belong to its neighbour, and a verdict can be about another layout. Read each passage and write down what it decides.

Usage: py -3 -I 5-machinery/scripts/gate_history.py "2nephi 12:5" "alma 56:44" ...   or   --refs FILE (a verse key in each line)
Exit 1 when a passage with such a word was found. Frozen-gold verses are counted, not printed.
"""
import argparse
import importlib.util
import re
import sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
GATES = sorted((HUB / "2-evidence").glob("bofm-gates-*.md"))
ABBR = {"1nephi": "1 Ne(?:phi)?", "2nephi": "2 Ne(?:phi)?", "3nephi": "3 Ne(?:phi)?", "4nephi": "4 Ne(?:phi)?", "helaman": "Hel(?:aman)?",
        "mormon": "Morm(?:on)?", "moroni": "Moro(?:ni)?", "words-of-mormon": "(?:W of M|Words of Mormon)"}
NEG = re.compile(r"\bkeep\b|reject|\bdoubt|not released|\bhold\b|\bheld\b|\bvoid\b", re.I)
KEY = re.compile(r"\b([1-4]?[a-z][a-z-]*) (\d+):(\d+)\b")


def mentions(text: str, ref: str) -> list:
    """(section, quoted passage) for each paragraph that names the verse, in a list too ('Hel 3:25, 6:26, 8:18')."""
    book, c, v = KEY.fullmatch(ref).groups()
    name = ABBR.get(book, book.capitalize())
    pat = re.compile(rf"(?:\b{name} (?:\d+:\d+(?:, ?\d+)*(?:[;,]| and) ?)*{c}:(?:\d+, ?)*{v}\b(?!:))|(?:\b{re.escape(book)} {c}:{v}\b)")
    out, sec = [], "?"
    for line in text.splitlines():
        h = re.match(r"## (\d+)\.", line)
        sec = h.group(1) if h else sec
        for m in pat.finditer(line):
            out.append((sec, line[max(0, m.start() - 260):m.end() + 260].strip()))
    return out


def frozen(ref: str) -> bool:
    spec = importlib.util.spec_from_file_location("owed_probes", Path(__file__).with_name("owed_probes.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    book, c, _ = KEY.fullmatch(ref).groups()
    return int(c) in m.GOLD.get(book, ())


def calibrate() -> None:
    t = "## 7. X\n- **Keep 2 Ne 12:5** (REJECT both)\n- Keep published: Alma 5:61, 12:28, Hel 3:25, 8:18.\n## 8. Y\nMosiah 14:17 released\n"
    assert [s for s, _ in mentions(t, "2nephi 12:5")] == ["7"] and mentions(t, "helaman 8:18") and mentions(t, "alma 12:28"), "must-find, in a list too"
    assert not mentions(t, "alma 8:18") and not mentions(t, "mosiah 14:1") and not mentions(t, "2nephi 12:51"), "must-not: another book, or part of a number"
    two = "## 9. Z\n- Alma 1:1 rejected.\n- Alma 1:1 stays on hold.\n"
    assert len(mentions(two, "alma 1:1")) == 2, "must-find: two passages in one section stay two (CodAM, 2026-12-18)"
    assert GATES, "no gate record found"
    real = "\n".join(p.read_text(encoding="utf-8") for p in GATES)
    for ref in ("2nephi 12:5", "2nephi 6:9", "alma 56:44"):
        assert any(NEG.search(q) for _, q in mentions(real, ref)), f"must-find on the real record: {ref}"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("refs", nargs="*")
    ap.add_argument("--refs", dest="file")
    a = ap.parse_args()
    calibrate()
    src = a.refs + (Path(a.file).read_text(encoding="utf-8").splitlines() if a.file else [])
    refs = list(dict.fromkeys(m.group(0) for s in src for m in KEY.finditer(s)))
    if not refs:
        sys.exit("no verse key read (write them as '2nephi 12:5')")
    text = "\n".join(p.read_text(encoding="utf-8") for p in GATES)
    quiet = [r for r in refs if frozen(r)]
    hit = {r: [(s, q) for s, q in mentions(text, r) if NEG.search(q)] for r in refs if r not in quiet}
    for r, rows in hit.items():
        for s, q in rows:
            print(f"{r}  [sec. {s}]  {q}")
    n = sum(bool(v) for v in hit.values())
    print(f"gate_history: {len(refs)} verses read; {n} with an earlier passage to read; {len(quiet)} in frozen gold chapters not printed")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
