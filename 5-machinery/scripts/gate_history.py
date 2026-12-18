"""What earlier gates said about a verse: run it on every verse before a lens packet or a hold release.

Why: m204 released 2 Ne 12:5, 2 Ne 6:9 and Alma 56:44 at layouts an earlier gate had turned down. The packets did not show
the earlier verdicts, so the lenses could not weigh them (found 2026-12-18). A mention is not a verdict on today's layout:
read it, then say in the packet what was turned down and why, or that a later ruling overtook it.

Usage: py -3 -I 5-machinery/scripts/gate_history.py "2nephi 12:5" "alma 56:44" ...   or   --refs FILE (a verse key in each line)
       gate_history.py --annotate PACKET   writes the earlier verdicts under each '## Item N: <verse>' heading
       gate_history.py --check PACKET      exit 1 if an item leaves out a section that turned its verse down; run it before a lens starts
Exit 1 when a verse was turned down, kept or held before, so a packet builder can stop on it. Frozen-gold verses are counted, not printed.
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


ITEM = re.compile(r"(?m)^## Item \d+: (.+?)\s*$")
NOTE = "Earlier gate, sec. "


def items(packet: str) -> list:
    """(verse, start of body, end of body) for each packet item."""
    ms = list(ITEM.finditer(packet))
    return [(m.group(1), m.end(), ms[i + 1].start() if i + 1 < len(ms) else len(packet)) for i, m in enumerate(ms)]


def turned_down(text: str, ref: str) -> dict:
    """section -> passage, for the sections that rejected, doubted, kept or held the verse."""
    return {s: q for s, q in mentions(text, ref) if NEG.search(q)}


def omitted(packet: str, text: str) -> list:
    return [(r, s) for r, a, z in items(packet) for s in turned_down(text, r) if NOTE + s + ":" not in packet[a:z]]


def annotate(packet: str, text: str) -> str:
    for r, a, z in reversed(items(packet)):
        rows = [f"{NOTE}{s}: {q}" for s, q in turned_down(text, r).items() if NOTE + s + ":" not in packet[a:z]]
        if rows:
            packet = packet[:a] + "\n\n" + "\n".join(rows) + "\n(Weigh it: is this the same join or break, and has a later ruling overtaken it?)" + packet[a:]
    return packet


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
    pk = "# p\n## Item 1: 2nephi 12:5\nNow\n> a\n## Item 2: mosiah 14:17\nNow\n"
    assert omitted(pk, t) == [("2nephi 12:5", "7")], "must-find an item that omits an earlier verdict, and only that one"
    assert omitted(annotate(pk, t), t) == [] and annotate(annotate(pk, t), t) == annotate(pk, t), "annotate fills it, once"
    assert GATES, "no gate record found"
    real = "\n".join(p.read_text(encoding="utf-8") for p in GATES)
    for ref in ("2nephi 12:5", "2nephi 6:9", "alma 56:44"):
        assert any(NEG.search(q) for _, q in mentions(real, ref)), f"must-find on the real record: {ref}"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("refs", nargs="*")
    ap.add_argument("--refs", dest="file")
    ap.add_argument("--annotate")
    ap.add_argument("--check")
    a = ap.parse_args()
    calibrate()
    if a.annotate or a.check:
        p = Path(a.annotate or a.check)
        pk, text = p.read_text(encoding="utf-8"), "\n".join(x.read_text(encoding="utf-8") for x in GATES)
        its = items(pk)
        bad = [r for r, _, _ in its if not KEY.fullmatch(r)]
        if not its or bad:
            sys.exit(f"REFUSED: {p.name} has {len(its)} items, {len(bad)} without a verse key ('## Item 1: 2nephi 12:5')")
        if a.annotate:
            p.write_text(annotate(pk, text), encoding="utf-8", newline="\n")
            pk = p.read_text(encoding="utf-8")
        miss = omitted(pk, text)
        print(f"gate_history: {p.name}: {len(its)} items, {len(miss)} earlier verdicts left out" + "".join(f"\n  {r}: sec. {s}" for r, s in miss))
        return 1 if miss else 0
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
    print(f"gate_history: {len(refs)} verses read; {n} turned down, kept or held before; {len(quiet)} in frozen gold chapters not printed")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
