"""The one way to prepare, check and close a lens packet (gates sec. 131 and 132; design with CodAM, 2026-12-18).

Why: {FW-PUNCT} says a verdict that decides a break is made on stripped text. The m204 packets showed the punctuation, named the
live layout, and left out what earlier gates had said. Every judgment must stay tied to the exact words and layouts its reader saw.

  lens_packet.py prepare --items ITEMS.json --out DIR    ITEMS: [{"ref": "alma 7:5", "layouts": {"now": [...], "new": [...]}, "live": "now"}]
        "live" names the layout that is on readers-bofm HEAD (v5-pregold); it is checked. "fault": {"new": "over-merge" | "atomicity"}
        marks a planted fault. DIR must be new or empty. The shuffle seed is random and kept in the receipt.
  lens_packet.py verify DIR       repeats every check on the files as they stand; run it just before a lens starts
  lens_packet.py tally DIR        after both lenses: whole verdicts on these very layouts, planted faults caught; writes tally.json
  lens_packet.py reconcile DIR    after the tally: each earlier gate passage on these verses has a written disposition, and each fault
        a lens found in a live layout has a decision in decisions.json
  lens_packet.py outgoing FOLDER --items LINES.json    before lines go to the builder: LINES {"verses": {ref: {"lines": [...], "over": {line: why}}}}.
        Each layout must be one both lenses judged and cleared in some packet under FOLDER, and must hold no line any reader rejected for that
        verse in any packet, unless "over" says why that line stands. A repair can leave another fault untouched (CodAM, 2026-12-18).
  lens_packet.py applies DIR      before acting on a verdict: is the layout that was judged live still the live one?

What DIR holds: packet.md (all a lens may read), packet.json (one word stream per verse, and where each layout breaks it), key.json
(which layout is which), history.json (earlier passages, judged after the verdicts are in), receipt.json (hashes, revisions, seed),
and lens-overmerge.json and lens-atomicity.json: shells that already carry the packet's hash. A lens fills in "verdicts" and nothing else:
  {"1": {"ref": "...", "1": {"verdict": "clear" | "reject", "rule": "...", "line": "...", "note": "..."}, "2": {...}}, ...}
A reject needs a rule, a note and the offending line, word for word; further faults go in "also": [{"rule", "line", "note"}]. A clear may
stand alone. tally.json is always recomputed from the lens files, never trusted. It says of each fault whether the other layout has the
same line: if it does, going back repairs nothing. decisions.json (tally writes the shells) holds one row per fault in a live layout. Its
"fault" is a hash of the verse, layout, lens, line, rule and reason, so a decision answers that one fault: when a lens file changes, tally
keeps the decisions whose fault is unchanged, writes a new shell for the rest, and moves the old answers to decisions-old.json. Each row has
  cause (w354): "no-ruling", "lens-error", "misapplied" (the live line does not follow the ruling: a missed exception, a wrong parse, not
  built), "calibration", "opposed" (two rulings; both IDs), "against-ruling" (applied correctly, and the reason still holds), "weighed" or
  "unsettled". Search the rulings for the verse, read the ruling's exceptions and look at the parse before choosing one.
  disposition "restore" (the other layout, only if both lenses clear it), "retain" (the live line stands; say why), "third-layout" (neither
  will do) or "rule-conflict" (a ruling puts the boundary there: the live line stays as it is, the case stays pending and is counted under
  that ruling), with ruling, why, by and date. The revisions are the receipt's.
The lens sees bare words, two layouts in a random order that differ only in their line ends, and no earlier verdict. Under each layout
stand its lines' words and syllables, counted by readers-bofm's own engine: hand counts made several of the closest calls (CodAM, 2026-12-18).
Frozen and unscored gold chapters are refused: counted, never named.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
import random
import re
import secrets
import shutil
import subprocess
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
DECISIONS = {"restore", "retain", "third-layout", "rule-conflict"}
CAUSES = {"no-ruling": 0, "lens-error": 0, "misapplied": 1, "calibration": 0, "opposed": 2, "against-ruling": 1, "weighed": 0, "unsettled": 0}   # least rulings or canon IDs
HASHED = ("packet.json", "packet.md", "key.json", "history")
COUNTED = ("Under each layout: the words and syllables of its lines, in order, as the engine counts them (\"And it came to pass\" is not counted). "
           "Use these; do not count by hand.")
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
    """A packet made before the counts existed has none, and still renders as it did."""
    md = [HEAD, *([COUNTED] if any("counts" in it for it in items) else []), ""]
    for it in items:
        md += [f"## Item {it['n']}: {it['ref']}", ""]
        for k in ("1", "2"):
            md += [f"Layout {k}:", *("> " + x for x in cut(it["tokens"], it[k])), ""]
            if "counts" in it:
                md[-1:] = ["", "Words/syllables: " + ", ".join(f"{w}/{s}" for w, s in it["counts"][k]), ""]
    return "\n".join(md)


COUNTER = """
import ast, collections, json, re, sys
src, lines = json.load(sys.stdin)
want = {"_syl_fallback", "syllables", "line_syllables", "frame_words", "frame_len"}
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in want
        or isinstance(n, ast.Assign) and any(isinstance(x, ast.Name) and x.id == "_FRAME_LEAD" for x in n.targets)]
