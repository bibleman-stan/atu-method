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
        elif str(have) != want:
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


def shipped_flags() -> dict:
    txt = subprocess.run(["git", "-C", str(BOFM), "show", f"HEAD:{FLAGS_PATH}"],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return json.loads(txt)["flags"]


def check() -> list:
    """Rows for loop_health: (flag, message)."""
    cleared = json.loads(LEDGER.read_text(encoding="utf-8"))["switches"]
    calibrate(cleared)
    gaps = unshipped(cleared, shipped_flags())
    waiting = json.loads(LEDGER.read_text(encoding="utf-8")).get("awaiting_atu_method_read", {}).get("verses", {})
    rows = [("WARN", f"BoFM verses held for atu-method's read: {', '.join(waiting)}")] if waiting else []
    owed = json.loads(LEDGER.read_text(encoding="utf-8")).get("defect_classes_owed", {}).get("classes", {})
    if owed:
        rows.append(("WARN", f"BoFM defect classes found but not yet live-fixed ({len(owed)}): {', '.join(owed)}"))
    if not gaps:
        return rows + [("ok", f"all {len(cleared)} cleared BoFM switches are shipped")]
    names = ", ".join(n for n, *_ in gaps)
    return rows + [("FAIL", f"CLEARED BUT NOT SHIPPED (BoFM): {names} - ship them first")]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    cleared = json.loads(LEDGER.read_text(encoding="utf-8"))["switches"]
    try:
        calibrate(cleared)
    except AssertionError as e:
        print(f"CALIBRATION FAILED, refusing to report: {e}")
        return 2
    print("calibration: ok (must-find missing + wrong value; must-not full set)")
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
