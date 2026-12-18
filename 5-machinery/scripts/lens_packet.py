"""Build or check a lens packet on stripped text (m95, m206; {FW-PUNCT}).

"An adjudication that decides a break is made on punctuation-stripped text. A verdict reached on punctuated text stands only
where a stripped rerun agrees." The m204 packets (2026-12-16 and -17) showed the edition's punctuation, so their verdicts need a
stripped rerun (gates sec. 131). Nothing checked; this does.

  lens_packet.py --build ITEMS.json --out PACKET   ITEMS: [{"ref": "alma 7:5", "now": [lines], "new": [lines]}, ...]
  lens_packet.py --check PACKET                    exit 1 if a verse line shows a mark or a capital that stands for one
A word keeps its capital only if it opens the verse, is I or O, or the parse tags it PROPN in that verse. Any mark goes; an
apostrophe inside a word stays. Earlier verdicts are added by gate_history.py --annotate, unless the run is a blind rerun.
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("owed_probes", Path(__file__).with_name("owed_probes.py"))
op = importlib.util.module_from_spec(spec)
spec.loader.exec_module(op)
WORD = re.compile(r"[A-Za-z]+(?:['\u2019][A-Za-z]+)*(?:-[A-Za-z]+)*")
ITEM = re.compile(r"(?m)^## Item \d+: (.+?)\s*$")


def names(ref: str) -> set:
    """The forms the parse tags PROPN in this verse. A hyphenated or possessive name counts by its parts."""
    book, cv = ref.rsplit(" ", 1)
    toks = [t for s in op.parse(book).get(cv, []) for t in s]
    assert toks, f"INPUT INCOMPLETE: no parse for {ref}"
    return {p for t in toks if t[3] == "PROPN" for p in re.findall(r"[A-Za-z]+", t[5])}


def strip(lines: list, propn: set) -> list:
    out, first = [], True
    for line in lines:
        ws = []
        for w in WORD.findall(line):
            head = re.match(r"[A-Za-z]+", w).group(0)
            if not (first or w in ("I", "O") or head in propn):
                w = w[0].lower() + w[1:]
            first = False
            ws.append(w)
        if ws:
            out.append(" ".join(ws))
    return out


def build(items: list) -> str:
    md = ["# Lens packet. Each item shows a verse's lines in layout A and in layout B. The text is bare words: no punctuation is shown.", ""]
    for i, it in enumerate(items, 1):
        pn = names(it["ref"])
        a, b = strip(it["now"], pn), strip(it["new"], pn)
        assert " ".join(a).lower() == " ".join(b).lower(), f"{it['ref']}: the two layouts do not hold the same words"
        assert a != b, f"{it['ref']}: the two layouts are the same"
        md += [f"## Item {i}: {it['ref']}", "", "A:", *("> " + x for x in a), "", "B:", *("> " + x for x in b), ""]
    return "\n".join(md)


def marks(packet: str, propn=names) -> list:
    """(verse, line) for each verse line that still shows a mark, or a capital no name or verse opening explains."""
    out, ms = [], list(ITEM.finditer(packet))
    for i, m in enumerate(ms):
        body, pn, opens = packet[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(packet)], propn(m.group(1)), True
        for line in body.splitlines():
            if not line.startswith(">"):
                opens = True
                continue
            if strip([line[1:]], pn if not opens else pn | set(re.findall(r"^\s*([A-Za-z]+)", line[1:]))) != [re.sub(r"^> ?", "", line)] or (
                    not opens and (w := re.match(r"> ?([A-Z][a-z]*)", line)) and w.group(1) not in pn | {"I", "O"}):
                out.append((m.group(1), line))
            opens = False
    return out


def calibrate() -> None:
    pn = {"Lord", "Nephi"}
    assert strip(["And it came to pass, that Nephi said:", "Behold, O Lord, I go; Father's-house."], pn) == [
        "And it came to pass that Nephi said", "behold O Lord I go father's-house"], "strip"
    ok = "## Item 1: x 1:1\n\nA:\n> And Nephi said\n> behold I go\n\nB:\n> And Nephi said behold I go\n"
    assert marks(ok, lambda r: pn) == [], f"must-not: a stripped packet, got {marks(ok, lambda r: pn)}"
    for bad in (ok.replace("behold I go\n\n", "behold, I go\n\n"), ok.replace("> behold", "> Behold"), ok.replace("said behold", "said Behold")):
        assert len(marks(bad, lambda r: pn)) == 1, f"must-find a mark or a sentence capital: {bad!r}"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--build")
    ap.add_argument("--out")
    ap.add_argument("--check")
    a = ap.parse_args()
    calibrate()
    if a.build:
        text = build(json.loads(Path(a.build).read_text(encoding="utf-8")))
        Path(a.out).write_text(text, encoding="utf-8", newline="\n")
    if not (a.check or a.out):
        sys.exit("nothing to do: give --build and --out, or --check")
    pk = Path(a.check or a.out).read_text(encoding="utf-8")
    n, bad = len(ITEM.findall(pk)), marks(pk)
    if not n:
        sys.exit("REFUSED: no items read ('## Item 1: alma 7:5')")
    print(f"lens_packet: {n} items, {len(bad)} verse lines that show punctuation" + "".join(f"\n  {r}: {x[:90]}" for r, x in bad[:5]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