assert len(keep) == len(want) + 1, "the engine's counting functions have moved"
ns = {"re": re, "_SYL_CACHE": {}, "W102_MULTI": {}, "W102_FALLBACK": collections.Counter(), "_future_on": lambda: True}
exec(compile(ast.Module(keep, []), "seam_sim.py", "exec"), ns)
count = lambda x: [len(x.split()) - ns["frame_words"](x.split()), ns["line_syllables"](x.split())]
assert [count(x) for x in ("And it came to pass that they called", "wherefore he goeth", "And now they went")] == [[3, 3], [3, 5], [4, 4]], "calibration"
print(json.dumps([count(x) for x in lines]))
"""


def measure(lines: list, rev: str) -> list:
    """[words, syllables] of each line as readers-bofm's engine counts them at this revision: its functions are read, not copied."""
    py = op.BOFM / ".venv/Scripts/python.exe"
    run = subprocess.run([str(py), "-I", "-X", "utf8", "-c", COUNTER], input=json.dumps([op._git(op.BOFM, "show", f"{rev}:5-machinery/scripts/seam_sim.py"), lines]),
                         capture_output=True, text=True, encoding="utf-8")
    if run.returncode:
        raise RuntimeError("the engine's counts: " + run.stderr[-400:])
    return json.loads(run.stdout)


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
        if set(it) - {"counts"} != {"n", "ref", "tokens", "1", "2"} or not live:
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
        elif "counts" in it and not (set(it["counts"]) == {"1", "2"} and all(
                len(it["counts"][x]) == len(it[x]) + 1 and all(len(c) == 2 and all(type(v) is int and v >= 0 for v in c) for c in it["counts"][x]) for x in "12")):
            bad.append(f"{r}: the counts do not fit the lines")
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
    """The hash of each part that must not change. Of history.json, only the passages it was prepared with: the dispositions, and
    passages the gate record gained since ("added"), are written later."""
    h = digest(json.dumps([[x["ref"], x["sec"], x["passage"]] for x in get(d / "history.json") if not x.get("added")], ensure_ascii=False).encode("utf-8"))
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


def prepare(src: list, out: Path, text=edition, propn=names, shut=sealed, record=gates, revs=heads, count=measure, seed=None) -> list:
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
    flat = [(it, k, x) for it in items for k in "12" for x in cut(it["tokens"], it[k])]
    for (it, k, _), c in zip(flat, count([x for *_, x in flat], rev["bofm"]), strict=True):
        it.setdefault("counts", {"1": [], "2": []})[k].append(c)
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


def exists(repo: str, rev: str) -> bool:
    try:
        return op._git(op.REPOS[repo], "cat-file", "-t", rev).strip() == "commit"
    except Exception:
        return False


def verify(d: Path, text=edition, propn=names, shut=sealed, real=exists) -> list:
    """Is this still the packet its receipt names, true to the edition revision the receipt names? A later commit does not spoil it."""
    miss = [f for f in ("packet.json", "packet.md", "key.json", "history.json", "receipt.json") if not (d / f).is_file()]
    if miss:
        return ["missing: " + ", ".join(miss)]
    rc = get(d / "receipt.json")
    if (set(rc) != {"seed", "revisions", "sha256"} or type(rc["seed"]) is not int or set(rc["sha256"]) != set(HASHED) or set(rc["revisions"]) != {"bofm", "hub"}
            or not all(re.fullmatch(r"[0-9a-f]{64}", str(h)) for h in rc["sha256"].values())
            or not all(re.fullmatch(r"[0-9a-f]{40}", str(h)) for h in rc["revisions"].values())):
        return ["receipt.json is not a whole receipt"]
    if not all(real(k, h) for k, h in rc["revisions"].items()):
        return ["receipt.json names a revision that is not in the repo"]
    items, key = get(d / "packet.json"), get(d / "key.json")
    bad = faults(items, key, lambda r: text(rc["revisions"]["bofm"]).get(r, []), propn, shut)
    bad += [f"{f} changed since it was prepared" for f, h in hashes(d).items() if rc["sha256"][f] != h]
    if not bad and (d / "packet.md").read_text(encoding="utf-8") != render(items):
        bad.append("packet.md is not what packet.json renders to")
    return bad


