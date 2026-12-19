"""The owed register: one list of owed work, each row with an owner, an age and, where one exists, an artifact probe.

atu-nlp-wiki's dropped-work audit (2026-12-18, fix 2): owed work dropped out because status lived on about
12 surfaces, typed or regex-inferred, never computed from artifacts; and nothing printed the oldest items.
This reads the BoFM ledger's owed classes (2-evidence/bofm-cleared-switches.json), gives each row:
  - filed: the first date in its 'found' text (else the first date anywhere in it);
  - moved: the latest date anywhere in the entry (status, notes) - a proxy for its last movement;
  - owner: readers-bofm / atu-method / atu-nlp-wiki / Stan if the entry names one as owing, else 'unassigned';
  - parked: a dated park reason if the entry says PARKED;
  - probe: for rows with a registered artifact probe, whether the artifact shows the work done.
It writes 2-evidence/owed-register.md (for people) and owed-register.json (for the wiki's watch), and prints
the 10 rows idle longest. loop_health shows those at every session start; the compaction-resume skill reads them.

Calibrated in-script: the date parser on known strings; each probe's counter on synthetic input.
Usage: py -3 -I 5-machinery/scripts/owed_register.py
"""
import ast
import datetime as dt
import json
import re
import subprocess
import tempfile
from pathlib import Path
import os

# Git exports GIT_INDEX_FILE, GIT_DIR and the like to a hook's children, and they outrank "git -C": a calibration repo would then
# write into the commit being made (CodAM, 2026-12-18). Every repo here is named explicitly, so drop them.
for _k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
    os.environ.pop(_k, None)

HUB = Path(__file__).resolve().parents[2]
BOFM = HUB.parent / "readers-bofm"
LEDGER = HUB / "2-evidence" / "bofm-cleared-switches.json"
OUT_MD = HUB / "2-evidence" / "owed-register.md"
OUT_JSON = HUB / "2-evidence" / "owed-register.json"
DATE = re.compile(r"20\d\d-\d\d-\d\d")
OWNER_GRACE_UNTIL = "2026-12-21"   # after this, an owed row with no owner or dated park reason FAILs (wiki, 2026-12-18)


def dates(text: str) -> list:
    return sorted(DATE.findall(text or ""))


def owner_of(text: str) -> str:
    t = text.lower()
    for who, pats in (("readers-bofm", (r"owed \(readers-bofm", r"readers-bofm (builds|applies|to |wires|generates)", r"owed: readers-bofm")),
                      ("atu-method", (r"owed \(atu-method", r"atu-method (owes|to |builds)", r"owner: atu-method")),
                      ("atu-nlp-wiki", (r"owed \(atu-nlp-wiki", r"to the wiki", r"the wiki's to")),
                      ("Stan", (r"stan's call", r"waits on stan", r"for stan to rule"))):
        if any(re.search(p, t) for p in pats):
            return who
    return "unassigned"


# ---- artifact probes: id -> function returning (done: bool, evidence: str) ----

def _relative_that_obl(conllu_dir: Path) -> int:
    nouns = {"day", "days", "year", "years", "time", "times", "place", "places", "cause", "reason", "hour",
             "moment", "season", "manner", "way", "month", "night", "morning", "land"}
    n = 0
    for f in sorted(conllu_dir.glob("*.conllu")):
        sent = []
        for line in list(f.open(encoding="utf-8")) + [""]:
            line = line.rstrip("\n")
            if line and not line.startswith("#"):
                c = line.split("\t")
                if c[0].isdigit():
                    sent.append(c)
                continue
            if not line and sent:
                rows = {int(c[0]): c for c in sent}
                for i, c in rows.items():
                    if c[2].lower() == "that" and c[3] == "PRON" and c[7] == "obl":
                        h = rows.get(int(c[6]))
                        if h and h[7] == "acl:relcl":
                            noun = rows.get(int(h[6]))
                            if noun and noun[2].lower() in nouns:
                                n += 1
                sent = []
    return n


BUILD_FILE = "5-machinery/scripts/publish_edition.py"


BOOK_KEYS = {"1nephi", "2nephi", "jacob", "enos", "jarom", "omni", "words-of-mormon", "mosiah", "alma", "helaman", "3nephi", "4nephi",
             "mormon", "ether", "moroni"}


