#!/usr/bin/env python3
"""The scheduled health run (atu-method decision m21, with m25 built in).

WHY. Every check here used to run only when a session started — so during the
108-day dormancy (2026-08-13 .. 2026-11-30) nothing ran, and three dead
safeguards were later found by hand. This runs on GitHub (`.github/workflows/
health.yml`: weekly, on every push to atu-method, and on demand), and a failed
run EMAILS Stan — a finding reaches him while nobody is working.

FAILS ONLY ON SOMETHING NEW. A check that fails every week for a known reason
teaches the reader to ignore the email, which is how alarms stop working. So
every known failure is listed, dated and explained in
`5-machinery/health-waivers.json`; the run fails only on a finding that is not
there. A waiver whose finding has disappeared is reported so it can be removed.

WHAT IT RUNS
  1. checker audit (m25) — every checker-shaped script in 5-machinery/scripts
     must be registered below with how its calibration runs; an unregistered
     checker, or one whose calibration fails, FAILS the run (meta-wiki's
     "detector of detectors"). Also runs every 5-machinery/hooks/*.py
     --selftest: guards are checkers too.
  2. pointers — check_broken_pointers.py (hub + reader orientation files),
     compared against the waiver list.
  3. --sites — the five reader domains publish exactly their guest list
     (verify_pages_site.py). Network-heavy; scheduled/manual runs only.
  4. --bofm-validators — readers-bofm's validator suite vs its baseline; a
     regression is waived only up to its recorded count (Decision-Log m2:
     the per-violation set-diff that would replace counts is still unbuilt).

    python health_ci.py --calibrate
    python health_ci.py [--sites] [--bofm-validators]
    python health_ci.py --bofm-validators --write-waivers   # bootstrap / re-baseline, by hand only
"""

import argparse
import datetime as _dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _root() -> Path:
    here = Path(__file__).resolve()
    return next((p for p in here.parents if (p / ".git").exists()), here.parent)


REPO = _root()
REPOS = REPO.parent
SCRIPTS = REPO / "5-machinery" / "scripts"
WAIVERS = REPO / "5-machinery" / "health-waivers.json"
PY = sys.executable

# m25: how each checker proves it can see. A list = run with these args and
# expect exit 0. "in-run" = the script asserts its own poles every time it
# reports and refuses to report when they fail (verified by reading it).
CHECKERS = {
    "decision_log.py": ["--calibrate"],
    "sync_vault.py": ["--calibrate"],
    "detect_reorg_mangles.py": ["--calibrate"],
    "check_root_resolution.py": ["--calibrate"],
    "retraction_threshold.py": ["--calibrate"],
    "measure_licensor_share.py": ["--calibrate"],  # ATU-line denominator poles; refuses partial runs  # normaliser + event dedupe + known-bad merge guard
    "health_ci.py": ["--calibrate"],
    "rule_index.py": ["--calibrate"],
    "rulings_list.py": ["--calibrate"],   # master rulings list (Stan 2026-12-02): supersession-link detector poles      # m61 resolver: heading/registry/table parsing, collision and validator-match poles
    "swap_guard.py": "in-run",              # refuses a staged copy that won't compile or fails its self-test; restores the backup
    "check_broken_pointers.py": "in-run",   # reader-pass poles; prints MISCALIBRATED and exits 1
    "verify_pages_site.py": "in-run",       # index.html must be served, asserted every run
    "check_framework_integrity.py": ["--calibrate"],   # Stan 2026-12-11: planted unresolved ID, live withdrawn ID, false quote, and their good twins
    "loop_health.py": "in-run",             # PARTIAL: only check_hooks and check_evidence_pins carry poles; machine-local, not run on GitHub
}
CHECKER_NAME = re.compile(r"^(check_|verify_|validate_|detect_|decision_log|sync_vault|loop_health|health_|swap_guard|retraction_threshold|measure_|rule_index|rulings_list)")
SITES = [("readers-lxx", "lxx-reader.com"), ("readers-vulgate", "vulgate-reader.com"),
         ("readers-gnt", "gnt-reader.com"), ("readers-tanakh", "tanakh-reader.com"),
         ("readers-bofm", "bomreader.com")]
