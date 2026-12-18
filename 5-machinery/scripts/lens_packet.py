"""The one way to prepare, check and close a lens packet (gates sec. 131 and 132; design with CodAM, 2026-12-18).

Why: {FW-PUNCT} says a verdict that decides a break is made on stripped text. The m204 packets showed the punctuation, named the
live layout, and left out what earlier gates had said. Every judgment must stay tied to the exact words and layouts its reader saw.

  lens_packet.py prepare --items ITEMS.json --out DIR    ITEMS: [{"ref": "alma 7:5", "layouts": {"now": [...], "new": [...]}, "live": "now"}]
        "live" names the layout that is on readers-bofm HEAD (v5-pregold); it is checked. "fault": {"new": "over-merge" | "atomicity"}
        marks a planted fault. DIR must be new or empty. The shuffle seed is random and kept in the receipt.
  lens_packet.py verify DIR       repeats every check on the files as they stand; run it just before a lens starts
  lens_packet.py tally DIR        after both lenses: whole verdicts on these very layouts, planted faults caught; writes tally.json
  lens_packet.py reconcile DIR    after the tally: each earlier gate passage on these verses has a written disposition
  lens_packet.py applies DIR      before acting on a verdict: is the layout that was judged live still the live one?

What DIR holds: packet.md (all a lens may read), packet.json (one word stream per verse, and where each layout breaks it), key.json
(which layout is which), history.json (earlier passages, judged after the verdicts are in), receipt.json (hashes, revisions, seed),
and lens-overmerge.json and lens-atomicity.json: shells that already carry the packet's hash. A lens fills in "verdicts" and nothing else:
  {"1": {"ref": "...", "1": {"verdict": "clear" | "reject", "rule": "...", "line": "...", "note": "..."}, "2": {...}}, ...}
A reject needs a rule and a note; a clear may stand alone.
The lens sees bare words, two layouts in a random order that differ only in their line ends, and no earlier verdict.
Frozen and unscored gold chapters are refused: counted, never named.
"""
import argparse
import hashlib
import importlib.util
import json
import random
import re
import secrets
import sys
import tempfile
from functools import lru_cache
from pathlib import Path


def _load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


op, gh = _load("owed_probes"), _load("gate_history")
WORD = re.compile(r"[A-Za-z]+(?:['\u2019][A-Za-z]+)*(?:-[A-Za-z]+)*")
LENSES = {"overmerge": "over-merge", "atomicity": "atomicity"}
DISPOSITIONS = {"same-layout", "other-layout", "overtaken", "not-a-verdict"}
HASHED = ("packet.json", "packet.md", "key.json", "history")
HEAD = "# Lens packet. Each item shows one verse laid out two ways. The text is bare words: no punctuation is shown."


def names(ref: str) -> set:
    """The forms the parse tags PROPN in this verse. A hyphenated or possessive name counts by its parts."""
    book, cv = ref.rsplit(" ", 1)
    toks = [t for s in op.parse(book).get(cv, []) for t in s]
    assert toks, f"INPUT INCOMPLETE: no parse for {ref}"
    return {p for t in toks if t[3] == "PROPN" for p in re.findall(r"[A-Za-z]+", t[5])}


def stream(lines: list, propn: set) -> list:
    """The verse as one list of bare words. The first word is capital; after it only I, O and names are."""
    out = []
    for w in WORD.findall(" ".join(lines)):
        keep = w in ("I", "O") or re.match(r"[A-Za-z]+", w).group(0) in propn
        out.append(w[0].upper() + w[1:] if not out else w if keep else w[0].lower() + w[1:])
    return out


def ends(lines: list) -> list:
    """Word counts at which the layout breaks a line (the verse end is not a break)."""
    out, n = [], 0
    for line in lines:
        n += len(WORD.findall(line))
        out.append(n)
    return sorted(set(out) - {0, n})


def cut(tokens: list, breaks: list) -> list:
    at = [0, *breaks, len(tokens)]
    return [" ".join(tokens[a:b]) for a, b in zip(at, at[1:])]


