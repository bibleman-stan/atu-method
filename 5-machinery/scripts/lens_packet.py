"""The one way to prepare, check and close a lens packet (gates sec. 131 and 132; design with CodAM, 2026-12-18).

Why: {FW-PUNCT} says a verdict that decides a break is made on stripped text. The m204 packets showed the punctuation, named the
live layout, and left out what earlier gates had said. The first tool checked less than it built; this one repeats every check.

  lens_packet.py prepare --items ITEMS.json --out DIR --seed N    ITEMS: [{"ref": "alma 7:5", "layouts": {"now": [...], "new": [...]}}]
        Optional "planted": "over-merge" | "atomicity" beside a layout name in "fault" marks a planted fault, e.g. "fault": {"new": "over-merge"}.
  lens_packet.py verify DIR       repeats every check on the files as they stand; run it just before a lens starts
  lens_packet.py tally DIR        after both lenses: every item has a verdict on both layouts, and the planted faults were caught
  lens_packet.py reconcile DIR    after the tally: each earlier gate passage on these verses has a written disposition

What DIR holds: packet.md (all a lens may read), packet.json (the data it is made from), key.json (which layout is which),
history.json (earlier passages, to be judged after the verdicts are in), receipt.json (the hashes and the source revisions).
The lens sees bare words, two layouts in a random order, no word about which is live, and no earlier verdict.
Frozen and unscored gold chapters are refused: counted, never named.
Lens files: lens-overmerge.json and lens-atomicity.json, {"1": {"ref": "...", "1": {"verdict", "rule", "note"}, "2": {...}}, ...}.
"""
import argparse
import hashlib
import importlib.util
import json
import random
import re
import sys
import tempfile
from pathlib import Path


def _load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


op, gh = _load("owed_probes"), _load("gate_history")
WORD = re.compile(r"[A-Za-z]+(?:['\u2019][A-Za-z]+)*(?:-[A-Za-z]+)*")
LENSES = ("overmerge", "atomicity")
DISPOSITIONS = {"same-layout", "other-layout", "overtaken", "not-a-verdict"}
HEAD = "# Lens packet. Each item shows one verse laid out two ways. The text is bare words: no punctuation is shown."


def names(ref: str) -> set:
    """The forms the parse tags PROPN in this verse. A hyphenated or possessive name counts by its parts."""
    book, cv = ref.rsplit(" ", 1)
    toks = [t for s in op.parse(book).get(cv, []) for t in s]
    assert toks, f"INPUT INCOMPLETE: no parse for {ref}"
    return {p for t in toks if t[3] == "PROPN" for p in re.findall(r"[A-Za-z]+", t[5])}


def strip(lines: list, propn: set) -> list:
    """Bare words. A word keeps its capital only if it opens the verse, is I or O, or is a name."""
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


def words(lines: list) -> list:
    return [w for line in lines for w in op.norm(line)]


def render(items: list) -> str:
    md = [HEAD, ""]
    for it in items:
        md += [f"## Item {it['n']}: {it['ref']}", ""]
        for k in ("1", "2"):
            md += [f"Layout {k}:", *("> " + x for x in it.get(k) or []), ""]
    return "\n".join(md)


def faults(items: list, text, propn, sealed) -> list:
    """Everything wrong with the data of a packet. Used on a fresh one and on one read back, so neither is checked less."""
    bad = []
    shut = [it for it in items if sealed(it["ref"])]
    if shut:
        bad.append(f"{len(shut)} items in frozen or unscored gold chapters")
    if not items:
        bad.append("no items")
    if [it["n"] for it in items] != list(range(1, len(items) + 1)) or len({it["ref"] for it in items}) != len(items):
        bad.append("item numbers or verses repeat or skip")
    for it in items:
        if it in shut:
            continue
        r, want = it["ref"], text(it["ref"])
        if not want:
            bad.append(f"{r}: no such verse")
            continue
        for k in ("1", "2"):
            if not it.get(k) or any(not x.strip() for x in it[k]):
                bad.append(f"{r}: layout {k} is missing or has an empty line")
            elif words(it[k]) != words(want):
                bad.append(f"{r}: layout {k} does not hold the words of the verse")
            elif strip(it[k], propn(r)) != it[k]:
                bad.append(f"{r}: layout {k} shows a mark or a capital no name explains")
        if it.get("1") == it.get("2"):
            bad.append(f"{r}: the two layouts are the same")
    return bad


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def put(p: Path, obj) -> None:
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def get(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def live_text(ref: str) -> list:
    return op.lines().get(ref, [])


def sealed(ref: str) -> bool:
    m = re.fullmatch(r"([1-4]?[a-z][a-z-]*) (\d+):\d+", ref)
    return bool(m) and int(m.group(2)) in op.GOLD.get(m.group(1), ())


def gates() -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in gh.GATES)