def said(x, n: int = 1) -> bool:
    """A real string with n characters that are not padding. None is not "None" (CodAM, 2026-12-18)."""
    return isinstance(x, str) and len(x.strip()) >= n


def fault_rows(row: dict) -> list:
    return [row, *(row.get("also") or [])] if row["verdict"] == "reject" else []


def verdicts(d: Path) -> tuple:
    """({lens: {n: {layout name: verdict row}}}, what is wrong)."""
    key, out, bad, want = get(d / "key.json"), {}, [], digest((d / "packet.md").read_bytes())
    lines = {str(it["n"]): {x: [op.norm(y) for y in cut(it["tokens"], it[x])] for x in "12"} for it in get(d / "packet.json")}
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
            elif any(r["verdict"] == "clear" and r.get("also") for r in rows.values()):
                bad.append(f"{lens} item {n}: a clear verdict that lists faults")
            elif not all(said(f.get("rule")) and said(f.get("note"), 10) for r in rows.values() for f in fault_rows(r)):
                bad.append(f"{lens} item {n}: a reject without its rule and reason")
            elif not all(said(f.get("line")) and op.norm(f["line"]) in lines[n][x] for x, r in rows.items() for f in fault_rows(r)):
                bad.append(f"{lens} item {n}: a reject that does not name a line of its layout")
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


def counted(d: Path) -> tuple:
    """(the whole tally, what is wrong), worked out from the lens files alone."""
    got, bad = verdicts(d)
    if bad:
        return {}, bad
    key, rows = get(d / "key.json"), []
    cuts = {str(it["n"]): {x: [op.norm(y) for y in cut(it["tokens"], it[x])] for x in "12"} for it in get(d / "packet.json")}
    for n, k in key.items():
        if not k["fault"]:
            at = {"live" if k[x] == k["live"] else "other": x for x in "12"}
            found = [{"side": side, "lens": x, "rule": f["rule"], "line": f["line"], "note": f["note"],
                      "in_both": op.norm(f["line"]) in cuts[n]["2" if at[side] == "1" else "1"]}
                     for side in ("live", "other") for x in LENSES for f in fault_rows(got[x][n][k[at[side]]])]
            rows.append({"n": n, "ref": k["ref"], **{side: [x for x in LENSES if any(f["side"] == side and f["lens"] == x for f in found)] for side in at},
                         "faults": found})
    return {"sha256": sums(d), "rejected_by": rows}, []


def live_faults(t: dict) -> dict:
    """{hash of the whole fault: (its verse's row, the fault)}. Two that read alike are told apart by their order."""
    out, seen = {}, {}
    for r in t["rejected_by"]:
        for f in r["faults"]:
            if f["side"] == "live":
                what = json.dumps([t["sha256"]["packet.md"], r["ref"], f["lens"], f["line"], f["rule"], f["note"]], ensure_ascii=False)
                seen[what] = seen.get(what, 0) + 1
                out[digest(f"{what}{seen[what]}".encode("utf-8"))[:16]] = (r, f)
    return out


def is_date(x) -> bool:
    try:
        return len(x) == 10 and bool(datetime.date.fromisoformat(x))
    except (TypeError, ValueError):
        return False


def labels(i: str, r: dict, f: dict) -> dict:
    return {"fault": i, "ref": r["ref"], "lens": f["lens"], "rule": f["rule"], "line": f["line"]}


def tally(d: Path) -> tuple:
    """(rows per verse, what is wrong). Writes tally.json, and a decisions.json shell if there is none."""
    t, bad = counted(d)
    if bad:
        return [], bad
    need, p = live_faults(t), d / "decisions.json"
    had = get(p) if p.exists() else []
    twice = [x["ref"] for x in had if x.get("fault") in need and sum(y.get("fault") == x["fault"] for y in had) > 1]
    if twice:   # two answers to one fault are a disagreement for a person to settle: nothing is written
        return [], [f"{ref}: decisions.json answers one fault more than once" for ref in dict.fromkeys(twice)]
    put(d / "tally.json", t)
    kept = {x["fault"]: x for x in had if x.get("fault") in need}
    gone = [x for x in had if x.get("fault") not in need and said(x.get("disposition"))]
    if gone:   # answers to a fault that has changed: kept, never counted
        q = d / "decisions-old.json"
        put(q, (get(q) if q.exists() else []) + gone)
    put(p, [kept.get(i) or {**labels(i, *x), "cause": "", "disposition": "", "ruling": "", "why": "", "by": "", "date": ""} for i, x in need.items()])
    return t["rejected_by"], []