def words(lines: list) -> list:
    return [w for line in lines for w in op.norm(line)]


def same(a: list, b: list) -> bool:
    """The same lines, by words alone."""
    k = lambda ls: [op.norm(x) for x in ls if op.norm(x)]
    return k(a) == k(b)


def render(items: list) -> str:
    md = [HEAD, ""]
    for it in items:
        md += [f"## Item {it['n']}: {it['ref']}", ""]
        for k in ("1", "2"):
            md += [f"Layout {k}:", *("> " + x for x in cut(it["tokens"], it[k])), ""]
    return "\n".join(md)


def faults(items: list, key: dict, text, propn, shut) -> list:
    """Everything wrong with a packet's data. Used on a fresh one and on one read back, so neither is checked less."""
    bad, closed = [], [it for it in items if shut(it["ref"])]
    if closed:
        bad.append(f"{len(closed)} items in frozen or unscored gold chapters")
    if not items:
        bad.append("no items")
    if [it["n"] for it in items] != list(range(1, len(items) + 1)) or len({it["ref"] for it in items}) != len(items):
        bad.append("item numbers or verses repeat or skip")
    if {k: v.get("ref") for k, v in key.items()} != {str(it["n"]): it["ref"] for it in items}:
        return bad + ["key.json is for other items"]
    for it in items:
        if it in closed:
            continue
        r, live, toks, k = it["ref"], text(it["ref"]), it.get("tokens") or [], key[str(it["n"])]
        if set(it) != {"n", "ref", "tokens", "1", "2"} or not live:
            bad.append(f"{r}: {'no such verse' if not live else 'fields missing or unknown'}")
        elif words(toks) != words(live) or stream(toks, propn(r)) != toks:
            bad.append(f"{r}: not the bare words of the verse")
        elif any(b != sorted(set(b)) or not all(0 < x < len(toks) for x in b) for b in (it["1"], it["2"])):
            bad.append(f"{r}: a line end that is not in the verse")
        elif it["1"] == it["2"]:
            bad.append(f"{r}: the two layouts are the same")
        elif k.get("1") == k.get("2") or k.get("live") not in (k.get("1"), k.get("2")) or not set(k.get("fault", {})) <= {k["1"], k["2"]} - {k["live"]}:
            bad.append(f"{r}: key.json does not say which layout is live, or plants a fault in the live one")
        elif not same(cut(toks, it["1" if k["1"] == k["live"] else "2"]), live):
            bad.append(f"{r}: the layout named live is not the edition's")
    return bad


def digest(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def put(p: Path, obj) -> None:
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def get(p: Path):
    def once(pairs):
        assert len({k for k, _ in pairs}) == len(pairs), f"{p.name}: a key stands twice"
        return dict(pairs)
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=once)


def hashes(d: Path) -> dict:
    """The hash of each part that must not change. Of history.json, only the passages: the dispositions are written later."""
    h = digest(json.dumps([[x["ref"], x["sec"], x["passage"]] for x in get(d / "history.json")], ensure_ascii=False).encode("utf-8"))
    return {f: h if f == "history" else digest((d / f).read_bytes()) for f in HASHED}


@lru_cache(None)
def edition(rev: str) -> dict:
    """verse -> its v5-pregold lines at that readers-bofm revision."""
    out, files = {}, op._git(op.BOFM, "ls-tree", "--name-only", rev, "data/text-files/v5-pregold/").split()
    files = [f for f in files if f.endswith("-v5.txt")]
    for f in files:
        book = re.sub(r"^\d+-|-2020.*$", "", f.rsplit("/", 1)[1]).replace("words_of_mormon", "words-of-mormon").replace("_", "")
        cur = None
        for s in (x.strip() for x in op._git(op.BOFM, "show", f"{rev}:{f}").splitlines()):
            if re.fullmatch(r"\d+:\d+", s):
                cur = f"{book} {s}"
                out[cur] = []
            elif s and cur:
                out[cur].append(s)
    assert len(files) == op.BOOKS and len(out) == 6604, f"INPUT INCOMPLETE: {len(out)} verses at {rev[:9]}"
    return out