def prepare(src: list, out: Path, seed: int, text=live_text, propn=names, shut=sealed, record=gates, rev=None) -> list:
    """Write the packet, or return what is wrong and write nothing. Never over an earlier packet."""
    if (out / "packet.json").exists():
        return [f"{out.name} already holds a packet"]
    if any(shut(s["ref"]) for s in src):
        return [f"{sum(shut(s['ref']) for s in src)} items in frozen or unscored gold chapters"]
    rnd, items, key = random.Random(seed), [], {}
    src = list(src)
    rnd.shuffle(src)
    for n, s in enumerate(src, 1):
        order = sorted(s["layouts"])
        if len(order) != 2 or not text(s["ref"]):
            return [f"{s['ref']}: needs two layouts and a verse of the text"]
        rnd.shuffle(order)
        pn = propn(s["ref"])
        items.append({"n": n, "ref": s["ref"], "1": strip(s["layouts"][order[0]], pn), "2": strip(s["layouts"][order[1]], pn)})
        key[str(n)] = {"ref": s["ref"], "1": order[0], "2": order[1], "fault": s.get("fault", {})}
    bad = faults(items, text, propn, shut)
    if bad:
        return bad
    rec = record()
    hist = [{"ref": it["ref"], "sec": sec, "passage": q, "disposition": "", "why": ""} for it in items for sec, q in gh.mentions(rec, it["ref"]) if gh.NEG.search(q)]
    out.mkdir(parents=True, exist_ok=True)
    put(out / "packet.json", items)
    (out / "packet.md").write_text(render(items), encoding="utf-8", newline="\n")
    put(out / "key.json", key)
    put(out / "history.json", hist)
    put(out / "receipt.json", {"seed": seed, "revisions": rev or {k: op._git(op.REPOS[k], "rev-parse", "HEAD").strip() for k in ("bofm", "hub")},
                               "sha256": {f: sha(out / f) for f in ("packet.json", "packet.md", "key.json")}})
    return []


def verify(d: Path, text=live_text, propn=names, shut=sealed) -> list:
    miss = [f for f in ("packet.json", "packet.md", "key.json", "history.json", "receipt.json") if not (d / f).is_file()]
    if miss:
        return ["missing: " + ", ".join(miss)]
    items, rc, key = get(d / "packet.json"), get(d / "receipt.json"), get(d / "key.json")
    bad = faults(items, text, propn, shut)
    if (d / "packet.md").read_text(encoding="utf-8") != render(items):
        bad.append("packet.md is not what packet.json renders to")
    bad += [f"{f} changed since it was prepared" for f, h in rc["sha256"].items() if sha(d / f) != h]
    if {k: v["ref"] for k, v in key.items()} != {str(it["n"]): it["ref"] for it in items}:
        bad.append("key.json is for other items")
    return bad


def verdicts(d: Path) -> tuple:
    """({lens: {n: {"now": verdict row, "new": ...}}}, what is wrong)."""
    key, out, bad = get(d / "key.json"), {}, []
    for lens in LENSES:
        p = d / f"lens-{lens}.json"
        if not p.is_file():
            bad.append(f"no {p.name}")
            continue
        got, out[lens] = get(p), {}
        for n, k in key.items():
            row = got.get(n) or {}
            if row.get("ref") != k["ref"] or any((row.get(x) or {}).get("verdict") not in ("clear", "reject") for x in ("1", "2")):
                bad.append(f"{lens} item {n}: not a whole verdict on {k['ref']}")
            else:
                out[lens][n] = {k[x]: row[x] for x in ("1", "2")}
    for n, k in key.items():
        for name, kind in k["fault"].items():
            lens = {"over-merge": "overmerge", "atomicity": "atomicity"}[kind]
            if out.get(lens, {}).get(n, {}).get(name, {}).get("verdict") != "reject":
                bad.append(f"item {n}: the {lens} lens missed the planted fault")
    return out, bad


def unsettled(d: Path, record=gates) -> list:
    """Earlier passages with no disposition, or that the file lost. Asked only when the verdicts are in, so no reader is anchored."""
    if verdicts(d)[1]:
        return ["the verdicts are not in: " + verdicts(d)[1][0]]
    hist, rec = get(d / "history.json"), record()
    have = [(h["ref"], h["passage"]) for h in hist]
    now = [(it["ref"], q) for it in get(d / "packet.json") for _, q in gh.mentions(rec, it["ref"]) if gh.NEG.search(q)]
    bad = [f"{r}: an earlier passage is not in history.json" for r, q in dict.fromkeys(now) if have.count((r, q)) < now.count((r, q))]
    return bad + [f"{h['ref']} sec. {h['sec']}: no disposition" for h in hist if h["disposition"] not in DISPOSITIONS or len(h["why"]) < 10]


