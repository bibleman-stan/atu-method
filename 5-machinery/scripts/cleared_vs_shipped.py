"""Cleared-but-not-shipped check for BoFM switches.

Compares atu-method's ledger of cleared switches (2-evidence/bofm-cleared-switches.json)
with the flags readers-bofm has COMMITTED as shipped (HEAD:5-machinery/scripts/edition-flags.json).
A cleared switch missing from, or set differently in, the shipped flags is reported.

Why: m108 V2 was two-lens cleared on 2026-12-03 and sat unshipped through five
increments while Stan kept seeing the fragments it fixes (Stan, 2026-12-04:
"It was audited and cleared, then left out of the batches - that's an
unacceptable failure in your core duty"). A rule in memory did not prevent it;
this check runs at every session start via loop_health.

Calibrated in-script (default #6): a synthetic shipped set missing one cleared
switch must be reported; the full set must report nothing. On failure it refuses.

Usage: python -I 5-machinery/scripts/cleared_vs_shipped.py   (exit 1 if anything is unshipped)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LEDGER = REPO / "2-evidence" / "bofm-cleared-switches.json"
BOFM = REPO.parent / "readers-bofm"
FLAGS_PATH = "5-machinery/scripts/edition-flags.json"


def unshipped(cleared: dict, shipped: dict) -> list:
    out = []
    for name, entry in cleared.items():
        want = str(entry["value"])
        have = shipped.get(name)
        if have is None:
            out.append((name, want, None, entry.get("cleared", "")))
        elif have != RETIRED and str(have) != want:
            out.append((name, want, have, entry.get("cleared", "")))
    return out


def calibrate(cleared: dict) -> None:
    full = {k: str(v["value"]) for k, v in cleared.items()}
    assert unshipped(cleared, full) == [], "must-not: full shipped set reported a gap"
    probe = next(iter(cleared))
    missing = dict(full)
    del missing[probe]
    got = [r[0] for r in unshipped(cleared, missing)]
    assert got == [probe], f"must-find: dropped {probe}, got {got}"
    wrong = dict(full)
    wrong[probe] = "__wrong__"
    assert [r[0] for r in unshipped(cleared, wrong)] == [probe], "must-find: wrong value"


ENGINE_FILES = ("5-machinery/scripts/seam_sim.py", "5-machinery/scripts/seam_probe.py")
PUBLISH_FILE = "5-machinery/scripts/publish_edition.py"   # publish steps: default off unless shipped; retired by the "retired" list
STEP_RE = re.compile(r'_step\(oral, shipped, _retired, "(SEAM_[A-Z0-9_]+)"|\("[a-z]+", "(SEAM_[A-Z0-9_]+)"\)')


def live(v) -> bool:
    """A shipped value that is on: anything but off or retired (2026-12-15: SEAM_W319_LEN ships "15", which a test
    for "1" alone never saw)."""
    return str(v) not in ("0", "", RETIRED_VALUE)

ENV_RE = re.compile(r'os\.environ\.get\("(SEAM_[A-Z0-9_]+)",\s*"([^"]*)"')
NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]*$")


def engine_switches() -> dict:
    """Every SEAM_* switch the committed engine reads, with its code default (HEAD, not the working tree)."""
    out = {}
    for f in ENGINE_FILES:
        txt = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{f}"],
                             capture_output=True, text=True, encoding="utf-8", check=True).stdout
        for name, default in ENV_RE.findall(txt):
            out.setdefault(name, default)
    pub = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{PUBLISH_FILE}"],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    for a, b in STEP_RE.findall(pub):        # publish steps carry no code default: off unless shipped
        out.setdefault(a or b, "0")
    return out


def classified_names(ledger: dict) -> set:
    """Names atu-method has ruled on: cleared switches plus every name in unshipped_switch_status keys
    ('SEAM_G3 / G4 / G6' -> SEAM_G3, SEAM_G4, SEAM_G6; lowercase part words are ignored)."""
    names = set(ledger.get("switches", {}))
    for key in ledger.get("unshipped_switch_status", {}):
        if key == "about":
            continue
        for part in key.split("/"):
            for tok in part.split():
                if NAME_RE.match(tok):
                    names.add(tok if tok.startswith("SEAM_") else "SEAM_" + tok)
    return names


def unclassified(engine: dict, shipped: dict, named: set) -> list:
    """Boolean switches off by default, not shipped, and never ruled on: the class that let
    SEAM_SA_DEFAULT sit unshipped from 2026-12-03 with nothing reporting it."""
    return sorted(n for n, dflt in engine.items() if dflt == "0" and n not in shipped and n not in named)


def calibrate_unclassified(ledger: dict) -> None:
    named = classified_names(ledger)
    assert "SEAM_SA_DEFAULT" in named and "SEAM_G4" in named and "SEAM_W48_MEMBER" in named, \
        "must-find: the status keys' names were not parsed"
    eng = {"SEAM_ZZ_PROBE": "0", "SEAM_SA_DEFAULT": "0", "SEAM_ZZ_ON": "1", "SEAM_ZZ_SHIPPED": "0"}
    got = unclassified(eng, {"SEAM_ZZ_SHIPPED": "1"}, named)
    assert got == ["SEAM_ZZ_PROBE"], f"must-find only the unruled default-off probe, got {got}"


M187_DESIGN = BOFM / "4-process/design-m187-theory-switches-2026-12-13.md"


def t_rule_holds(text: str) -> set:
    """m187's design keeps a shipped rollout flag that carries a T rule as a flag until its sites read tc_current
    ("a shipped rollout flag that carries a T rule (W172, W176_TWO_FRAMES, ...) folds into its claim only after ...").
    Read from the design itself so the two cannot drift; names gain the SEAM_ prefix the engine uses."""
    m = re.search(r"carries a T rule \(([^)]*)\)", re.sub(r"\s+", " ", text))
    return {"SEAM_" + n.strip() for n in m.group(1).split(",")} if m else set()


def train_findings(ledger: dict, engine: dict, shipped: dict, holds: set = frozenset()) -> list:
    """m147 (4-process/bofm-release-train.md): the in-flight cap, and shipped switches whose flag is not yet retired
    (shipped through the edition flags while the engine default is still off). A flag m187's design holds (a T rule,
    not yet reading tc_current) is reported as held, not as owed (2026-12-13: readers-bofm caught SEAM_W172 and
    SEAM_W176_TWO_FRAMES listed as owed)."""
    rows = []
    t = ledger.get("release_train", {})
    fl, cap = t.get("in_flight", []), t.get("cap", 3)
    if len(fl) > cap:
        rows.append(("WARN", f"release train over its cap ({len(fl)} in flight, cap {cap}): {', '.join(fl)}"))
    shipped_off = sorted(n for n, dflt in engine.items() if dflt == "0" and live(shipped.get(n, "0")))
    retire = [n for n in shipped_off if n not in holds]
    held = [n for n in shipped_off if n in holds]
    if retire:
        rows.append(("WARN", f"BoFM switches shipped but flag not retired ({len(retire)}) - make each the default and "
                             f"delete its flag (m147 (4)): {', '.join(retire)}"))
    if held:
        rows.append(("ok", f"BoFM shipped flags held as flags by m187's design until their T rule reads tc_current "
                           f"({len(held)}): {', '.join(held)}"))
    return rows


def calibrate_train() -> None:
    led = {"release_train": {"cap": 3, "in_flight": ["a", "b", "c", "d"]}}
    got = train_findings(led, {"SEAM_ZZ_SHIP": "0", "SEAM_ZZ_OFF": "0", "SEAM_ZZ_ON": "1"},
                         {"SEAM_ZZ_SHIP": "1", "SEAM_ZZ_ON": "1"})
    assert len(got) == 2 and "4 in flight" in got[0][1], f"must-find the over-cap queue, got {got}"
    assert "SEAM_ZZ_SHIP" in got[1][1] and "SEAM_ZZ_OFF" not in got[1][1] and "SEAM_ZZ_ON" not in got[1][1], \
        f"must-find only the shipped default-off flag, got {got}"
    assert train_findings({"release_train": {"cap": 3, "in_flight": ["a", "b", "c"]}}, {}, {}) == [], \
        "must-not: a queue at its cap"
    holds = t_rule_holds("a shipped rollout flag that carries a T rule (W172, ZZ_T) folds into its claim only after")
    assert holds == {"SEAM_W172", "SEAM_ZZ_T"}, f"must-find the design's named T-rule flags, got {holds}"
    got = train_findings({}, {"SEAM_ZZ_T": "0", "SEAM_ZZ_SHIP": "0"}, {"SEAM_ZZ_T": "1", "SEAM_ZZ_SHIP": "1"}, holds)
    assert "SEAM_ZZ_SHIP" in got[0][1] and "SEAM_ZZ_T" not in got[0][1] and got[1][0] == "ok" and "SEAM_ZZ_T" in got[1][1], \
        f"must-not: a held T-rule flag is not owed retirement; must-find it reported as held, got {got}"
    assert t_rule_holds("unless it carries a T rule, no list") == set(), "must-not: the l.38 phrase without a list"


RETIRED = RETIRED_VALUE = "retired"  # a retired switch is shipped: its flag became the engine's default constant (m147 (4))


def merge_retired(flags: dict, retired: list) -> dict:
    """Shipped set = live flags plus retired names. Before 2026-12-07 only `flags` was read, so once flags emptied
    into `retired` every retired switch was reported 'cleared but not shipped' (SEAM_PAIR_BAR among them)."""
    out = {n: RETIRED for n in retired}
    out.update(flags)
    return out


def calibrate_retired() -> None:
    cl = {"SEAM_ZZ_RET": {"value": "1"}, "SEAM_ZZ_LIVE": {"value": "1"}, "SEAM_ZZ_GONE": {"value": "1"}}
    shipped = merge_retired({"SEAM_ZZ_LIVE": "1"}, ["SEAM_ZZ_RET"])
    got = [r[0] for r in unshipped(cl, shipped)]
    assert got == ["SEAM_ZZ_GONE"], f"must-find only the switch neither flagged nor retired, got {got}"
    assert train_findings({}, {"SEAM_ZZ_RET": "0"}, shipped) == [], "must-not: a retired switch is not 'not retired'"
    fig = train_findings({}, {"SEAM_ZZ_FIG": "0", "SEAM_ZZ_ZERO": "0"}, {"SEAM_ZZ_FIG": "15", "SEAM_ZZ_ZERO": "0"})
    assert fig and "SEAM_ZZ_FIG" in fig[0][1] and "SEAM_ZZ_ZERO" not in fig[0][1], f"must-find a figure-valued shipped flag, got {fig}"
    assert STEP_RE.findall('_step(oral, shipped, _retired, "SEAM_ZZ_STEP", "x.py", "x")')[0][0] == "SEAM_ZZ_STEP", "must-find a publish step"


def shipped_flags() -> dict:
    txt = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{FLAGS_PATH}"],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    d = json.loads(txt)
    return merge_retired(d["flags"], d.get("retired", []))


def stranded(ledger: dict, engine: dict, shipped: dict) -> list:
    """Switches the ledger says are on their way (IN-BATCH, AWAITING-GATE) and that are still off. The class that
    let w163's retirement of the a/an "new referent" point sit in SEAM_W130, "rides the batch in flight", from
    2026-12-06 with nothing reporting it (Stan, 2026-12-11: "I thought we did the sweeps")."""
    names = {}
    for key, status in ledger.get("unshipped_switch_status", {}).items():
        if key != "about" and status.startswith(("IN-BATCH", "AWAITING-GATE")):
            for n in classified_names({"unshipped_switch_status": {key: status}}):
                names[n] = status.split(" ")[0]
    return sorted(n for n in names if engine.get(n) == "0" and n not in shipped)


def calibrate_stranded() -> None:
    led = {"unshipped_switch_status": {"SEAM_ZZ_A": "IN-BATCH - x", "SEAM_ZZ_B": "AWAITING-GATE - x",
                                       "SEAM_ZZ_C": "REJECTED - x", "SEAM_ZZ_D": "IN-BATCH - x"}}
    eng = {n: "0" for n in ("SEAM_ZZ_A", "SEAM_ZZ_B", "SEAM_ZZ_C", "SEAM_ZZ_D")}
    got = stranded(led, eng, {"SEAM_ZZ_D": "retired"})
    assert got == ["SEAM_ZZ_A", "SEAM_ZZ_B"], f"must-find the two still off, got {got}"


def live_but_marked(ledger: dict, shipped: dict) -> list:
    """Switches that are on in the live edition while the ledger's unshipped section still calls them anything but
    LIVE. The mirror of stranded(): on 2026-12-18 sixteen rows (SEAM_W121, SEAM_W130 among them) said awaiting, held
    or in-batch for switches already on, because a ship never came back to its row."""
    out = set()
    for key, status in ledger.get("unshipped_switch_status", {}).items():
        part_row = any(w.islower() and w.isalnum() for w in key.replace("/", " ").split())   # "SEAM_W84 member / alike":
        if key != "about" and not part_row and not status.startswith("LIVE"):            # parts, not the switch
            out |= {n for n in classified_names({"unshipped_switch_status": {key: status}}) if str(shipped.get(n, "0")) not in ("0", "")}
    return sorted(out)


def calibrate_live_but_marked() -> None:
    led = {"unshipped_switch_status": {"about": "x", "SEAM_ZZ_ON": "HELD - x", "SEAM_ZZ_FIG": "IN-BATCH - x",
                                       "SEAM_ZZ_RET": "OWED - x", "SEAM_ZZ_OFF": "HELD - x", "SEAM_ZZ_ZERO": "OWED - x",
                                       "SEAM_ZZ_SAID": "LIVE - x", "SEAM_ZZ_PART member / alike": "PARKED - x"}}
    got = live_but_marked(led, {"SEAM_ZZ_ON": "1", "SEAM_ZZ_FIG": "15", "SEAM_ZZ_RET": RETIRED_VALUE,
                                "SEAM_ZZ_ZERO": "0", "SEAM_ZZ_SAID": "1", "SEAM_ZZ_PART": RETIRED_VALUE})
    assert got == ["SEAM_ZZ_FIG", "SEAM_ZZ_ON", "SEAM_ZZ_RET"], \
        f"must-find the on, figure-valued and retired switches; must-not the off, zero, LIVE or part-row ones; got {got}"


PARSE_PATH = "data/parses/v0-cache"
INPUT_PATH = "data/text-files/v4-assembled"


def _last_touch(path: str, rev: str = "HEAD") -> int:
    """Committer time of the last commit at or before `rev` that touched `path` in readers-bofm."""
    out = subprocess.run(["git", "-C", str(BOFM), "log", "-1", "--format=%ct", rev, "--", path],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()
    return int(out) if out else 0


def input_stale(parse_t: int, input_t: int) -> bool:
    """m207 (2): the parse changed after the input lines were last regenerated, so lever 2 corrections do not
    reach the seams inside input lines (LEVER2_INPUT_BREAKS_STALE). A commit touching both is not stale."""
    return parse_t > input_t


def calibrate_input_stale() -> None:
    assert input_stale(200, 100) and not input_stale(100, 100) and not input_stale(100, 200), "synthetic"
    # Real must-find: de330e8 (2026-12-17) shipped three lever 2 records without regenerating v4-assembled.
    assert input_stale(_last_touch(PARSE_PATH, "de330e8"), _last_touch(INPUT_PATH, "de330e8")), \
        "must-find: de330e8's parse change after the last regeneration"
    # Real must-not: bc3da09 (2026-12-18) is the regeneration itself.
    assert not input_stale(_last_touch(PARSE_PATH, "bc3da09"), _last_touch(INPUT_PATH, "bc3da09")), \
        "must-not: bc3da09 regenerated the inputs"


ENGINE_PATHS = ["5-machinery/scripts/seam_sim.py", "5-machinery/scripts/publish_edition.py"]
DETERMINISM_RECORD = "5-machinery/scripts/determinism-last.json"   # readers-bofm writes {commit, date, result}


def determinism_findings(record: dict | None, engine_t: int, record_t: int, now: float) -> list:
    """m209 (d): a real publish reuses its dry run, so the off-path rerun is the only check that the engine
    gives the same answer twice. Fail on a recorded mismatch; warn when an engine change is more than a
    day newer than the last rerun, or when no rerun has been recorded."""
    if record is None:
        return [("WARN", "no determinism rerun recorded yet (readers-bofm " + DETERMINISM_RECORD + ", m209 (d))")]
    if record.get("result") != "equal":
        return [("FAIL", f"determinism rerun at {record.get('commit', '?')} did not equal the live v5: {record.get('result')}")]
    if engine_t > record_t and now - engine_t > 86400:
        return [("WARN", "engine code changed more than a day after the last determinism rerun - rerun when the machine is free (m209 (d))")]
    return []


def calibrate_determinism() -> None:
    assert determinism_findings({"result": "differs: 2 verses"}, 0, 0, 0)[0][0] == "FAIL", "must-find a mismatch"
    assert determinism_findings({"result": "equal"}, 200000, 100, 300000)[0][0] == "WARN", "must-find a stale rerun"
    assert determinism_findings({"result": "equal"}, 100, 200, 300000) == [], "must-not: rerun newer than the engine"
    assert determinism_findings({"result": "equal"}, 200000, 100, 210000) == [], "must-not: engine change under a day old"


def check_determinism() -> list:
    import time
    calibrate_determinism()
    r = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{DETERMINISM_RECORD}"],
                       capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    rec = json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
    engine_t = max(_last_touch(p) for p in ENGINE_PATHS)
    rec_t = _last_touch(DETERMINISM_RECORD) if rec else 0
    return determinism_findings(rec, engine_t, rec_t, time.time())


REACH_FROM = "2026-12-18"   # m207 (4): classes filed from this date carry reach_verses


def _found_date(entry: dict) -> str:
    m = re.search(r"20\d\d-\d\d-\d\d", str(entry.get("found", "")))
    return m.group(0) if m else ""


def unranked_new(owed: dict) -> list:
    return sorted(k for k, v in owed.items()
                  if _found_date(v) >= REACH_FROM and not isinstance(v.get("reach_verses"), int)
                  and not str(v.get("reach_note", "")).startswith("unmeasured:"))


def ranked(owed: dict) -> list:
    return sorted(((k, v["reach_verses"]) for k, v in owed.items() if isinstance(v.get("reach_verses"), int)),
                  key=lambda x: -x[1])


def calibrate_reach() -> None:
    owed = {"ZZ_OLD": {"found": "2026-12-04 x"}, "ZZ_NEW": {"found": "2026-12-18 x"},
            "ZZ_NEW_OK": {"found": "2026-12-19", "reach_verses": 5}, "ZZ_BIG": {"found": "", "reach_verses": 40}}
    owed["ZZ_NOTE_OK"] = {"found": "2026-12-19", "reach_note": "unmeasured: the build's reach report sets it"}
    owed["ZZ_NOTE_VAGUE"] = {"found": "2026-12-19", "reach_note": "some verses"}
    assert unranked_new(owed) == ["ZZ_NEW", "ZZ_NOTE_VAGUE"], f"must-find the new class without a count and the vague note, got {unranked_new(owed)}"
    assert ranked(owed) == [("ZZ_BIG", 40), ("ZZ_NEW_OK", 5)], f"must rank by count, got {ranked(owed)}"


def check() -> list:
    """Rows for loop_health: (flag, message)."""
    cleared = json.loads(LEDGER.read_text(encoding="utf-8"))["switches"]
    calibrate(cleared)
    calibrate_retired()
    gaps = unshipped(cleared, shipped_flags())
    assert "SEAM_PAIR_BAR" not in [g[0] for g in gaps], "known-good: SEAM_PAIR_BAR is retired (readers-bofm PAIR_BAR = True)"
    waiting = json.loads(LEDGER.read_text(encoding="utf-8")).get("awaiting_atu_method_read", {}).get("verses", {})
    rows = [("WARN", f"BoFM verses held for atu-method's read: {', '.join(waiting)}")] if waiting else []
    owed = json.loads(LEDGER.read_text(encoding="utf-8")).get("defect_classes_owed", {}).get("classes", {})
    if owed:
        rows.append(("WARN", f"BoFM defect classes found but not yet live-fixed ({len(owed)}): {', '.join(owed)}"))
        calibrate_reach()
        top, bare = ranked(owed), unranked_new(owed)
        rows.append(("WARN", "BoFM owed classes by verses reached, build largest first (m207 (4)): "
                             + ("; ".join(f"{k} {n}" for k, n in top[:8]) or "none counted yet")
                             + f" - {len(owed) - len(top)} without a count"))
        if bare:
            rows.append(("FAIL", f"owed classes filed since {REACH_FROM} without reach_verses (m207 (4)): {', '.join(bare)}"))
    rows += check_determinism()
    calibrate_input_stale()
    p_t, i_t = _last_touch(PARSE_PATH), _last_touch(INPUT_PATH)
    if input_stale(p_t, i_t):
        rows.append(("FAIL", "readers-bofm parse (v0-cache) changed after v4-assembled was last regenerated - "
                             "run regen_gate.py in the same ship (m207 (2), LEVER2_INPUT_BREAKS_STALE)"))
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    gated = {k: v for k, v in ledger.get("on_wiki_audit_pass", {}).items() if k != "about" and v}
    if gated:
        rows.append(("WARN", "actions owed when a wiki ruling passes its audit: "
                             + "; ".join(f"{k} ({len(v)})" for k, v in gated.items())))
    calibrate_unclassified(ledger)
    loose = unclassified(engine_switches(), shipped_flags(), classified_names(ledger))
    if loose:
        rows.append(("FAIL", f"BoFM switches off and never ruled on ({len(loose)}) - classify each in the ledger's "
                             f"unshipped_switch_status: {', '.join(loose)}"))
    calibrate_train()
    holds = t_rule_holds(M187_DESIGN.read_text(encoding="utf-8")) if M187_DESIGN.exists() else set()
    if not holds:
        rows.append(("WARN", f"m187 design's T-rule flag list not found ({M187_DESIGN.name}); every shipped flag reads as owed"))
    rows += train_findings(ledger, engine_switches(), shipped_flags(), holds)
    calibrate_stranded()
    stuck = stranded(ledger, engine_switches(), shipped_flags())
    if stuck:
        rows.append(("WARN", f"BoFM switches marked on their way but still off ({len(stuck)}) - rulings in them are not "
                             f"live: {', '.join(stuck)}"))
    calibrate_live_but_marked()
    late = live_but_marked(ledger, shipped_flags())
    if late:
        rows.append(("FAIL", f"BoFM switches live in the edition but not marked LIVE in unshipped_switch_status "
                             f"({len(late)}) - correct the row: {', '.join(late)}"))
    if not gaps:
        return rows + [("ok", f"all {len(cleared)} cleared BoFM switches are shipped")]
    names = ", ".join(n for n, *_ in gaps)
    return rows + [("FAIL", f"CLEARED BUT NOT SHIPPED (BoFM): {names} - ship them first")]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    cleared = json.loads(LEDGER.read_text(encoding="utf-8"))["switches"]
    try:
        calibrate(cleared)
        calibrate_retired()
    except AssertionError as e:
        print(f"CALIBRATION FAILED, refusing to report: {e}")
        return 2
    print("calibration: ok (must-find missing + wrong value; must-not full set)")
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    try:
        calibrate_unclassified(ledger)
    except AssertionError as e:
        print(f"CALIBRATION FAILED (unclassified check), refusing to report: {e}")
        return 2
    loose = unclassified(engine_switches(), shipped_flags(), classified_names(ledger))
    print(f"switches off by default, unshipped and never ruled on ({len(loose)}): {', '.join(loose) or 'none'}")
    gaps = unshipped(cleared, shipped_flags())
    if not gaps:
        print(f"all {len(cleared)} cleared switches are shipped")
        return 0
    print(f"cleared but NOT shipped at readers-bofm HEAD ({len(gaps)}):")
    for name, want, have, when in gaps:
        print(f"  {name}={want} (shipped: {have}) - cleared {when}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