def sealed(ref: str) -> bool:
    m = re.fullmatch(r"([1-4]?[a-z][a-z-]*) (\d+):\d+", ref)
    return bool(m) and int(m.group(2)) in op.GOLD.get(m.group(1), ())


def gates() -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in gh.GATES)


def heads() -> dict:
    return {k: op._git(op.REPOS[k], "rev-parse", "HEAD").strip() for k in ("bofm", "hub")}


def prepare(src: list, out: Path, text=edition, propn=names, shut=sealed, record=gates, revs=heads, seed=None) -> list:
    """Write the packet, or return what is wrong and write nothing."""
    if out.exists() and any(out.iterdir()):
        return [f"{out.name} is not empty: a packet never shares a folder with earlier verdicts"]
    if any(shut(s["ref"]) for s in src):
        return [f"{sum(shut(s['ref']) for s in src)} items in frozen or unscored gold chapters"]
    seed = secrets.randbits(64) if seed is None else seed
    rnd, rev, items, key = random.Random(seed), revs(), [], {}
    now = lambda r: text(rev["bofm"]).get(r, [])
    src = list(src)
    rnd.shuffle(src)
    for n, s in enumerate(src, 1):
        order = sorted(s["layouts"])
        if len(order) != 2 or s.get("live") not in order or not now(s["ref"]):
            return [f"{s['ref']}: needs two layouts, the name of the live one, and a verse of the text"]
        if words(s["layouts"][order[0]]) != words(s["layouts"][order[1]]):
            return [f"{s['ref']}: the two layouts do not hold the same words"]
        rnd.shuffle(order)
        items.append({"n": n, "ref": s["ref"], "tokens": stream(s["layouts"][s["live"]], propn(s["ref"])), **{x: ends(s["layouts"][order[i]]) for i, x in enumerate("12")}})
        key[str(n)] = {"ref": s["ref"], "1": order[0], "2": order[1], "live": s["live"], "fault": s.get("fault", {})}
    bad = faults(items, key, now, propn, shut)
    if bad:
        return bad
    rec = record()
    out.mkdir(parents=True, exist_ok=True)
    put(out / "packet.json", items)
    (out / "packet.md").write_text(render(items), encoding="utf-8", newline="\n")
    put(out / "key.json", key)
    put(out / "history.json", [{"ref": it["ref"], "sec": sec, "passage": q, "disposition": "", "why": ""}
                               for it in items for sec, q in gh.mentions(rec, it["ref"]) if gh.NEG.search(q)])
    put(out / "receipt.json", {"seed": seed, "revisions": rev, "sha256": hashes(out)})
    for lens in LENSES:
        put(out / f"lens-{lens}.json", {"packet_sha256": digest((out / "packet.md").read_bytes()), "lens": lens, "verdicts": {}})
    return []


def verify(d: Path, text=edition, propn=names, shut=sealed) -> list:
    """Is this still the packet its receipt names, true to the edition revision the receipt names? A later commit does not spoil it."""
    miss = [f for f in ("packet.json", "packet.md", "key.json", "history.json", "receipt.json") if not (d / f).is_file()]
    if miss:
        return ["missing: " + ", ".join(miss)]
    rc = get(d / "receipt.json")
    if (set(rc) != {"seed", "revisions", "sha256"} or type(rc["seed"]) is not int or set(rc["sha256"]) != set(HASHED) or set(rc["revisions"]) != {"bofm", "hub"}
            or not all(re.fullmatch(r"[0-9a-f]{64}", str(h)) for h in rc["sha256"].values())
            or not all(re.fullmatch(r"[0-9a-f]{40}", str(h)) for h in rc["revisions"].values())):
        return ["receipt.json is not a whole receipt"]
    items, key = get(d / "packet.json"), get(d / "key.json")
    bad = faults(items, key, lambda r: text(rc["revisions"]["bofm"]).get(r, []), propn, shut)
    bad += [f"{f} changed since it was prepared" for f, h in hashes(d).items() if rc["sha256"][f] != h]
    if not bad and (d / "packet.md").read_text(encoding="utf-8") != render(items):
        bad.append("packet.md is not what packet.json renders to")
    return bad