REGRESSION_RE = re.compile(r"^\s*(validate_\S+\.py): baseline=(\d+) -> current=(\d+)", re.M)

# The coverage boundary of the GitHub run, stated rather than hidden (meta-wiki
# #61: an exemption is a silent coverage boundary unless it is named and poled).
# These exist only on Stan's machine — gitignored `private/` (a Dropbox
# junction), untracked `research/` and staging folders, his home folder, and
# repos the workflow does not check out — so on GitHub a pointer to them can
# never resolve. They are still checked on his machine by check_broken_pointers.
# First GitHub run, 2026-11-30: 19 such pointers reported as NEW; all of this kind.
LOCAL_ONLY = re.compile(
    r"-> (?:~/|.*\bprivate/|.*\bresearch/|.*\bbiblical-corpora/|.*\breaders-gnt-morph/|"
    r".*\brev-reader/|.*data/text-files/v1-clauses?/)")
# 2-evidence/projection-v1/ left this list 2026-12-01: readers-lxx now tracks it (17e9395).


def is_local_only(finding: str) -> bool:
    return bool(LOCAL_ONLY.search(finding))


# One door in, one door out for Stan's decisions (2026-12-01): every live
# proposal names its ID on a **Decision:** line, and each ID is open in
# Pending-Decisions.md or ruled in Decision-Log.md. 4-process/records/ is history.
DECISION_LINE = re.compile(r"^\*\*Decision:\*\*(.*)$", re.M)


def proposal_findings(texts: dict, pending: str, log: str) -> list:
    known = (set(re.findall(r"^### (m\d+)\b", pending, re.M))
             | set(re.findall(r"^\| \*\*(m\d+)\*\* \|", log, re.M)))
    out = []
    for name, t in sorted(texts.items()):
        m = DECISION_LINE.search(t)
        ids = re.findall(r"\bm\d+\b", m.group(1)) if m else []
        if not ids:
            out.append(f"{name}: no **Decision:** line naming an ID — enter it in Pending-Decisions.md")
        out += [f"{name}: {i} is in neither Pending-Decisions.md nor Decision-Log.md" for i in ids if i not in known]
    return out


def id_findings(pending: str, log: str) -> list:
    """Every decision has a permanent ID (Stan, 2026-12-01): each m-ID is open
    once or logged once, never both, and the next-ID counter is above them all."""
    opened = re.findall(r"^### (m\d+)\b", pending, re.M)
    logged = re.findall(r"^\| \*\*(m\d+)\*\* \|", log, re.M)
    out = [f"{i} opened {opened.count(i)} times" for i in sorted(set(opened)) if opened.count(i) > 1]
    out += [f"{i} logged {logged.count(i)} times" for i in sorted(set(logged)) if logged.count(i) > 1]
    out += [f"{i} is both open and logged" for i in sorted(set(opened) & set(logged))]
    nxt = re.search(r"\(next: \*\*m(\d+)\*\*\)", pending)
    top = max((int(i[1:]) for i in opened + logged), default=0)
    if not nxt:
        out.append("Pending-Decisions.md has no '(next: **mN**)' counter")
    elif int(nxt.group(1)) <= top:
        out.append(f"next-ID counter m{nxt.group(1)} would reuse an ID (highest used: m{top})")
    else:
        # conservation (atu-nlp-wiki a0d99b0, after its lost w162): every issued ID is open or logged
        have = set(opened) | set(logged)
        out += [f"m{i} was issued but is neither open nor logged (lost)" for i in range(1, int(nxt.group(1)))
                if f"m{i}" not in have]
    return out


def run(args, cwd=None, timeout=1800):
    # a hook's GIT_INDEX_FILE and kin must not reach a checker that builds its own repo (CodAM, 2026-12-18)
    env = {k: v for k, v in os.environ.items() if k not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY")}
    env["PYTHONIOENCODING"] = "utf-8"
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout, env=env)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def load_waivers() -> dict:
    if WAIVERS.exists():
        return json.loads(WAIVERS.read_text(encoding="utf-8"))
    return {"pointers": {}, "bofm_validators": {}}