def calibrate() -> None:
    """Invented text only. CodAM's cases of 2026-12-18 are the must-finds."""
    pn = {"Lord", "Nephi"}
    assert strip(["And it came to pass, that Nephi said:", "Behold, O Lord, I go; Father's-house."], pn) == [
        "And it came to pass that Nephi said", "behold O Lord I go father's-house"], "strip"
    verse = ["and nephi said", "behold i go"]
    kw = {"text": lambda r: verse if r != "zz 9:9" else [], "propn": lambda r: pn, "shut": lambda r: r == "ether 1:1"}
    src = [{"ref": "alma 1:1", "layouts": {"now": ["And Nephi said,", "Behold, I go"], "new": ["And Nephi said: Behold I go."]}, "fault": {"new": "over-merge"}}]
    rec = "## 7. X\n- Alma 1:1 rejected.\n- Alma 1:1 is on hold too.\n"
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "p"
        go = lambda s=src, o=d: prepare(s, o, 1, record=lambda: rec, rev={}, **kw)
        assert go() == [] and verify(d, **kw) == [], f"must-not: a good packet, got {verify(d, **kw)}"
        assert go() != [], "must refuse to write over a packet"
        md = (d / "packet.md").read_text(encoding="utf-8")
        assert "hold too" not in md and "now" not in md.lower().split("## item")[1] and "reject" not in md, "must-not: the lens sees a verdict or which layout is live"
        for why, name, old, new in (("a heading with no layouts", "packet.json", '"1": [', '"x": ['), ("other words", "packet.json", "Nephi said", "Nephi spake"),
                                    ("a mark", "packet.json", "behold I go", "behold, I go"), ("a mark in the text only", "packet.md", "behold I go", "behold, I go"),
                                    ("a line without its '>'", "packet.md", "> behold", "behold"), ("the key changed", "key.json", '"now"', '"old"')):
            p = d / name
            good = p.read_text(encoding="utf-8")
            assert old in good, f"stale case: {why}"
            p.write_text(good.replace(old, new, 1), encoding="utf-8", newline="\n")
            assert verify(d, **kw), f"must-find: {why}"
            p.write_text(good, encoding="utf-8", newline="\n")
        for why, s in (("frozen", [{**src[0], "ref": "ether 1:1"}]), ("no verse", [{**src[0], "ref": "zz 9:9"}]), ("nothing", []),
                       ("the same layout twice", [{**src[0], "layouts": {"now": verse, "new": verse}}]),
                       ("other words", [{**src[0], "layouts": {"now": verse, "new": ["and nephi said", "behold i went"]}}])):
            got = go(s, Path(t) / why)
            assert got and not (Path(t) / why / "packet.md").exists(), f"must refuse: {why}"
            assert why != "frozen" or "ether" not in str(got), "a frozen verse is counted, never named"
        key = get(d / "key.json")["1"]
        row = {"ref": "alma 1:1", **{x: {"verdict": "reject" if key[x] == "new" else "clear"} for x in ("1", "2")}}
        assert unsettled(d, lambda: rec), "must-not settle history before the verdicts"
        put(d / "lens-atomicity.json", {"1": {**row, "1": {"verdict": "clear"}, "2": {"verdict": "clear"}}})
        put(d / "lens-overmerge.json", {"1": {**row, "1": {"verdict": "clear"}, "2": {"verdict": "clear"}}})
        assert any("planted" in b for b in verdicts(d)[1]), "must-find: a missed planted fault"
        put(d / "lens-overmerge.json", {"1": {"ref": "alma 1:1", "1": row["1"]}})
        assert verdicts(d)[1], "must-find: a layout with no verdict"
        put(d / "lens-overmerge.json", {"1": row})
        assert verdicts(d)[1] == [] and verdicts(d)[0]["overmerge"]["1"]["new"]["verdict"] == "reject", "tally"
        h = get(d / "history.json")
        assert len(h) == 2 and len(unsettled(d, lambda: rec)) == 2, "must-find: two passages in one section, both open"
        h = [{**x, "disposition": "other-layout", "why": "it judged another cut"} for x in h]
        put(d / "history.json", h[:1])
        assert unsettled(d, lambda: rec), "must-find: a passage dropped from history.json"
        put(d / "history.json", h)
        assert unsettled(d, lambda: rec) == [], "must-not: settled history"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=("prepare", "verify", "tally", "reconcile"))
    ap.add_argument("dir", nargs="?")
    ap.add_argument("--items")
    ap.add_argument("--out")
    ap.add_argument("--seed", type=int)
    a = ap.parse_args()
    calibrate()
    if a.do == "prepare":
        if not (a.items and a.out and a.seed is not None):
            sys.exit("prepare needs --items, --out and --seed")
        d = Path(a.out)
        bad = prepare(get(Path(a.items)), d, a.seed) or verify(d)
    else:
        if not a.dir:
            sys.exit(f"{a.do} needs the packet folder")
        d = Path(a.dir)
        bad = verify(d)
        if not bad and a.do == "tally":
            got, bad = verdicts(d)
            key = get(d / "key.json")
            for lens, rows in got.items():
                real = {n: r for n, r in rows.items() if not key[n]["fault"]}
                for name in sorted({k for r in real.values() for k in r}):
                    print(f"{lens}: {sum(r[name]['verdict'] == 'reject' for r in real.values())} of {len(real)} reject the layout '{name}'")
        if not bad and a.do == "reconcile":
            bad = unsettled(d)
    if bad:
        print(f"lens_packet {a.do}: REFUSED, {len(bad)} faults" + "".join("\n  " + b for b in bad[:20]))
        return 1
    print(f"lens_packet {a.do}: {d.name}: {len(get(d / 'packet.json'))} items, no fault; {len(get(d / 'history.json'))} earlier passages to settle after the verdicts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