def verdicts(d: Path) -> tuple:
    """({lens: {n: {layout name: verdict row}}}, what is wrong)."""
    key, out, bad, want = get(d / "key.json"), {}, [], digest((d / "packet.md").read_bytes())
    for lens in LENSES:
        p, out[lens] = d / f"lens-{lens}.json", {}
        f = get(p) if p.is_file() else {}
        if f.get("packet_sha256") != want or f.get("lens") != lens:
            bad.append(f"{p.name} does not answer this packet")
            continue
        got = f.get("verdicts") or {}
        if set(got) != set(key):
            bad.append(f"{lens}: {len(set(key) - set(got))} items without a verdict, {len(set(got) - set(key))} that are not in the packet")
        for n in (n for n in key if n in got):
            rows = {x: got[n].get(x) or {} for x in ("1", "2")}
            if got[n].get("ref") != key[n]["ref"] or any(r.get("verdict") not in ("clear", "reject") for r in rows.values()):
                bad.append(f"{lens} item {n}: not a whole verdict on {key[n]['ref']}")
            elif any(r["verdict"] == "reject" and not (str(r.get("rule", "")).strip() and len(str(r.get("note", ""))) >= 10) for r in rows.values()):
                bad.append(f"{lens} item {n}: a reject without its rule and reason")
            else:
                out[lens][n] = {key[n][x]: rows[x] for x in ("1", "2")}
    for n, k in key.items():
        for name, kind in k["fault"].items():
            lens = next(x for x, v in LENSES.items() if v == kind)
            if n in out[lens] and out[lens][n][name]["verdict"] != "reject":
                bad.append(f"item {n}: the {lens} lens missed the planted fault")
    return out, bad


def sums(d: Path) -> dict:
    return {f: digest((d / f).read_bytes()) for f in ("packet.md", "key.json", *(f"lens-{x}.json" for x in LENSES))}


def tally(d: Path) -> tuple:
    """(rows per verse, what is wrong). Writes tally.json, tied to the packet and to the two lens files it counted."""
    got, bad = verdicts(d)
    if bad:
        return [], bad
    key, rows = get(d / "key.json"), []
    for n, k in key.items():
        if not k["fault"]:
            other = next(k[x] for x in ("1", "2") if k[x] != k["live"])
            rows.append({"n": n, "ref": k["ref"], "live": [x for x in LENSES if got[x][n][k["live"]]["verdict"] == "reject"],
                         "other": [x for x in LENSES if got[x][n][other]["verdict"] == "reject"]})
    put(d / "tally.json", {"sha256": sums(d), "rejected_by": rows})
    return rows, []


def unsettled(d: Path, record=gates) -> list:
    """Earlier passages with no disposition, or that the file lost. Asked only when the verdicts are in, so no reader is anchored."""
    if not (d / "tally.json").is_file() or get(d / "tally.json").get("sha256") != sums(d):
        return ["no tally of these verdicts: run tally first"]
    hist, rec = get(d / "history.json"), record()
    have = [(h["ref"], h["passage"]) for h in hist]
    now = [(it["ref"], q) for it in get(d / "packet.json") for _, q in gh.mentions(rec, it["ref"]) if gh.NEG.search(q)]
    bad = [f"{r}: an earlier passage is not in history.json" for r, q in dict.fromkeys(now) if have.count((r, q)) < now.count((r, q))]
    return bad + [f"{h['ref']} sec. {h['sec']}: no disposition" for h in hist if h["disposition"] not in DISPOSITIONS or len(h["why"]) < 10]