def undecided(d: Path, t: dict) -> list:
    """Faults in a live layout with no whole decision, and decisions the lenses' own verdicts do not allow."""
    if not (d / "decisions.json").is_file():
        return ["no decisions.json: run tally first"]
    rows, bad = get(d / "decisions.json"), []
    need = live_faults(t)
    have = [x.get("fault") for x in rows]
    if len(set(have)) != len(have) or set(have) != set(need):
        bad.append(f"decisions.json: {len(set(need) - set(have))} faults without a row, {len(set(have) - set(need))} rows for no fault, {len(have) - len(set(have))} twice")
    for x, i in ((x, x["fault"]) for x in rows if x.get("fault") in need):
        ids = set(re.findall(r"(?<![\w-])(?:[wam]\d+[a-z]?|FW-[A-Z0-9]+(?:-[A-Z0-9]+)*)(?![\w-])", x["ruling"] if isinstance(x.get("ruling"), str) else ""))
        if any(x.get(k) != v for k, v in labels(i, *need[i]).items()):
            bad.append(f"{need[i][0]['ref']}: a decision labeled for another fault")
        elif (x.get("disposition") not in DECISIONS or x.get("cause") not in CAUSES or not said(x.get("why"), 10) or not said(x.get("by")) or not is_date(x.get("date"))):
            bad.append(f"{x['ref']} ({x['lens']}): no whole decision")
        elif len(ids) < CAUSES[x["cause"]]:
            bad.append(f"{x['ref']}: cause {x['cause']} needs {CAUSES[x['cause']]} ruling IDs")
        elif x["disposition"] == "restore" and need[i][0]["other"]:
            bad.append(f"{x['ref']}: goes back to lines a lens rejects")
        elif x["disposition"] == "rule-conflict" and not ids:
            bad.append(f"{x['ref']}: a rule conflict that names no ruling")
    for ref in dict.fromkeys(x["ref"] for x in rows):
        kinds = {x["disposition"] for x in rows if x["ref"] == ref}
        if "restore" in kinds and len(kinds) > 1:
            bad.append(f"{ref}: goes back whole, or not at all")
    return bad


def unsettled(d: Path, record=gates) -> list:
    """Earlier passages with no disposition, or that the file lost, and faults with no decision. Asked only when the verdicts are in, so
    no reader is anchored. The tally is worked out again: a file can say anything (CodAM emptied a rejection, 2026-12-18)."""
    t, bad = counted(d)
    if bad:
        return bad
    if not (d / "tally.json").is_file() or get(d / "tally.json") != t:
        return ["tally.json is not what these verdicts give: run tally first"]
    hist, rec = get(d / "history.json"), record()
    left, late = [(h["ref"], h["sec"], h["passage"]) for h in hist], []
    for it in get(d / "packet.json"):
        for sec, q in gh.mentions(rec, it["ref"]):
            if (it["ref"], sec, q) in left:
                left.remove((it["ref"], sec, q))
            elif gh.NEG.search(q):
                late.append({"ref": it["ref"], "sec": sec, "passage": q, "disposition": "", "why": "", "added": True})
    if late:   # the gate record grew after the packet was made: give each new passage a row to settle
        put(d / "history.json", hist + late)
    bad = [f"{ref} sec. {sec}: history.json has a passage the gate record does not" for ref, sec, _ in left]
    bad += [f"{h['ref']} sec. {h['sec']}: a passage newer than the packet, now in history.json" for h in late]
    bad += [f"{h['ref']} sec. {h['sec']}: no disposition" for h in hist if h["disposition"] not in DISPOSITIONS or not said(h["why"], 10)]
    return bad + undecided(d, t)


def moved(d: Path, text=edition, revs=heads) -> list:
    """Verses whose live lines are no longer the ones that were judged."""
    key, now = get(d / "key.json"), text(revs()["bofm"])
    return [it["ref"] for it in get(d / "packet.json") for k in [key[str(it["n"])]]
            if not same(cut(it["tokens"], it["1" if k["1"] == k["live"] else "2"]), now.get(it["ref"], []))]


def unread(d: Path) -> bool:
    """A packet no lens has answered: both shells are there and empty, and nothing was ever tallied. Anything less is not "unread"."""
    shells = [d / f"lens-{x}.json" for x in LENSES]
    return all(p.is_file() and get(p).get("verdicts") == {} for p in shells) and not (d / "tally.json").exists()