def json_findings(texts: dict) -> list:
    """texts: {path: content}. A tracked JSON file that does not parse breaks every script that loads
    it (c2e8323 shipped the release ledger with unescaped quotes; loop_health and cleared_vs_shipped
    then failed). Flags each file that json.loads rejects."""
    bad = []
    for path, t in sorted(texts.items()):
        try:
            json.loads(t)
        except json.JSONDecodeError as e:
            bad.append(f"{path}: {e.msg} at line {e.lineno} col {e.colno}")
    return bad


def json_valid(report: list) -> bool:
    files = run(["git", "ls-files", "*.json"], cwd=REPO)[1].split()
    texts = {f: (REPO / f).read_text(encoding="utf-8") for f in files if (REPO / f).exists()}
    bad = json_findings(texts)
    report.append(f"{'ok  ' if not bad else 'FAIL'} json: {len(texts)} tracked JSON file(s) parsed, {len(bad)} invalid")
    report += [f"     {x}" for x in bad]
    return not bad


def compare(found: set, waived: dict):
    """(new, stale): findings not waived; waivers whose finding is gone."""
    return sorted(found - set(waived)), sorted(set(waived) - found)


_FI_LINE = re.compile(r"^(\w+ [^:\s]+\.md):\d+:")


def fi_key(finding: str) -> str:
    """A framework-integrity finding without its line number, so a waiver survives edits above it
    (2026-12-13: the Mosiah 18:2 quote waiver broke three times in one day on line shifts alone)."""
    return _FI_LINE.sub(r"\1:", finding)


def compare_fi(found: set, waived: dict):
    """compare() on line-free keys; reports the found / waived strings as they are."""
    fk = {fi_key(f): f for f in found}
    wk = {fi_key(w): w for w in waived}
    return sorted(fk[k] for k in fk.keys() - wk.keys()), sorted(wk[k] for k in wk.keys() - fk.keys())