def _missing_books(folder: Path, pattern: str) -> str:
    """'' when the folder holds the fifteen books by name, each with at least one parsed token row; else what is missing.
    A probe never reads an absent, partial or comment-only corpus as "nothing left to do" (CodAM, 2026-12-18)."""
    def tokens(f):
        with f.open(encoding="utf-8") as h:
            return any(len(c := line.rstrip("\n").split("\t")) == 10 and c[0].isdigit() for line in h)
    have = {f.stem for f in folder.glob(pattern) if tokens(f)} if folder.exists() else set()
    gone = sorted(BOOK_KEYS - have)
    return f"INPUT INCOMPLETE: no parsed {pattern} for {', '.join(gone)}" if gone else ""


def _w300_done(folder: Path):
    gap = _missing_books(folder, "*.conllu")
    if gap:
        return False, gap
    n = _relative_that_obl(folder)
    return n == 0, f"relative 'that' as PRON obl on time/place/reason/manner nouns in v0-cache-conllu: {n}"


def probe_w300():
    return _w300_done(BOFM / "data" / "parses" / "v0-cache-conllu")


def _runs_check(source: str, script: str) -> bool:
    """Static evidence that the publisher runs `script` and stops on its failure. In ONE statement list: `r = <x>.run(...script...)`,
    then, before r is assigned again, `if r.returncode != 0:` (or `if r.returncode:`, alone or in an `or`) whose body ends in an
    exit or a raise. The wrong polarity, an overwritten result, a check in another function, dead code, a comment or a string is
    not a check (CodAM's counterexamples, 2026-12-18)."""
    def assigns(st, name):
        return any(isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store) and x.id == name for x in ast.walk(st))

    def failed(test, name):
        if isinstance(test, ast.BoolOp) and isinstance(test.op, ast.Or):
            return any(failed(v, name) for v in test.values)
        if isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.NotEq):
            c = test.comparators[0]
            return isinstance(c, ast.Constant) and c.value == 0 and failed(test.left, name)
        return isinstance(test, ast.Attribute) and test.attr == "returncode" and isinstance(test.value, ast.Name) and test.value.id == name

    def stops(body):
        x = body[-1]
        c = x.value if isinstance(x, ast.Expr) else None
        return isinstance(x, ast.Raise) or (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "exit"
                                            and isinstance(c.func.value, ast.Name) and c.func.value.id == "sys"
                                            and bool(c.args) and not (isinstance(c.args[0], ast.Constant) and c.args[0].value in (0, None)))

    def final(node):
        """The last path component of a script argument: "a/b.py", R / "a" / "b.py", str(...), os.path.join(...). Else None."""
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return re.split(r"[/\\]", node.value)[-1]
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            return final(node.right)
        if isinstance(node, ast.Call) and node.args and ((isinstance(node.func, ast.Name) and node.func.id in ("str", "Path") and len(node.args) == 1)
                                                         or (isinstance(node.func, ast.Attribute) and node.func.attr == "join")):
            return final(node.args[-1])
        return None

    def launches(call):
        """The command is a list whose program is Python and whose script is this one: `echo guard.py`, `python -c guard.py` and
        `python guard.py/other.py` run something else (CodAM). An option not listed here is not understood, so the row stays owed."""
        argv = call.args[0].elts if call.args and isinstance(call.args[0], ast.List) else []
        prog = argv[0] if argv else None
        python = (isinstance(prog, ast.Attribute) and prog.attr == "executable") or (
            isinstance(prog, ast.Constant) and re.fullmatch(r"py|python3?", str(prog.value))) or (isinstance(prog, ast.Name) and prog.id.lower().startswith("py"))
        rest = argv[1:]
        while rest and isinstance(rest[0], ast.Constant) and str(rest[0].value).startswith("-"):
            o = rest[0].value
            if not (o in ("-X", "-W") or re.fullmatch(r"-(3(\.\d+)?|[IBEsSPu]|OO?)", str(o))):
                return False
            rest = rest[2 if o in ("-X", "-W") else 1:]
        return bool(python and rest) and final(rest[0]) == script

    def block(body):
        for i, st in enumerate(body):
            if isinstance(st, ast.Assign) and isinstance(st.value, ast.Call) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
                f, name = st.value.func, st.targets[0].id
                if isinstance(f, ast.Attribute) and f.attr == "run" and isinstance(f.value, ast.Name) and f.value.id == "subprocess" and launches(st.value):
                    for nx in body[i + 1:]:
                        if isinstance(nx, ast.If) and failed(nx.test, name) and stops(nx.body):
                            return True
                        if assigns(nx, name) or isinstance(nx, (ast.Return, ast.Raise)):
                            break
            dead = isinstance(st, ast.If) and isinstance(st.test, ast.Constant) and not st.test.value
            for field in ("body", "orelse", "finalbody"):
                if not (dead and field == "body") and block(getattr(st, field, []) or []):
                    return True
            if isinstance(st, (ast.Return, ast.Raise)):
                break
        return False
    return block(ast.parse(source).body)