def outgoing(folder: Path, sent: dict, text=edition, propn=names, shut=sealed, real=exists, revs=heads) -> list:
    """What is wrong with lines about to go to the builder, judged against every packet under the folder that names their verses.
    A packet speaks only if it passes verify and its tally is the one its lens files give (CodAM, 2026-12-18): a changed packet, a missing
    lens file or a verdict changed since the tally stops the list. Nothing can be passed over, because an exclusion can hide a verdict:
    a folder in an older form stops the list until it is completed or kept elsewhere."""
    if not sent:
        return ["the list names no verse"]
    live, cleared, hit, bad = text(revs()["bofm"]), {}, {}, []
    for d in sorted({x.parent for f in ("packet.json", "receipt.json", "lens-*.json") for x in folder.rglob(f)}):   # found by any of its files
        name, items = d.relative_to(folder).as_posix(), get(d / "packet.json") if (d / "packet.json").is_file() else []
        refs = {it.get("ref") for it in items} & set(sent)
        if not refs and not verify(d, text, propn, shut, real):   # a packet that fails verify may have lost the verse's name
            continue
        wrong = verify(d, text, propn, shut, real)
        if not wrong and unread(d):
            print(f"no lens has read it yet, {len(refs)} of these verses: {name}")
            continue
        whole, why = ({}, wrong) if wrong else counted(d)
        if not why and (not (d / "tally.json").is_file() or get(d / "tally.json") != whole):
            why = ["tally.json is missing or is not what the lens files give: run tally and read what changed"]
        if why:
            bad.append(f"{name}: not sound evidence ({why[0]})")
            continue
        got, key = verdicts(d)[0], get(d / "key.json")
        for it in (x for x in items if x["ref"] in refs):
            k = key[str(it["n"])]
            for x in "12":
                rows = {lens: got[lens][str(it["n"])][k[x]] for lens in LENSES}
                if not k["fault"].get(k[x]) and all(v["verdict"] == "clear" for v in rows.values()):
                    cleared.setdefault(it["ref"], []).append(cut(it["tokens"], it[x]))
                for lens, v in rows.items():
                    for f in fault_rows(v):
                        hit.setdefault((it["ref"], tuple(op.norm(f["line"]))), []).append(f"{name} {lens} {f['rule']}")
    for ref, v in sent.items():
        lines, over = v["lines"], {tuple(op.norm(k)): w for k, w in (v.get("over") or {}).items()}
        if shut(ref):
            bad.append("a frozen or unscored verse is in the list")
            continue
        if words(lines) != words(live.get(ref, [])):
            bad.append(f"{ref}: not the words that are live")
        if not any(same(lines, c) for c in cleared.get(ref, [])):
            bad.append(f"{ref}: no packet shows both lenses clearing these lines")
        bad += [f"{ref}: a reader rejected the line \"{x}\" ({hit[ref, tuple(op.norm(x))][0]})" for x in lines
                if (ref, tuple(op.norm(x))) in hit and not said(over.get(tuple(op.norm(x))), 10)]
    return bad