def calibrate() -> bool:
    """This runner is itself a checker (m25): its new-vs-waived comparison must
    flag an unwaived finding and must not flag a waived one."""
    new, stale = compare({"a -> b.md", "c -> d.md"}, {"a -> b.md": {}, "e -> f.md": {}})
    ok = new == ["c -> d.md"] and stale == ["e -> f.md"]
    print(f"  [{'PASS' if ok else 'FAIL'}] unwaived finding is new; vanished waiver is stale (new={new}, stale={stale})")
    q = 'QUOTE framework.md:{}: attributed to Stan, in no row or record: "{}"'
    n1, s1 = compare_fi({q.format(532, "x y")}, {q.format(529, "x y"): {}})
    n2, s2 = compare_fi({q.format(532, "x z")}, {q.format(529, "x y"): {}})
    ok_fi = (n1, s1) == ([], []) and n2 == [q.format(532, "x z")] and s2 == [q.format(529, "x y")]
    print(f"  [{'PASS' if ok_fi else 'FAIL'}] framework-integrity waiver survives a line shift; a changed quote is still new")
    ok = ok and ok_fi
    m = REGRESSION_RE.findall("  validate_rule_12_compound_verb.py: baseline=1 -> current=3  (+2)\n")
    ok2 = m == [("validate_rule_12_compound_verb.py", "1", "3")]
    print(f"  [{'PASS' if ok2 else 'FAIL'}] validator regression line parses")
    ok3 = (is_local_only("reader_pointers: readers-gnt/CLAUDE.md -> private/01-method/")
           and is_local_only("reader_pointers: readers-tanakh/CLAUDE.md -> ~/repos/biblical-corpora/bhsa/")
           and not is_local_only("reader_pointers: readers-gnt/CLAUDE.md -> 1-method/framework.md")
           and not is_local_only("hub_doc_paths: 00-start-here.md -> 2-evidence/missing.md"))
    print(f"  [{'PASS' if ok3 else 'FAIL'}] machine-local boundary: private/ and ~/ set aside on GitHub; repo paths still fail")
    f = proposal_findings({"open.md": "**Decision:** m2 — x\n", "ruled.md": "**Decision:** m1, m2\n",
                           "orphan.md": "**Status:** draft\n", "ghost.md": "**Decision:** m999\n"},
                          "### m2 — [2026] open question\n", "| **m1** | 2026 | ruled |\n")
    ok4 = (len(f) == 2 and f[0].startswith("ghost.md: m999") and f[1].startswith("orphan.md: no **Decision:**"))
    print(f"  [{'PASS' if ok4 else 'FAIL'}] proposals: orphan and unknown ID flagged; open and ruled IDs pass ({f})")
    good = id_findings("### m3 — open\n(next: **m4**)\n", "| **m1** | x |\n| **m2** | y |\n")
    bad = id_findings("### m2 — open\n### m3 — a\n### m3 — b\n(next: **m3**)\n", "| **m1** | x |\n| **m1** | y |\n| **m2** | z |\n")
    lost = id_findings("### m3 — open\n(next: **m5**)\n", "| **m1** | x |\n| **m2** | y |\n")
    ok5 = good == [] and len(bad) == 4 and lost == ["m4 was issued but is neither open nor logged (lost)"]
    print(f"  [{'PASS' if ok5 else 'FAIL'}] decision IDs: clean set passes; reuse, double-open, open+logged, stale counter, lost ID flagged ({bad + lost})")
    c = cite_findings([("2-evidence/bofm-cleared-switches.json", "barred by framework l.80 (clause-final)"),
                       ("Pending-Decisions.md", "the bar at l.75 holds"),
                       ("2-evidence/bofm-cleared-switches.json", "seam_sim.py l.2163 returns a bar"),
                       ("2-evidence/bofm-cleared-switches.json", "FW-BAR-REL: barred inside its clause"),
                       ("Decision-Log.md", "framework l.80"),
                       ("2-evidence/bofm-cleared-switches.json", "wiki seam.md l.82 says")])
    kept = cite_findings([("Pending-Decisions.md", "the bar at l.75 holds; now also X")],
                         [("Pending-Decisions.md", "the bar at l.75 holds")])
    ok6 = len(c) == 2 and "l.80" in c[0] and "l.75" in c[1] and kept == []
    print(f"  [{'PASS' if ok6 else 'FAIL'}] framework cites: l.NN flagged in live files; other files' lines, IDs and archival files pass ({c})")
    j = json_findings({"good.json": '{"switch": "x \\"quoted\\" y"}',
                       "bad.json": '{"switch": "§4 "A switch" y"}'})
    ok7 = len(j) == 1 and j[0].startswith("bad.json:")
    print(f"  [{'PASS' if ok7 else 'FAIL'}] json: escaped quotes parse; the c2e8323 unescaped-quote shape is flagged ({j})")
    return ok and ok2 and ok3 and ok4 and ok5 and ok6 and ok7


# Consolidation plan v2 step 4 (Stan 2026-12-04, "compounding improvement"): framework rules carry
# stable IDs ({FW-...}, framework_ids.py); a line-number cite goes wrong on every edit. New text in
# atu-method's LIVE files must cite the ID. Old cites stay as dated records (they were written against
# earlier line numbers); archival files are out of scope.
LIVE_CITE_FILES = ("2-evidence/bofm-cleared-switches.json", "5-machinery/rulings-execution.json",
                   "Pending-Decisions.md", "method-pending-decisions.md", "CLAUDE.md", "1-method/")
FW_LINE_CITE = re.compile(r"framework(?:\.md)?\s*(?:l\.|line\s+|:)\s*\d{1,3}\b|(?<![\w./-])l\.\s?\d{2,3}\b")
OTHER_FILE = re.compile(r"[\w-]+\.(?:py|json|tsv|txt)\b|seam_sim|seam\.md|wiki|matrix|canon\b|Open-Work|validator")