def _committed(rel: str) -> str:
    """The file at readers-bofm HEAD ('' if absent): an uncommitted edit is not wired."""
    r = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{rel}"], capture_output=True, text=True, encoding="utf-8",
                       stdin=subprocess.DEVNULL)
    return r.stdout if r.returncode == 0 else ""


def _probe_wired(script: str):
    src = _committed(BUILD_FILE)
    if not src:
        return False, f"INPUT INCOMPLETE: {BUILD_FILE} not readable at readers-bofm HEAD"
    if not _committed("5-machinery/scripts/" + script):
        return False, f"{script} is not committed in readers-bofm"
    ok = _runs_check(src, script)
    return ok, f"{script} {'is wired into the publisher (static reading; closing the row also needs its planted-failure run)' if ok else 'is not run by the publisher with its failure stopping the build'}"


def probe_audit_guard():
    return _probe_wired("audit_guard_check.py")


def probe_words_behind():
    return _probe_wired("parse_words_check.py")


COLS = {"HEAD": 1, "DEPREL": 2, "UPOS": 3, "LEMMA": 4, "FORM": 5}   # v0-cache token rows
WAVE3_VERSES = 24


def _wave3_present(survivors: list, cache: dict) -> set:
    """Distinct verses whose every lda-wave3 correction reads its corrected value in the parse."""
    ok, bad = set(), set()
    for sv in survivors:
        for g in sv["edit_groups"]:
            for e in g["edits"]:
                head, si = e["sent_id"].rsplit("_s", 1)
                b, c, v = head.rsplit("_", 2)
                s = cache.get(b, {}).get(f"{c}:{v}", [])
                row = next((t for t in s[int(si)] if t[0] == e["token"]), None) if int(si) < len(s) else None
                hit = row is not None and str(row[COLS[e["column"].upper()]]) == str(e["new"])
                (ok if hit else bad).add(sv["ref"])
    return ok - bad


def probe_lda_wave3():
    """Reads the corrected values themselves, not ledger records: 21 duplicate records of one verse once passed."""
    f = BOFM / "data" / "parses" / "audit" / "lda-wave3-survivors.json"
    folder = BOFM / "data" / "parses" / "v0-cache"
    if not f.exists():
        return False, f"INPUT INCOMPLETE: {f.name} not found"
    sv = json.loads(f.read_text(encoding="utf-8"))["survivors"]
    refs = {s["ref"] for s in sv}
    if len(refs) != WAVE3_VERSES:
        return False, f"INPUT INCOMPLETE: {len(refs)} distinct verses in {f.name}, {WAVE3_VERSES} expected"
    books = {r.rsplit(" ", 1)[0] for r in refs}
    gone = sorted(b for b in books if not (folder / f"{b}.json").exists())
    if gone:
        return False, f"INPUT INCOMPLETE: no v0-cache file for {', '.join(gone)}"
    cache = {b: json.loads((folder / f"{b}.json").read_text(encoding="utf-8")) for b in books}
    n = len(_wave3_present(sv, cache))
    return n == WAVE3_VERSES, f"lda-wave3 verses whose corrections are in today's parse: {n} of {WAVE3_VERSES}"


LEST_VERSES = [("1_nephi", "18:10"), ("1_nephi", "20:5"), ("alma", "36:11"), ("alma", "50:28"), ("mosiah", "9:11"), ("3_nephi", "1:7")]   # Hel 4:20 keeps its break (past the bound): wiki, 2026-12-18; 3 Ne 1:7 reached: wiki f8f5603


def _verse_lines(book_key: str, ref: str) -> list:
    d = BOFM / "data" / "text-files" / "v5-published"
    f = next((x for x in d.glob("*.txt") if book_key in x.name.lower()), None)
    if not f:
        return []
    out, on = [], False
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip() == ref:
            on = True
            continue
        if on and re.fullmatch(r"\d+:\d+", line.strip()):
            break
        if on and line.strip():
            out.append(line.strip())
    return out


