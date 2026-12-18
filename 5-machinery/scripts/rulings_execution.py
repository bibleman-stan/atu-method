"""Ruled-but-not-carried-out check.

Every ruling in Decision-Log.md from FROM_ID up must have a row in 5-machinery/rulings-execution.json
saying whether its work was done, needs nothing, or is owed - and an owed row must name where it is
tracked. A ruling with no row, an owed row with no tracker, or a row marked 'dropped' fails.

Why: m115's C2 apply, m128 / m129, m112 (C5) and m116 (w72's forced split) were each ruled by Stan and
then dropped, with nothing reporting it (Stan, 2026-12-04: "So yet another thing I told you to do that
slipped through the cracks"). cleared_vs_shipped.py covers engine switches only; this covers rulings.

Calibrated in-script (default #6): a synthetic log with an unrowed ruling, a tracker-less owed row and a
dropped row must report all three; a complete set must report nothing. On failure it refuses.

Usage: python -I 5-machinery/scripts/rulings_execution.py   (exit 1 if anything fails)
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
from decision_paths import decision_file
LOG = decision_file(REPO, "method")
EXEC = REPO / "5-machinery" / "rulings-execution.json"
ROW_RE = re.compile(r"^\| \*\*m(\d+)\*\* \|", re.M)
STATUSES = {"done", "none", "owed", "dropped"}
RULINGS_MD = REPO / "Rulings.md"
LEDGER = REPO / "2-evidence" / "bofm-cleared-switches.json"
SIBLING_FROM = "2026-12-18"   # atu-nlp-wiki dropped-work audit fix 1: w- and a-rulings ruled from this date need a row
SIB_RE = re.compile(r"^\| \d+ \| (20\d\d-\d\d-\d\d) \| \*\*([wa]\d+)\*\*", re.M)


def sibling_rulings(md: str) -> list:
    """(id, date) for every w- and a-ruling in the generated Rulings.md."""
    return [(i, d) for d, i in SIB_RE.findall(md)]


def sibling_problems(sibs: list, rows: dict, cutoff: str) -> tuple:
    """(new rulings with no row - FAIL, older rulings with no row - backfill count)."""
    new = [i for i, d in sibs if d >= cutoff and i not in rows]
    old = [i for i, d in sibs if d < cutoff and i not in rows]
    return new, old


def ruled_ids(log_text: str, from_id: int) -> list:
    return sorted({int(n) for n in ROW_RE.findall(log_text) if int(n) >= from_id})


def problems(ids: list, rows: dict) -> list:
    out = []
    for n in ids:
        r = rows.get(f"m{n}")
        if r is None:
            out.append((f"m{n}", "ruled, no execution row"))
        elif r.get("status") not in STATUSES:
            out.append((f"m{n}", f"unknown status {r.get('status')!r}"))
        elif r["status"] == "dropped":
            out.append((f"m{n}", "DROPPED - give it a tracker today"))
        elif r["status"] == "owed" and not r.get("tracker", "").strip():
            out.append((f"m{n}", "owed with no tracker"))
        elif r["status"] in ("done", "none") and not r.get("evidence", "").strip():
            out.append((f"m{n}", f"{r['status']} with no evidence"))
    return out


def untracked_rows(rows: dict) -> list:
    """Owed rows still marked UNTRACKED: the record must name where the work is tracked (atu-nlp-wiki, 2026-12-18)."""
    return sorted(k for k, r in rows.items() if r.get("status") == "owed" and str(r.get("tracker", "")).lstrip().upper().startswith("UNTRACKED"))


def closed_class_rows(rows: dict, closed: set) -> list:
    """(row, classes) for owed rows whose tracker names a closed ledger class: the work is either done or tracked nowhere
    (atu-nlp-wiki, 2026-12-18: w75 still pointed at BC_GUARD_RULED_WEIGHT after it closed)."""
    out = []
    for k, r in rows.items():
        hit = sorted(set(re.findall(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b", str(r.get("tracker", "")))) & closed) if r.get("status") == "owed" else []
        if hit:
            out.append((k, hit))
    return sorted(out)


def calibrate() -> None:
    cc = {"w1": {"status": "owed", "tracker": "ledger AB_CD, then x"}, "w2": {"status": "owed", "tracker": "ledger AB_CD_EF"},
          "w3": {"status": "done", "tracker": "ledger AB_CD"}}
    assert closed_class_rows(cc, {"AB_CD"}) == [("w1", ["AB_CD"])], "must-find an owed row on a closed class, never a longer name or a done row"
    assert untracked_rows({"w1": {"status": "owed", "tracker": "UNTRACKED: x"}, "w2": {"status": "owed", "tracker": "ledger X"},
                           "w3": {"status": "done", "tracker": "UNTRACKED"}}) == ["w1"], "must-find an owed UNTRACKED row only"
    log = "| **m5** | x |\n| **m7** | x |\n| **m8** | x |\n| **m9** | x |\n| **m10** | x |\n"
    ids = ruled_ids(log, 7)
    assert ids == [7, 8, 9, 10], f"must-find: row parsing gave {ids}"
    good = {"m7": {"status": "done", "evidence": "c1"}, "m8": {"status": "owed", "tracker": "t"},
            "m9": {"status": "none", "evidence": "e"}, "m10": {"status": "done", "evidence": "c2"}}
    assert problems(ids, good) == [], "must-not: a complete set reported a problem"
    bad = dict(good)
    del bad["m7"]
    bad["m8"] = {"status": "owed", "tracker": ""}
    bad["m9"] = {"status": "dropped", "tracker": ""}
    got = sorted(p[0] for p in problems(ids, bad))
    assert got == ["m7", "m8", "m9"], f"must-find: unrowed / tracker-less / dropped, got {got}"
    md = "| 1 | 2026-12-17 | **w1** (atu-nlp-wiki) | x |\n| 2 | 2026-12-19 | **a2** (readers-bofm) | x |\n| 3 | 2026-12-19 | **m3** (atu-method) | x |\n"
    sib = sibling_rulings(md)
    assert sib == [("w1", "2026-12-17"), ("a2", "2026-12-19")], f"must-find w/a rows only, got {sib}"
    assert sibling_problems(sib, {}, "2026-12-18") == (["a2"], ["w1"]), "must-find: new unrowed fails, old counts"
    assert sibling_problems(sib, {"a2": {"status": "none"}}, "2026-12-18") == ([], ["w1"]), "must-not: a rowed new ruling"


def load():
    ex = json.loads(EXEC.read_text(encoding="utf-8"))
    return ex, ruled_ids(LOG.read_text(encoding="utf-8"), int(ex["from_id"]))


def check() -> list:
    """Rows for loop_health: (flag, message)."""
    calibrate()
    ex, ids = load()
    rows = ex["rulings"]
    bad = problems(ids, rows)
    owed = [k for k in sorted(rows, key=lambda k: int(k[1:])) if rows[k]["status"] == "owed"]
    out = []
    if ex.get("older_rows_unclassified"):
        out.append(("WARN", f"rulings execution: {ex['older_rows_unclassified']}"))
    if owed:
        out.append(("WARN", f"rulings ruled but not yet carried out ({len(owed)}): {', '.join(owed)}"))
    if bad:
        out.append(("FAIL", "RULINGS WITH NO EXECUTION TRACKING: " + "; ".join(f"{k} {m}" for k, m in bad)))
    else:
        out.append(("ok", f"every ruling m{ex['from_id']}+ ({len(ids)}) has an execution row"))
    if RULINGS_MD.exists():
        sib = sibling_rulings(RULINGS_MD.read_text(encoding="utf-8"))
        new, old = sibling_problems(sib, rows, SIBLING_FROM)
        if new:
            out.append(("FAIL", f"w-/a-rulings ruled since {SIBLING_FROM} with no execution row: {', '.join(new)}"))
        if old:
            out.append(("WARN", f"{len(old)} of {len(sib)} older w-/a-rulings have no execution row yet (backfill owed; "
                                f"until then Rulings.md shows them 'untracked', never a keyword guess)"))
    untracked = untracked_rows(rows)
    if untracked:
        out.append(("FAIL", f"owed rows whose tracker says UNTRACKED (name the ledger class): {', '.join(untracked)}"))
    closed = set(json.loads(LEDGER.read_text(encoding="utf-8"))["defect_classes_closed"]["classes"])
    for k, hit in closed_class_rows(rows, closed):
        out.append(("FAIL", f"owed row {k} is tracked on a closed ledger class ({', '.join(hit)}): name an open class, or mark it done with evidence"))
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        calibrate()
    except AssertionError as e:
        print(f"CALIBRATION FAILED, refusing to report: {e}")
        return 2
    print("calibration: ok (must-find unrowed / tracker-less / dropped; must-not complete set)")
    rows = check()
    for flag, msg in rows:
        print(f"{flag}: {msg}")
    return 1 if any(f == "FAIL" for f, _ in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