def cite_findings(added: list, removed: list = ()) -> list:
    """added / removed: [(path, line)] a change adds / removes. Flags a framework line cite NEW to a
    live file: per file, cites on added lines beyond those on removed lines (a JSON entry rewritten
    with its old cites kept is not new). A bare l.NN counts only when no other file is named in the
    40 characters before it."""
    def cites(pairs):
        got = {}
        for path, line in pairs:
            if not path.startswith(LIVE_CITE_FILES):
                continue
            for m in FW_LINE_CITE.finditer(line):
                if not m.group(0).startswith("framework") and OTHER_FILE.search(line[max(0, m.start() - 40):m.start()]):
                    continue
                key = (path, re.sub(r"\s+", "", m.group(0)))
                got[key] = got.get(key, 0) + 1
        return got
    a, r = cites(added), cites(removed)
    return [f"{p}: '{c}' - cite the rule ID ({{FW-...}}; framework_ids.py --resolve)"
            for (p, c), n in sorted(a.items()) for _ in range(n - r.get((p, c), 0))]


def framework_cites(report: list) -> bool:
    diff = run(["git", "diff", "HEAD", "-U0", "--", *LIVE_CITE_FILES], cwd=REPO)[1]
    added, removed, cur = [], [], None
    for ln in diff.splitlines():
        if ln.startswith("+++ "):
            cur = ln[6:] if ln.startswith("+++ b/") else None
        elif ln.startswith("--- "):
            continue
        elif ln.startswith("+") and cur:
            added.append((cur, ln[1:]))
        elif ln.startswith("-") and cur:
            removed.append((cur, ln[1:]))
    bad = cite_findings(added, removed)
    report.append(f"{'ok  ' if not bad else 'FAIL'} framework cites: {len(added)} added live lines, {len(bad)} new line-number cite(s)")
    report += [f"     {x}" for x in bad]
    return not bad


def decision_ids(report: list) -> bool:
    from decision_paths import decision_file
    bad = id_findings(decision_file(REPO, "method", "pending").read_text(encoding="utf-8"),
                      decision_file(REPO, "method").read_text(encoding="utf-8"))
    report.append(f"{'ok  ' if not bad else 'FAIL'} decision IDs: {len(bad)} reuse, counter or lost-ID problem(s)")
    report += [f"     {x}" for x in bad]
    return not bad


def proposals(report: list) -> bool:
    files = sorted((REPO / "4-process").glob("proposal-*.md"))
    if not files:  # a zero is a claim too: the glob must see the live proposals
        report.append("FAIL proposals: glob found no 4-process/proposal-*.md — the check is blind")
        return False
    from decision_paths import decision_file
    bad = proposal_findings({p.name: p.read_text(encoding="utf-8") for p in files},
                            decision_file(REPO, "method", "pending").read_text(encoding="utf-8"),
                            decision_file(REPO, "method").read_text(encoding="utf-8"))
    report.append(f"{'ok  ' if not bad else 'FAIL'} proposals: {len(files)} checked, {len(bad)} without an open or ruled decision ID")
    report += [f"     {x}" for x in bad]
    return not bad


def checker_audit(report: list) -> bool:
    ok = True
    present = sorted(p.name for p in SCRIPTS.glob("*.py") if CHECKER_NAME.match(p.name))
    for name in present:
        how = CHECKERS.get(name)
        if how is None:
            report.append(f"FAIL checker `{name}` is not registered with a calibration (m25)")
            ok = False
        elif isinstance(how, list):
            code, out = run([PY, str(SCRIPTS / name), *how], cwd=REPO, timeout=600)
            if code != 0:
                report.append(f"FAIL `{name} {' '.join(how)}` exited {code}: {out.strip().splitlines()[-1:]}")
                ok = False
            else:
                report.append(f"ok   `{name}` calibration passes")
        else:
            report.append(f"ok   `{name}` calibrates in-run")
    for name in sorted(set(CHECKERS) - set(present)):
        report.append(f"FAIL registered checker `{name}` no longer exists — update CHECKERS")
        ok = False
    # Guards are checkers too (m25): every tracked hook must carry a self-test.
    hooks_dir = REPO / "5-machinery" / "hooks"
    for hook in sorted(hooks_dir.glob("*.py")) if hooks_dir.is_dir() else []:
        code, out = run([PY, str(hook), "--selftest"], cwd=REPO, timeout=300)
        if code != 0:
            report.append(f"FAIL guard `{hook.name} --selftest` exited {code}: {out.strip().splitlines()[-1:]}")
            ok = False
        else:
            report.append(f"ok   guard `{hook.name}` self-test passes")
    return ok