def calibrate() -> None:
    """Invented text only. CodAM's cases of 2026-12-18 are the must-finds."""
    pn, A, B = {"Lord", "Nephi"}, "a" * 40, "b" * 40
    assert cut(stream(["And it came to pass, that Nephi said:", "Behold, O Lord, I go; Father's-house."], pn), [8]) == [
        "And it came to pass that Nephi said", "behold O Lord I go father's-house"], "strip"
    old, new = ["And Nephi said,", "Behold, I go"], ["and nephi said: Behold", "I go."]
    texts = {A: {"alma 1:1": old, "alma 1:2": old}, B: {"alma 1:1": new, "alma 1:2": old}}
    kw = {"text": lambda rev: texts[rev], "propn": lambda r: pn, "shut": lambda r: r == "ether 1:1", "real": lambda k, h: h in (A, B)}
    src = [{"ref": "alma 1:1", "layouts": {"now": old, "new": new}, "live": "now", "fault": {"new": "over-merge"}}]
    rec = "## 7. X\n- Alma 1:1 rejected.\n- Alma 1:1 is on hold too.\n"
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "p"
        go = lambda s=src, o=d, seed=1: prepare(s, o, record=lambda: rec, revs=lambda: {"bofm": A, "hub": B}, count=lambda ls, _: [[len(x.split()), 9] for x in ls], seed=seed, **{k: v for k, v in kw.items() if k != "real"})
        assert go() == [] and verify(d, **kw) == [], f"must-not: a good packet, got {go()} {verify(d, **kw)}"
        md = (d / "packet.md").read_text(encoding="utf-8")
        assert not re.search(r"hold too|reject|\bnow\b|\bnew\b|live", md), "must-not: the lens sees a verdict or which layout is live"
        assert sorted(re.findall(r"(?m)^> .*", md)) == ["> And Nephi said", "> And Nephi said behold", "> I go", "> behold I go"], "the layouts differ only in line ends"
        assert sorted(re.findall(r"Words/syllables: (.*)", md)) == ["3/9, 3/9", "4/9, 2/9"] and render([{k: v for k, v in x.items() if k != "counts"} for x in get(d / "packet.json")]).count("syllables") == 0, "counts"
        for why, name, a, b in (("no layouts", "packet.json", '"1": [', '"x": ['), ("other words", "packet.json", '"said"', '"spake"'), ("a mark", "packet.json", '"behold"', '"behold,"'),
                                ("a mark in the text only", "packet.md", "> I go", "> I go."), ("a line without its '>'", "packet.md", "> I go", "I go"),
                                ("a count short", "packet.json", '"counts"', '"count"'), ("a count changed in the text only", "packet.md", "Words/syllables: ", "Words/syllables: 1"), ("the names swapped", "key.json", '"live": "now"', '"live": "new"'), ("an empty receipt", "receipt.json", None, '{"sha256": {}}'),
                                ("a revision no repo has", "receipt.json", B, "0" * 40), ("a receipt one hash short", "receipt.json", '"history":', '"histories":'), ("an old passage reworded", "history.json", "on hold", "released")):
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
        it0 = get(d / "packet.json")[0]
        for c in ({"1": [[1, 2]], "2": it0["counts"]["2"]}, {"1": it0["counts"]["1"]}, {"1": [[1, "2"]] * 2, "2": it0["counts"]["2"]}):
            assert faults([{**it0, "counts": c}], get(d / "key.json"), lambda r: old, lambda r: pn, lambda r: False), "must-find: counts that do not fit the lines"
        # verdicts
        key, sha = get(d / "key.json")["1"], digest((d / "packet.md").read_bytes())
        why = {"rule": "R", "note": "a long enough reason", "line": "and nephi said behold"}
        row = {"ref": "alma 1:1", **{x: {"verdict": "reject", **why} if key[x] == "new" else {"verdict": "clear"} for x in "12"}}
        at = next(x for x in "12" if key[x] == "new")
        clear = {"ref": "alma 1:1", "1": {"verdict": "clear"}, "2": {"verdict": "clear"}}
        om = lambda v, h=sha: put(d / "lens-overmerge.json", {"packet_sha256": h, "lens": "overmerge", "verdicts": v})
        assert verdicts(d)[1] and unsettled(d, lambda: rec), "must-find: empty shells"
        put(d / "lens-atomicity.json", {"packet_sha256": sha, "lens": "atomicity", "verdicts": {"1": clear}})
        for why_, v, h in (("a missed planted fault", {"1": clear}, sha), ("no verdict on a layout", {"1": {"ref": "alma 1:1", "1": row["1"]}}, sha), ("an item not in the packet", {"1": row, "2": row}, sha),
                           ("a verdict on another packet", {"1": row}, "0" * 64), ("a reject with no reason", {"1": {**row, **{x: {"verdict": "reject"} for x in "12"}}}, sha),
                           *((w, {"1": {**row, at: {**row[at], **ch}}}, sha) for w, ch in (("a null rule", {"rule": None}), ("a blank note", {"note": " " * 10}), ("a line of neither layout", {"line": "and I go"}),
                                                                                         ("a second fault with no reason", {"also": [{"rule": "R", "line": "I go", "note": ""}]}),
                                                                                         ("a clear that lists a fault", {"verdict": "clear", "also": [why]})))):
            om(v, h)
            assert tally(d)[1] and not (d / "tally.json").exists(), f"must-find: {why_}"
        om({"1": row})
        assert tally(d) == ([], []) and len(unsettled(d, lambda: rec)) == 2, f"two passages in one section, both open: {unsettled(d, lambda: rec)}"
        assert go() and go(seed=2), "must refuse to prepare beside earlier verdicts"
        h = [{**x, "disposition": "other-layout", "why": "it judged another cut"} for x in get(d / "history.json")]
        put(d / "history.json", h)
        assert unsettled(d, lambda: rec) == [] and verify(d, **kw) == [], "must-not: settled history spoils the packet"
        put(d / "history.json", [{**x, "why": " " * 12} for x in h])
        assert unsettled(d, lambda: rec), "must-find: a disposition whose reason is blank"
        put(d / "history.json", h)
        more = lambda: rec + "- Alma 1:1 is held.\n"
        assert unsettled(d, more) and unsettled(d, more) and len(get(d / "history.json")) == 3, "must-find: a later passage, given one row"
        put(d / "history.json", [{**x, "disposition": "overtaken", "why": "a long enough reason"} for x in get(d / "history.json")])
        assert unsettled(d, more) == [] and verify(d, **kw) == [], "must-not: a settled later passage spoils the packet"
        put(d / "history.json", [{**x, "sec": "999"} if x.get("added") else x for x in get(d / "history.json")])
        assert unsettled(d, more), "must-find: a later passage moved to another section"
        put(d / "history.json", [{**x, "added": True} for x in get(d / "history.json")])
        assert verify(d, **kw), "must-find: an original passage passed off as a later one"
        put(d / "history.json", h)
        om({"1": {**row, "x": 1}})
        assert unsettled(d, lambda: rec), "must-find: a lens file changed after the tally"
        # the tally and the decisions, on a packet with no planted fault: the live layout has one fault, the other has none
        q = Path(t) / "q"
        assert go([{**src[0], "fault": {}}], q) == []
        k1, h1 = get(q / "key.json")["1"], digest((q / "packet.md").read_bytes())
        L1 = next(x for x in "12" if k1[x] == "now")
        fill = lambda lens, v: put(q / f"lens-{lens}.json", {"packet_sha256": h1, "lens": lens, "verdicts": {"1": v}})
        fill("atomicity", clear)
        fill("overmerge", {**clear, L1: {"verdict": "reject", **why, "line": "And Nephi said"}})
        assert tally(q)[0][0]["faults"] == [{"side": "live", "lens": "overmerge", "rule": "R", "line": "And Nephi said", "note": why["note"], "in_both": False}], "the live fault"
        put(q / "history.json", [{**x, "disposition": "other-layout", "why": "it judged another cut"} for x in get(q / "history.json")])
        good, whole = get(q / "tally.json"), {"cause": "misapplied", "ruling": "w1", "why": "a long enough reason", "by": "X", "date": "2026-12-18"}
        shell = get(q / "decisions.json")[0]
        out = lambda ls, ref="alma 1:1", **x: outgoing(Path(t) / "q", {ref: {"lines": ls, **x}}, revs=lambda: {"bofm": A}, **kw)
        assert out(new) == [] and out(old), "outgoing: the cleared layout goes, the rejected one does not"
        assert out(old, over={"And Nephi said": "a long enough reason"}) == ["alma 1:1: no packet shows both lenses clearing these lines"], "must-find: an answered line still needs a clear"
        assert out(["And Nephi said, Behold, I go"]), "must-find: lines no lens has judged"
        assert out(new[:1]) and out(new, "ether 1:1"), "must-find: words dropped, a sealed verse"
        assert outgoing(q, {}, revs=lambda: {"bofm": A}, **kw), "must-find: an empty list"
        fill("atomicity", {**clear, "12".replace(L1, ""): {"verdict": "reject", **why, "line": "I go"}})
        assert any("tally" in x for x in out(new)), "must-find: a verdict changed since the tally"
        tally(q)
        assert out(new) and not any("tally" in x for x in out(new)), "must-find: a line the other lens rejects"
        for f, keep in (("lens-atomicity.json", None), ("packet.json", None), ("packet.json", (q / "packet.json").read_bytes().replace(b"behold", b"beholds")), ("tally.json", None)):   # CodAM's cases
            was = (q / f).read_bytes()
            (q / f).unlink() if keep is None else (q / f).write_bytes(keep)
            assert any("not sound evidence" in x for x in out(new)), f"must-find: {f} gone or changed"
            (q / f).write_bytes(was)
        was = [(q / f"lens-{x}.json").read_bytes() for x in LENSES]
        for x in LENSES:
            fill(x, {})
            put(q / f"lens-{x}.json", {**get(q / f"lens-{x}.json"), "verdicts": {}})
        assert any("not sound evidence" in x for x in out(new)), "must-find: answers wiped after a tally pass for an unread packet"
        for x, w in zip(LENSES, was):
            (q / f"lens-{x}.json").write_bytes(w)
        fill("atomicity", clear)
        tally(q)
        assert out(new) == [], "must-not: the packet put right"
        (q / "older").mkdir()
        put(q / "older" / "lens-overmerge.json", {"1": {"verdict": "reject"}})
        assert any("not sound evidence" in x for x in out(new)), "must-find: a folder in an older form"
        shutil.rmtree(q / "older")
        dec = lambda **x: put(q / "decisions.json", [{**shell, **whole, **x}])
        assert unsettled(q, lambda: rec), "must-find: a live fault with no decision"
        dec(disposition="restore")
        assert unsettled(q, lambda: rec) == [], f"must-not: {unsettled(q, lambda: rec)}"
        for why_, b in (("an erased rejection", {**good["rejected_by"][0], "live": []}), ("an invented rejection", {**good["rejected_by"][0], "other": ["atomicity"]}), ("a dropped row", None)):
            put(q / "tally.json", {**good, "rejected_by": [b] if b else []})
            assert unsettled(q, lambda: rec), f"must-find: {why_}"
        put(q / "tally.json", good)
        for why_, x in (("no such disposition", {"disposition": "maybe"}), ("a conflict with no ruling", {"disposition": "rule-conflict", "ruling": "the canon"}), ("a blank reason", {"disposition": "retain", "why": " " * 12}),
                        ("a decision on another line", {"disposition": "retain", "line": "behold I go"}), ("a day that is not in the calendar", {"disposition": "retain", "date": "2026-02-31"}),
                        ("no cause", {"disposition": "retain", "cause": ""}), ("two rulings opposed, one named", {"disposition": "retain", "cause": "opposed"}),
                        ("rulings that are no rulings", {"disposition": "retain", "cause": "opposed", "ruling": "w12oops w13oops"})):
            dec(**x)
            assert unsettled(q, lambda: rec), f"must-find: {why_}"
        om1 = {"verdict": "reject", **why, "line": "And Nephi said"}
        for why_, v, old in (("a second fault on the same line answered by one decision", {**om1, "also": [{"rule": "S", "line": "And Nephi said", "note": "another long reason"}]}, False),
                             ("an old decision on a new reason", {**om1, "note": "a different reason altogether"}, True), ("an old decision on a new rule", {**om1, "rule": "S"}, True)):
            fill("overmerge", {**clear, L1: om1})
            tally(q), dec(disposition="restore")
            assert unsettled(q, lambda: rec) == [], f"must-not: before {why_}"
            fill("overmerge", {**clear, L1: v})
            tally(q)
            assert unsettled(q, lambda: rec) and (q / "decisions-old.json").exists() == old, f"must-find: {why_}"
            assert old or any(x["disposition"] == "restore" for x in get(q / "decisions.json")), "must-not: lose the decision whose fault stands"
        fill("overmerge", {**clear, L1: om1})
        tally(q)
        one = get(q / "decisions.json")[0]
        for a, b in (("retain", "restore"), ("restore", "retain")):
            both = [{**one, **whole, "disposition": a}, {**one, **whole, "disposition": b}]
            put(q / "decisions.json", both)
            assert tally(q)[1] and get(q / "decisions.json") == both, "must-find: two answers to one fault, and both kept"
        put(q / "decisions.json", [one])
        fill("atomicity", {**clear, "12".replace(L1, ""): {"verdict": "reject", **why}})
        tally(q), dec(disposition="restore")
        assert unsettled(q, lambda: rec), "must-find: going back to lines a lens rejects"
        assert moved(d, kw["text"], lambda: {"bofm": A}) == [] and moved(d, kw["text"], lambda: {"bofm": B}) == ["alma 1:1"], "still live"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=("prepare", "verify", "tally", "reconcile", "outgoing", "applies"))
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
        if a.do == "outgoing":
            if not a.items:
                sys.exit("outgoing needs --items")
            f = get(Path(a.items))
            sent = f["verses"]
            bad = ["\"skip\" is no longer honored: take it out"] if "skip" in f else outgoing(d, sent)
            print(f"lens_packet outgoing: {len(sent)} verses, " + (f"REFUSED, {len(bad)} faults" + "".join("\n  " + b for b in bad[:40]) if bad else "each cleared by both lenses, no rejected line left unanswered"))
            return bool(bad)
        bad = verify(d)
        if not bad and a.do == "tally":
            rows, bad = tally(d)
            if rows:
                for x, name in (("live", "the live layout"), ("other", "the other layout")):
                    print(f"{name}: {sum(bool(r[x]) for r in rows)} of {len(rows)} rejected (" + ", ".join(f"{sum(y in r[x] for r in rows)} by {y}" for y in LENSES) + ")")
                live = [f for r in rows for f in r["faults"] if f["side"] == "live"]
                print(f"faults in live layouts: {len(live)}, {sum(f['in_both'] for f in live)} on a line the other layout has too")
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