def _lest_done(verses: dict):
    lost = [r for r, ls in verses.items() if not any(re.search(r"\blest\b", l, re.I) for l in ls)]
    if lost:
        return False, f"INPUT INCOMPLETE: no 'lest' found in {', '.join(lost)}"
    broken = [r for r, ls in verses.items() if any(re.sub(r"^[^a-z]+", "", l.lower()).startswith("lest") for l in ls)]
    return not broken, f"verses still breaking before 'lest' in v5-published: {', '.join(broken) or 'none'}"


def probe_lest():
    return _lest_done({f"{b} {r}": _verse_lines(b, r) for b, r in LEST_VERSES})


W361_VERSES = {("alma", "2:16"): "alma", ("alma", "5:3"): "alma", ("alma", "12:1"): "alma", ("alma", "18:16"): "ammon", ("alma", "47:36"): "dissenters",
               ("alma", "52:21"): "moroni", ("alma", "56:29"): "lamanites", ("alma", "62:19"): "lamanites", ("13-mormon", "1:5"): "mormon",
               ("ether", "13:16"): "coriantumr", ("moroni", "7:22"): "god"}   # w361 (b): the name stays with its -ing clause


def _w361_done(verses: dict):
    """{ref: (name, lines)}: no line before the participle clause may end at the name."""
    bare = lambda l: re.findall(r"[a-z]+", l.lower())
    lost = [r for r, (n, ls) in verses.items() if not any(n in bare(l) for l in ls)]
    if lost:
        return False, f"INPUT INCOMPLETE: name not found in {', '.join(lost)}"
    cut = [r for r, (n, ls) in verses.items() if any(bare(l)[-1:] == [n] for l in [x for x in ls if n in bare(x)][:2])]
    return not cut, f"verses still breaking between the name and its -ing clause in v5-published: {', '.join(cut) or 'none'}"


def probe_w361():
    return _w361_done({f"{b} {r}": (n, _verse_lines(b, r)) for (b, r), n in W361_VERSES.items()})


PROBES = {
    "W361_NAME_KEEPS_PARTICIPLE_LINE": probe_w361,
    "W300_RELATIVE_THAT_NOT_APPLIED": probe_w300,
    "PARSE_REPAIRS_OVERWRITE_AUDIT": probe_audit_guard,
    "PARSE_WORDS_BEHIND_TEXT": probe_words_behind,
    "PARSE_CACHE_PROVENANCE": probe_lda_wave3,
    "SEAM_LEST_FEAR_LIST_MISSES": probe_lest,
}