def pointers(report: list, waivers: dict, write: bool) -> bool:
    with tempfile.TemporaryDirectory() as td:
        out_json = Path(td) / "p.json"
        code, out = run([PY, str(SCRIPTS / "check_broken_pointers.py"), "--json", str(out_json)], cwd=REPO)
        if "MISCALIBRATED" in out or not out_json.exists():
            report.append("FAIL check_broken_pointers.py did not report (miscalibrated or crashed): "
                          + " | ".join(out.strip().splitlines()[-3:]))
            return False
        data = json.loads(out_json.read_text(encoding="utf-8"))
    found = {f"{k}: {v}" for k, vs in data.items() for v in vs}
    if write:
        today = _dt.date.today().isoformat()
        waivers["pointers"] = {f: {"since": today, "why": "pre-existing when the health run was built (m21); fix, then delete the waiver"}
                               for f in sorted(found)}
    on_github = bool(os.environ.get("GITHUB_ACTIONS"))
    local = sorted(f for f in found if is_local_only(f)) if on_github else []
    new, stale = compare(found - set(local), waivers.get("pointers", {}))
    report.append(f"{'ok  ' if not new else 'FAIL'} pointers: {len(found) - len(local)} checked, "
                  f"{len(found) - len(local) - len(new)} known-broken (waived), {len(new)} NEW")
    if local:
        report.append(f"     {len(local)} machine-local pointer(s) not checkable on GitHub (private/, ~/, untracked) — "
                      "checked on Stan's machine instead")
    report += [f"     NEW  {x}" for x in new]
    report += [f"     fixed — remove waiver: {x}" for x in stale if not (on_github and is_local_only(x))]
    return not new


def framework_integrity(report: list, waivers: dict, write: bool) -> bool:
    """Stan 2026-12-11 (hooks over rule sentences): framework.md cites only rulings that have a row, cites no
    withdrawn ruling as live, and attributes to Stan only words that are in a row or record. Machine-local: it
    reads the wiki's and readers-bofm's Decision-Logs, so it skips on GitHub."""
    with tempfile.TemporaryDirectory() as td:
        out_json = Path(td) / "fi.json"
        code, out = run([PY, str(SCRIPTS / "check_framework_integrity.py"), "--json", str(out_json)], cwd=REPO)
        if "SKIP" in out:
            report.append("skip framework integrity: Decision-Logs of the sibling repos are not here (machine-local check)")
            return True
        if "MISCALIBRATED" in out or not out_json.exists():
            report.append("FAIL check_framework_integrity.py did not report: " + " | ".join(out.strip().splitlines()[-2:]))
            return False
        found = set(json.loads(out_json.read_text(encoding="utf-8")))
    if write:
        today = _dt.date.today().isoformat()
        waivers["framework_integrity"] = {f: {"since": today, "why": "found when the check was built (2026-12-11); fixed by the tightened framework merge or ruled a false positive"}
                                          for f in sorted(found)}
    new, stale = compare_fi(found, waivers.get("framework_integrity", {}))
    report.append(f"{'ok  ' if not new else 'FAIL'} framework integrity: {len(found)} finding(s), {len(found) - len(new)} waived, {len(new)} NEW")
    report += [f"     NEW  {x}" for x in new]
    report += [f"     fixed - remove waiver: {x}" for x in stale]
    return not new


