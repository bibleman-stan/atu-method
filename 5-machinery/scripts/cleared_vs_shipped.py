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


def train_findings(ledger: dict, engine: dict, shipped: dict) -> list:
    """m147 (4-process/bofm-release-train.md): the in-flight cap, and shipped switches whose flag is not yet retired
    (shipped through the edition flags while the engine default is still off)."""
    rows = []
    t = ledger.get("release_train", {})
    fl, cap = t.get("in_flight", []), t.get("cap", 3)
    if len(fl) > cap:
        rows.append(("WARN", f"release train over its cap ({len(fl)} in flight, cap {cap}): {', '.join(fl)}"))
    retire = sorted(n for n, dflt in engine.items() if dflt == "0" and str(shipped.get(n, "0")) == "1")
    if retire:
        rows.append(("WARN", f"BoFM switches shipped but flag not retired ({len(retire)}) - make each the default and "
                             f"delete its flag (m147 (4)): {', '.join(retire)}"))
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


RETIRED = "retired"  # a retired switch is shipped: its flag became the engine's default constant (m147 (4))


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
    rows += train_findings(ledger, engine_switches(), shipped_flags())
    calibrate_stranded()
    stuck = stranded(ledger, engine_switches(), shipped_flags())
    if stuck:
        rows.append(("WARN", f"BoFM switches marked on their way but still off ({len(stuck)}) - rulings in them are not "
                             f"live: {', '.join(stuck)}"))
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