def calibrate(tmp: Path) -> None:
    assert dates("found 2026-12-04; noted 2026-12-15 and 2026-12-10") == ["2026-12-04", "2026-12-10", "2026-12-15"]
    assert owner_of("Owed (readers-bofm): wire it") == "readers-bofm" and owner_of("no owner named") == "unassigned"
    tmp.mkdir(parents=True, exist_ok=True)
    bad = ("1\tthe\tthe\tDET\t_\t_\t2\tdet\t_\t_\n2\ttime\ttime\tNOUN\t_\t_\t0\troot\t_\t_\n"
           "3\tthat\tthat\tPRON\t_\t_\t5\tobl\t_\t_\n4\the\the\tPRON\t_\t_\t5\tnsubj\t_\t_\n5\tcame\tcome\tVERB\t_\t_\t2\tacl:relcl\t_\t_\n\n")
    (tmp / "a.conllu").write_text(bad, encoding="utf-8")
    assert _relative_that_obl(tmp) == 1, "must-find: a PRON obl relative that on 'time'"
    (tmp / "a.conllu").write_text(bad.replace("PRON\t_\t_\t5\tobl", "SCONJ\t_\t_\t5\tmark"), encoding="utf-8")
    assert _relative_that_obl(tmp) == 0, "must-not: the converted SCONJ mark"
    # CodAM's counterexamples to the first probes (2026-12-18): each once read as done.
    assert _w300_done(tmp / "absent")[0] is False and _w300_done(tmp)[0] is False, "must-not: an absent or one-book corpus is done"
    full = tmp / "full"
    full.mkdir(exist_ok=True)
    for i in sorted(BOOK_KEYS):
        (full / f"{i}.conllu").write_text(bad.replace("PRON\t_\t_\t5\tobl", "SCONJ\t_\t_\t5\tmark"), encoding="utf-8")
    assert _w300_done(full)[0] is True, "must-find: fifteen converted books"
    (full / "alma.conllu").write_text("# only a comment\n", encoding="utf-8")
    assert _w300_done(full)[0] is False, "must-not: a comment-only book is parsed input"
    run = 'r = subprocess.run([sys.executable, str(R / "x/zz_check.py")])\n'
    stop = "if r.returncode != 0:\n    sys.exit('no')\n"
    assert _runs_check(run + stop, "zz_check.py"), "must-find: a run whose failure stops the build"
    assert _runs_check(run.replace("[sys.executable, ", '[sys.executable, "-I", "-X", "utf8", ') + stop, "zz_check.py"), "must-find: the same run with Python options"
    for how in ('"x/zz_check.py"', 'R / "x" / "zz_check.py"', 'os.path.join(R, "x", "zz_check.py")'):
        assert _runs_check(run.replace('str(R / "x/zz_check.py")', how) + stop, "zz_check.py"), f"must-find: {how}"
    for why, argv in (("code, not a script", '"-c", "zz_check.py"'), ("a version query", '"--version", "zz_check.py"'), ("another script in a folder of that name", 'str(R / "zz_check.py" / "other.py")'),
                      ("a module", '"-m", "zz_check.py"')):
        assert not _runs_check(run.replace('str(R / "x/zz_check.py")', argv) + stop, "zz_check.py"), f"must-not: {why}"
    for why, src in (("a comment alone", "# zz_check.py runs here\n"), ("a string alone", 'NOTE = "zz_check.py"\n'),
                     ("an ignored result", run), ("another program given the script", 'r = subprocess.run([sys.executable, "other.py", "zz_check.py"])\n' + stop), ("a script only named", 'r = subprocess.run(["echo", "zz_check.py"])\n' + stop),
                     ("the wrong polarity", run + "if not r.returncode:\n    sys.exit('no')\n"), ("the == 0 polarity", run + "if r.returncode == 0:\n    sys.exit('no')\n"),
                     ("a result overwritten before the check", run + "r = subprocess.run(['other'])\n" + stop),
                     ("a check in another function", "def f():\n    " + run + "def g():\n    " + stop.replace("\n    ", "\n        ")),
                     ("another object's run", (run + stop).replace("subprocess.run", "runner.run")), ("a script whose name only ends the same", (run + stop).replace("x/zz", "x/not_zz")),
                     ("a clean exit", run + "if r.returncode != 0:\n    sys.exit(0)\n"), ("dead code", "if False:\n" + "".join("    " + l + "\n" for l in (run + stop).splitlines()))):
        assert not _runs_check(src, "zz_check.py"), f"must-not: {why}"
    sv = [{"ref": f"zz 1:{i}", "edit_groups": [{"edits": [{"sent_id": f"zz_1_{i}_s0", "token": 1, "column": "HEAD", "new": "5"}]}]} for i in (1, 2)]
    cache = {"zz": {"1:1": [[[1, 5, "obl", "NOUN", "x", "x"]]], "1:2": [[[1, 3, "obl", "NOUN", "x", "x"]]]}}
    assert _wave3_present(sv + [sv[0]] * 20, cache) == {"zz 1:1"}, "must count distinct corrected verses, not records"
    assert _lest_done({"a": ["fear came", "\u201cLest he go"]})[0] is False, "must-find: a quoted lest"
    assert _lest_done({"a": []})[0] is False, "must-not: a verse not found is done"
    assert _w361_done({"a": ("alma", ["Now Alma,", "being the judge,", "therefore he went"])})[0] is False, "must-find: the name cut from its clause"
    assert _w361_done({"a": ("alma", ["Now Alma, being the judge,", "therefore he went"])})[0] is True, "must-not: the ruled layout"
    assert _w361_done({"a": ("alma", [])})[0] is False, "must-not: a verse not found is done"
    assert _lest_done({"a": ["fear came", "lest he go"]})[0] is False and _lest_done({"a": ["fear came lest he go"]})[0] is True, "lest"


def probe_specs() -> dict:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import owed_probes
    owed_probes.calibrate()
    return {k: (lambda s=v: owed_probes.run(s)) for k, v in owed_probes.load().items()}, {k for k, v in owed_probes.load().items() if v["kind"] == "none"}