def sites(report: list) -> bool:
    ok = True
    for repo, domain in SITES:
        code, out = run([PY, str(SCRIPTS / "verify_pages_site.py"), str(REPOS / repo), domain, "--hash-limit", "1"],
                        timeout=1800)
        tail = [l for l in out.splitlines() if l.startswith(("calibration", "MUST", "RESULT", "   "))][-6:]
        report.append(f"{'ok  ' if code == 0 else 'FAIL'} site {domain}: " + (tail[-1] if tail else out[-200:]))
        if code != 0:
            report += [f"     {l}" for l in tail[:-1]]
            ok = False
    return ok


def bofm_validators(report: list, waivers: dict, write: bool) -> bool:
    bofm = REPOS / "readers-bofm"
    code, out = run([PY, "5-machinery/validators/run_all.py", "--baseline-check"], cwd=bofm, timeout=3000)
    if "PARSE-FAIL" in out or "Traceback" in out:
        failing = re.findall(r"(validate_\S+\.py)\s+PARSE-FAIL", out)
        report.append(f"FAIL bofm validators could not run (environment): {len(failing)} PARSE-FAIL, e.g. "
                      + ", ".join(failing[:3]))
        # run_all.py swallows each validator's error, so re-run the first one
        # alone and show WHY — otherwise the email says "broken" and nothing else.
        if failing:
            hit = next(iter(sorted((bofm / "5-machinery" / "validators").rglob(failing[0]))), None)
            if hit:
                _, err = run([PY, str(hit)], cwd=bofm, timeout=300)
                report += [f"     {l}" for l in err.strip().splitlines()[-4:]]
        return False
    regs = {n: int(cur) for n, base, cur in REGRESSION_RE.findall(out)}
    if write:
        today = _dt.date.today().isoformat()
        waivers["bofm_validators"] = {n: {"max": c, "since": today,
                                          "why": "known regression above the 2026-05-29 baseline; Decision-Log m2 (set-diff first, never --update-baseline)"}
                                      for n, c in regs.items()}
    w = waivers.get("bofm_validators", {})
    new = [f"{n}: {c} (waived max {w[n]['max']})" if n in w else f"{n}: {c} (not waived)"
           for n, c in regs.items() if n not in w or c > w[n]["max"]]
    report.append(f"{'ok  ' if not new else 'FAIL'} bofm validators: {len(regs)} known regression(s), {len(new)} NEW or worse")
    report += [f"     NEW  {x}" for x in new]
    # Show WHAT regressed, not just how many — re-run each new one alone.
    for x in new[:3]:
        name = x.split(":")[0]
        hit = next(iter(sorted((bofm / "5-machinery" / "validators").rglob(name))), None)
        if hit:
            _, detail = run([PY, str(hit)], cwd=bofm, timeout=300)
            keep = [l for l in detail.splitlines() if l.strip()][-8:]
            report += [f"       {l.strip()[:160]}" for l in keep]
    report += [f"     cleared — remove waiver: {n}" for n in w if n not in regs]
    return not new


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--sites", action="store_true")
    ap.add_argument("--bofm-validators", action="store_true")
    ap.add_argument("--write-waivers", action="store_true")
    a = ap.parse_args()

    print("health_ci calibration")
    if not calibrate():
        print("MISCALIBRATED — refusing to report")
        return 1
    if a.calibrate:
        return 0

    waivers = load_waivers()
    report, ok = [], True
    ok &= checker_audit(report)
    ok &= pointers(report, waivers, a.write_waivers)
    ok &= proposals(report)
    ok &= decision_ids(report)
    ok &= framework_cites(report)
    ok &= framework_integrity(report, waivers, a.write_waivers)
    ok &= json_valid(report)
    if a.sites:
        ok &= sites(report)
    if a.bofm_validators:
        ok &= bofm_validators(report, waivers, a.write_waivers)

    if a.write_waivers:
        WAIVERS.write_text(json.dumps(waivers, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        report.append(f"wrote {WAIVERS.relative_to(REPO).as_posix()} — review and commit it by hand")

    head = "## Health run — " + ("PASS" if ok else "FAIL: something NEW broke")
    text = head + "\n\n```\n" + "\n".join(report) + "\n```\n"
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