def moved(d: Path, text=edition, revs=heads) -> list:
    """Verses whose live lines are no longer the ones that were judged."""
    key, now = get(d / "key.json"), text(revs()["bofm"])
    return [it["ref"] for it in get(d / "packet.json") for k in [key[str(it["n"])]]
            if not same(cut(it["tokens"], it["1" if k["1"] == k["live"] else "2"]), now.get(it["ref"], []))]


def calibrate() -> None:
    """Invented text only. CodAM's cases of 2026-12-18 are the must-finds."""
    pn, A, B = {"Lord", "Nephi"}, "a" * 40, "b" * 40
    assert cut(stream(["And it came to pass, that Nephi said:", "Behold, O Lord, I go; Father's-house."], pn), [8]) == [
        "And it came to pass that Nephi said", "behold O Lord I go father's-house"], "strip"
    old, new = ["And Nephi said,", "Behold, I go"], ["and nephi said: Behold", "I go."]
    texts = {A: {"alma 1:1": old, "alma 1:2": old}, B: {"alma 1:1": new, "alma 1:2": old}}
    kw = {"text": lambda rev: texts[rev], "propn": lambda r: pn, "shut": lambda r: r == "ether 1:1"}
    src = [{"ref": "alma 1:1", "layouts": {"now": old, "new": new}, "live": "now", "fault": {"new": "over-merge"}}]
    rec = "## 7. X\n- Alma 1:1 rejected.\n- Alma 1:1 is on hold too.\n"
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "p"
        go = lambda s=src, o=d, seed=1: prepare(s, o, record=lambda: rec, revs=lambda: {"bofm": A, "hub": B}, seed=seed, **kw)
        assert go() == [] and verify(d, **kw) == [], f"must-not: a good packet, got {go()} {verify(d, **kw)}"
        md = (d / "packet.md").read_text(encoding="utf-8")
        assert not re.search(r"hold too|reject|\bnow\b|\bnew\b|live", md), "must-not: the lens sees a verdict or which layout is live"
        assert sorted(re.findall(r"(?m)^> .*", md)) == ["> And Nephi said", "> And Nephi said behold", "> I go", "> behold I go"], "the layouts differ only in line ends"
        for why, name, a, b in (("no layouts", "packet.json", '"1": [', '"x": ['), ("other words", "packet.json", '"said"', '"spake"'), ("a mark", "packet.json", '"behold"', '"behold,"'),
                                ("a mark in the text only", "packet.md", "> I go", "> I go."), ("a line without its '>'", "packet.md", "> I go", "I go"),
                                ("the names swapped", "key.json", '"live": "now"', '"live": "new"'), ("an empty receipt", "receipt.json", None, '{"sha256": {}}'),
                                ("a receipt one hash short", "receipt.json", '"history":', '"histories":'), ("an old passage reworded", "history.json", "on hold", "released")):
            p = d / name
            good = p.read_text(encoding="utf-8")
            assert a is None or a in good, f"stale case: {why}"
            p.write_text(b if a is None else good.replace(a, b, 1), encoding="utf-8", newline="\n")
            assert verify(d, **kw), f"must-find: {why}"
            p.write_text(good, encoding="utf-8", newline="\n")
        for why, s in (("frozen", [{**src[0], "ref": "ether 1:1"}]), ("no verse", [{**src[0], "ref": "alma 9:9"}]), ("nothing", []),
                       ("layouts that differ in capitals only", [{**src[0], "layouts": {"now": old, "new": ["and nephi said", "behold i go"]}}]),
                       ("other words", [{**src[0], "layouts": {"now": old, "new": ["and nephi said", "behold i went"]}}]),
                       ("a live layout that is not the edition's", [{**src[0], "live": "new", "fault": {}}]), ("a fault in the live layout", [{**src[0], "fault": {"now": "atomicity"}}])):
            got = go(s, Path(t) / why)
            assert got and not (Path(t) / why / "packet.md").exists(), f"must refuse: {why}"
            assert why != "frozen" or "ether" not in str(got), "a frozen verse is counted, never named"
        # verdicts
        key, sha = get(d / "key.json")["1"], digest((d / "packet.md").read_bytes())
        why = {"rule": "R", "note": "a long enough reason"}
        row = {"ref": "alma 1:1", **{x: {"verdict": "reject", **why} if key[x] == "new" else {"verdict": "clear"} for x in "12"}}
        clear = {"ref": "alma 1:1", "1": {"verdict": "clear"}, "2": {"verdict": "clear"}}
        om = lambda v, h=sha: put(d / "lens-overmerge.json", {"packet_sha256": h, "lens": "overmerge", "verdicts": v})
        assert verdicts(d)[1] and unsettled(d, lambda: rec), "must-find: empty shells"
        put(d / "lens-atomicity.json", {"packet_sha256": sha, "lens": "atomicity", "verdicts": {"1": clear}})
        for why_, v, h in (("a missed planted fault", {"1": clear}, sha), ("no verdict on a layout", {"1": {"ref": "alma 1:1", "1": row["1"]}}, sha), ("an item not in the packet", {"1": row, "2": row}, sha),
                           ("a verdict on another packet", {"1": row}, "0" * 64), ("a reject with no reason", {"1": {**row, **{x: {"verdict": "reject"} for x in "12"}}}, sha)):
            om(v, h)
            assert tally(d)[1] and not (d / "tally.json").exists(), f"must-find: {why_}"
        om({"1": row})
        assert tally(d) == ([], []) and len(unsettled(d, lambda: rec)) == 2, f"two passages in one section, both open: {unsettled(d, lambda: rec)}"
        assert go() and go(seed=2), "must refuse to prepare beside earlier verdicts"
        h = [{**x, "disposition": "other-layout", "why": "it judged another cut"} for x in get(d / "history.json")]
        put(d / "history.json", h)
        assert unsettled(d, lambda: rec) == [] and verify(d, **kw) == [], "must-not: settled history spoils the packet"
        assert unsettled(d, lambda: rec + "- Alma 1:1 is held.\n"), "must-find: a later passage"
        om({"1": {**row, "x": 1}})
        assert unsettled(d, lambda: rec), "must-find: a lens file changed after the tally"
        assert moved(d, kw["text"], lambda: {"bofm": A}) == [] and moved(d, kw["text"], lambda: {"bofm": B}) == ["alma 1:1"], "still live"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=("prepare", "verify", "tally", "reconcile", "applies"))
    ap.add_argument("dir", nargs="?")
    ap.add_argument("--items")
    ap.add_argument("--out")
    a = ap.parse_args()
    calibrate()
    if a.do == "prepare":
        if not (a.items and a.out):
            sys.exit("prepare needs --items and --out")
        d = Path(a.out)
        bad = prepare(get(Path(a.items)), d) or verify(d)
    else:
        if not a.dir:
            sys.exit(f"{a.do} needs the packet folder")
        d = Path(a.dir)
        bad = verify(d)
        if not bad and a.do == "tally":
            rows, bad = tally(d)
            if rows:
                for x, name in (("live", "the live layout"), ("other", "the other layout")):
                    print(f"{name}: {sum(bool(r[x]) for r in rows)} of {len(rows)} rejected (" + ", ".join(f"{sum(y in r[x] for r in rows)} by {y}" for y in LENSES) + ")")
        if not bad and a.do == "reconcile":
            bad = unsettled(d)
        if not bad and a.do == "applies":
            bad = [f"{r}: the live lines have changed since" for r in moved(d)]
    if bad:
        print(f"lens_packet {a.do}: REFUSED, {len(bad)} faults" + "".join("\n  " + b for b in bad[:20]))
        return 1
    print(f"lens_packet {a.do}: {d.name}: {len(get(d / 'packet.json'))} items, no fault; {len(get(d / 'history.json'))} earlier passages to settle after the verdicts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