def build(today: str) -> list:
    specs, by_hand = probe_specs()
    import owed_probes   # probe_specs put this folder on the path
    probes = {**specs, **PROBES}
    owed = json.loads(LEDGER.read_text(encoding="utf-8"))["defect_classes_owed"]["classes"]
    rows = []
    for cid, e in owed.items():
        text = json.dumps(e, ensure_ascii=False)
        ds = dates(text)
        filed = (dates(str(e.get("found", ""))) or ds or [""])[0]
        moved = ds[-1] if ds else ""
        park = ""
        m = re.search(r"PARKED[^.]{0,160}", text)
        if m:
            park = m.group(0)
        row = {"id": cid, "owner": (e.get("owner") or owner_of(text)), "filed": filed, "moved": moved, "parked": park,
               "reach_verses": e.get("reach_verses")}
        if cid in probes:
            try:
                done, ev = probes[cid]()
            except Exception as ex:   # a probe that cannot run says so
                done, ev = False, f"probe failed: {ex.__class__.__name__}: {ex}"
            row["probe"] = {"done": done, "evidence": ev, "by_hand": cid in by_hand, "state": owed_probes.state(done, ev)}
        else:
            row["no_spec"] = True
        def days(d):
            return (dt.date.fromisoformat(today) - dt.date.fromisoformat(d)).days if d else None
        row["age_days"], row["idle_days"] = days(filed), days(moved)
        rows.append(row)
    return rows


def split(rows: list) -> dict:
    """Row ids by probe state. 'by_hand' rows have no artifact to probe; their spec says who closes them, and on what."""
    p = {r["id"]: r.get("probe") for r in rows}
    return {"done": [i for i, x in p.items() if x and x["done"]], "by_hand": [i for i, x in p.items() if x and x.get("by_hand")],
            "not_done": [i for i, x in p.items() if x and not x["done"] and not x.get("by_hand")], "no_spec": [i for i, x in p.items() if not x]}


def oldest(rows: list, k: int = 10) -> list:
    live = [r for r in rows if not r["parked"] and not (r.get("probe") or {}).get("done")]
    return sorted(live, key=lambda r: (-(r["idle_days"] or 0), r["id"]))[:k]


def main():
    today = dt.date.today().isoformat()
    with tempfile.TemporaryDirectory() as tmp:
        calibrate(Path(tmp))
    rows = build(today)
    summary = split(rows)
    OUT_JSON.write_text(json.dumps({"generated": today, "rows": rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    probed = [r for r in rows if "probe" in r]
    md = [f"# Owed register (generated {today})", "",
          "Generated by `5-machinery/scripts/owed_register.py` from the BoFM ledger's owed classes. **Do not edit by hand.** "
          "`moved` is the latest date in the entry, a proxy for its last movement. A row with a probe closes when its probe "
          "shows the artifact done. Machine-readable copy: `owed-register.json`.", "",
          "## Probed rows", "", "| id | owner | filed | probe | evidence |", "|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['owner']} | {r['filed']} | {'done' if r['probe']['done'] else 'by hand' if r['probe'].get('by_hand') else 'NOT done'} | {r['probe']['evidence'].replace('|', '/')} |" for r in probed]
    md += ["", "## Idle longest (unparked, not probe-done)", "", "| id | owner | filed | last moved | idle days | reach |", "|---|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['owner']} | {r['filed']} | {r['moved']} | {r['idle_days']} | {r['reach_verses'] if r['reach_verses'] is not None else '-'} |" for r in oldest(rows, 25)]
    owners = {}
    for r in rows:
        owners[r["owner"]] = owners.get(r["owner"], 0) + 1
    md += ["", f"## Counts", "", f"{len(rows)} owed rows; owners: " + ", ".join(f"{k} {v}" for k, v in sorted(owners.items())) + ".", ""]
    OUT_MD.write_text("\n".join(md), encoding="utf-8", newline="\n")
    print(f"owed register: {len(rows)} rows, {len(probed)} probed; owners {owners}")
    for r in probed:
        if r["probe"]["done"] or "INPUT INCOMPLETE" in r["probe"]["evidence"] or r["probe"]["evidence"].startswith("probe failed"):
            print(f"  probe {r['id']}: {'done - read it, then close the class' if r['probe']['done'] else 'NOT done'} - {r['probe']['evidence']}")
    print(f"probe states: {len(summary['done'])} done, {len(summary['not_done'])} not done, {len(summary['by_hand'])} closed by hand, {len(summary['no_spec'])} with no spec")
    print("idle longest:")
    for r in oldest(rows):
        print(f"  {r['id']} ({r['owner']}): filed {r['filed']}, last moved {r['moved']}, idle {r['idle_days']} days")


if __name__ == "__main__":
    main()
