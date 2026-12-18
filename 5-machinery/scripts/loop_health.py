#!/usr/bin/env python3
"""Loop health — mechanical staleness checks across the maturation loops.

This is the automation half of the audit tier. The tier as first written was a
note asking a future session to remember to run something, which is the exact
failure that lost the memory namespace: the tool existed, no cadence ran it. A
hook runs this; nobody has to remember.

Every check answers "is a loop still turning?" with a date or a count, never an
opinion. Meant to be quick enough to fire at SessionStart without being felt,
though it now shells out to check_broken_pointers.py, build_log.py and git.

Sections, in run order (main()):
  environment, hook wiring, dormancy, full-audit due, retraction -> promotion,
  validator baselines, gold yardstick age, evidence pins (m20), file-back
  (2-evidence/), private/ tracking, deferred queue, current-tasks board,
  log (derived), lessons <- capture, lessons -> promotion, pointer integrity.
  Only check_hooks, check_evidence_pins and check_retraction_logs (frozen-repo
  test) assert their own poles so far.

WRITES: touches `.loop-health-last-run` (the dormancy stamp) and regenerates
`4-process/log.md` via build_log.py on every run.

Exit code is always 0: this reports, it does not block. Blocking belongs to
pre-commit gates, which sit next to the corpus they protect.

    python 5-machinery/scripts/loop_health.py            # human-readable
    python 5-machinery/scripts/loop_health.py --brief    # one screen, for a hook
"""

import argparse
import json
import datetime as _dt
import os
import re
import subprocess
import sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def _find_repo_root():
    """Repo root by MARKER, not by counting parents.

    Counting encodes this file's depth in the tree, so moving the file silently
    breaks it and no text-based check notices. Anchoring on .git survives any
    move. Added 2026-08-10 after a reorg broke three different counted idioms.
    """
    from pathlib import Path as _P
    _here = _P(__file__).resolve()
    for _p in _here.parents:
        if (_p / ".git").exists():
            return _p
    return _here.parent


REPO = _find_repo_root()
SIBLINGS = ["readers-bofm", "readers-gnt", "readers-tanakh", "readers-lxx",
            "readers-vulgate", "readers-gnt-morph", "rev-reader"]

STALE_LOG_DAYS = 30
STALE_YARDSTICK_DAYS = 45


def _git(repo: Path, *args) -> str:
    try:
        # encoding must be explicit: commit messages here carry §, em-dashes and
        # Greek, and Windows' default cp1252 decode raises on them.
        return subprocess.run(["git", *args], cwd=repo, capture_output=True,
                              text=True, encoding="utf-8", errors="replace",
                              timeout=20).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def check_environment() -> list:
    """Is the machine able to run the other checks at all?

    Added 2026-11-30 after a fresh OS install (2026-08-16) broke five things
    silently: git off PATH (so every _git() call returned "" and several checks
    below printed 'unknown' / 'never' as if those were findings), the
    readers-bofm and readers-gnt private/ junctions into Dropbox replaced by
    empty folders, `python3` resolving to the Microsoft Store stub, the
    atu_method package uninstalled, and no stanza models. A check that cannot
    run must say so, not report an empty answer.
    """
    import shutil
    out = []
    if shutil.which("git") is None:
        out.append(("FAIL", "git is not on PATH — every git-derived result below "
                            "(dates, ages, 'never committed') is MEANINGLESS"))
    for name in ("readers-bofm", "readers-gnt"):
        p = REPO.parent / name / "private"
        if p.exists() and not any(p.iterdir()):
            out.append(("FAIL", f"{name}/private/ is empty — the Dropbox junction is "
                                f"missing (recreate per readers-gnt/4-process/03-architecture.md)"))
    try:
        import importlib.util
        if importlib.util.find_spec("atu_method") is None:
            out.append(("WARN", "atu_method not importable — reader-repo *_ud.py "
                                "validators will PARSE-FAIL (pip install -e atu-method)"))
    except Exception:
        pass
    if not out:
        out.append(("ok", "git on PATH, private/ junctions populated, atu_method importable"))
    return out


_UTILS = {"tail", "grep", "sleep", "cat", "head", "cut", "awk", "sed", "tee", "wc", "sort", "uniq", "xargs"}   # never bash/sh: a detached job runs under one


def stray_processes(procs: list, now: float, min_age: float = 3600.0) -> tuple:
    """Split orphaned processes into (stop, report).

    Orphaned: the parent is gone, or the parent's PID was reused by a process
    started after the child. Older than `min_age` seconds. Shell utilities
    (tail, grep, sleep, ...; both halves of a `tail -f | grep` watch) are stopped:
    with their session gone, nothing reads them. Python is reported, never
    stopped, because a long job can look the same.
    Each proc: {"pid", "ppid", "start" (epoch s), "name", "cmd"}."""
    by_pid = {p["pid"]: p for p in procs}
    stop, report = [], []
    for p in procs:
        parent = by_pid.get(p["ppid"])
        orphan = parent is None or parent["start"] > p["start"]
        if not orphan or now - p["start"] < min_age:
            continue
        name = p["name"].lower().removesuffix(".exe")
        if name in _UTILS:
            stop.append(p)
        elif name in ("python", "py", "pythonw"):
            report.append(p)
    return stop, report


def _calibrate_strays() -> None:
    now = 100000.0
    procs = [
        {"pid": 1, "ppid": 999, "start": 1000.0, "name": "tail.exe", "cmd": "tail -f old.log"},      # orphan, old: stop
        {"pid": 2, "ppid": 999, "start": 1000.0, "name": "grep.exe", "cmd": "grep x"},               # its pipe partner: stop
        {"pid": 3, "ppid": 10, "start": 1000.0, "name": "tail.exe", "cmd": "tail -f live.log"},      # parent alive: keep
        {"pid": 10, "ppid": 0, "start": 500.0, "name": "bash.exe", "cmd": "bash"},
        {"pid": 4, "ppid": 999, "start": now - 60, "name": "grep.exe", "cmd": "grep y"},             # young orphan: keep
        {"pid": 5, "ppid": 11, "start": 1000.0, "name": "sleep.exe", "cmd": "sleep 9"},              # parent PID reused: stop
        {"pid": 11, "ppid": 0, "start": 5000.0, "name": "notepad.exe", "cmd": "notepad"},
        {"pid": 6, "ppid": 999, "start": 1000.0, "name": "python.exe", "cmd": "python job.py"},      # report only
        {"pid": 7, "ppid": 999, "start": 1000.0, "name": "Code.exe", "cmd": "code"},                 # not ours: ignore
        {"pid": 8, "ppid": 999, "start": 1000.0, "name": "bash.exe", "cmd": "bash -c publish"},       # orphaned bash: never stopped
    ]
    stop, report = stray_processes(procs, now)
    assert sorted(p["pid"] for p in stop) == [1, 2, 5], f"must-find the orphaned watch halves, got {[p['pid'] for p in stop]}"
    assert [p["pid"] for p in report] == [6], f"python is reported, not stopped, got {[p['pid'] for p in report]}"


def _process_list() -> list:
    """Windows process list via CIM: pid, parent, start (epoch s), name, command line."""
    ps = ("Get-CimInstance Win32_Process | ForEach-Object { [pscustomobject]@{pid=$_.ProcessId; ppid=$_.ParentProcessId; "
          "start=if ($_.CreationDate) { [double](([DateTimeOffset]$_.CreationDate).ToUnixTimeSeconds()) } else { 0 }; "
          "name=$_.Name; cmd=$_.CommandLine } } | ConvertTo-Json -Compress")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True,
                         encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=60).stdout
    rows = json.loads(out or "[]")
    return [dict(r, cmd=r.get("cmd") or "") for r in (rows if isinstance(rows, list) else [rows])]


def check_stray_processes() -> list:
    """Stan 2026-12-18 (readers-bofm session): "someone has to take ownership for
    this; if you can't figure out what is going on, it gets stopped". Found that
    day: 18 tail.exe + 18 grep.exe output watches from 2026-12-11 to 12-17, their
    sessions long gone; two sessions each left the last one for the other, and
    one session cleared the grep halves but missed the tail halves. This check
    stops orphaned shell utilities older than an hour and reports orphaned python."""
    import time
    if os.name != "nt":
        return [("ok", "process sweep runs on Windows only")]
    _calibrate_strays()
    stop, report = stray_processes(_process_list(), time.time())
    out, stopped = [], []
    for p in stop:
        try:
            os.kill(p["pid"], 9)
            stopped.append(f"{p['pid']} {p['name']} ({p['cmd'][:60]})")
        except OSError as e:
            out.append(("WARN", f"could not stop orphaned {p['name']} {p['pid']}: {e}"))
    if stopped:
        out.append(("WARN", f"stopped {len(stopped)} orphaned shell process(es) over an hour old: " + "; ".join(stopped)))
    if report:
        out.append(("FAIL", "orphaned python over an hour old - find its owner or stop it: "
                            + "; ".join(f"{p['pid']} ({p['cmd'][:90]})" for p in report)))
    return out or [("ok", "no orphaned watch or shell processes")]


def reviews_overdue(reviews: list, today: str) -> list:
    """Reviews whose due date has passed with no 'held' record."""
    return [r for r in reviews if r.get("due") and r["due"] <= today and not r.get("held")]


def check_reviews_due() -> list:
    """Dated reviews promised in the record (2-evidence/reviews-due.json). m147 set a
    one-week review for 2026-12-13; nothing fired on that date and it was missed
    until 2026-12-18. A date in prose is not a trigger; this is."""
    cal = [{"id": "a", "due": "2026-01-01", "held": None}, {"id": "b", "due": "2026-01-01", "held": "x"},
           {"id": "c", "due": "2099-01-01", "held": None}]
    assert [r["id"] for r in reviews_overdue(cal, "2026-06-01")] == ["a"], "calibration: only the unheld past review"
    path = REPO / "2-evidence" / "reviews-due.json"
    if not path.exists():
        return [("WARN", "2-evidence/reviews-due.json missing - dated reviews are not tracked")]
    reviews = json.loads(path.read_text(encoding="utf-8")).get("reviews", [])
    today = _dt.date.today().isoformat()
    late = reviews_overdue(reviews, today)
    if late:
        return [("FAIL", "review overdue: " + "; ".join(f"{r['id']} (due {r['due']}): {r['what']}" for r in late))]
    nxt = sorted((r for r in reviews if not r.get("held")), key=lambda r: r["due"])
    return [("ok", f"no review overdue" + (f"; next {nxt[0]['id']} on {nxt[0]['due']}" if nxt else ""))]


def check_owed_register() -> list:
    """The owed register (atu-nlp-wiki dropped-work audit fix 2, 2026-12-18): probe-backed rows that are not done,
    and how many owed rows name no owner. Regenerates 2-evidence/owed-register.{md,json}."""
    import importlib.util, datetime as _d
    spec = importlib.util.spec_from_file_location("owed_register", REPO / "5-machinery" / "scripts" / "owed_register.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.main.__globals__["print"] = lambda *a, **k: None   # quiet: loop_health prints its own rows
    m.main()
    rows = m.build(_d.date.today().isoformat())
    s, late = m.split(rows), _d.date.today().isoformat() > m.OWNER_GRACE_UNTIL
    out = [("WARN", f"owed register probes: {len(s['not_done'])} not done, {len(s['by_hand'])} closed by hand (2-evidence/owed-register.md)")]
    if s["done"]:
        out.append(("WARN", f"probe reads done but the class is still open - read it, then close it: {', '.join(s['done'])}"))
    if s["no_spec"]:
        out.append(("FAIL" if late else "WARN", f"owed classes with no probe spec in 5-machinery/owed-probes.json: {', '.join(s['no_spec'])}"))
    broken = [r["id"] for r in rows if "probe" in r and ("INPUT INCOMPLETE" in r["probe"]["evidence"] or r["probe"]["evidence"].startswith("probe failed"))]
    if broken:
        out.append(("WARN", f"probes that cannot read their input: {', '.join(broken)}"))
    bare = [r["id"] for r in rows if r["owner"] == "unassigned" and not r["parked"]]
    if bare:
        out.append(("FAIL" if late else "WARN", f"{len(bare)} of {len(rows)} owed rows name no owner and no dated park reason"
                    f"{'' if late else ' (FAIL from ' + m.OWNER_GRACE_UNTIL + ')'}: {', '.join(bare[:8])}"))
    return out or [("ok", "every probed owed row is done and every row has an owner")]


_HOOK_PATH_RE = re.compile(
    r"(?<![\w./-])((?:data|5-machinery|validators|scripts|books|1-method)/[\w./()|\\-]*)")


def _hook_path_problems(text: str, repo: Path) -> list:
    """Paths a hook gates or runs that do not exist. Comment and echo lines are
    prose, not wiring. A regex like `data/text-files/v4/(grk|eng-kjv)/` is cut
    at its first metacharacter and the literal prefix must exist."""
    missing = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("echo"):
            continue
        for m in _HOOK_PATH_RE.finditer(s):
            lit = re.split(r"[(|\\*+?\[\]^$]", m.group(1))[0]
            if lit.count("/") < 1 or lit.endswith("."):
                continue
            if not (repo / lit).exists():
                missing.append(lit)
    return sorted(set(missing))


def check_hooks() -> list:
    """Do installed safeguards still fire? Added 2026-11-30 (atu-method m17)
    after three were found dead by hand the same day: readers-gnt's pre-commit
    gated a `v4/` tier deleted six months earlier (11 corpus commits ungated);
    readers-bofm's hooks called `python3`, the Microsoft Store stub on this
    machine; and the user-level resume hook reads a section that moved out of
    the file it reads. An installed hook that matches nothing looks exactly like
    a hook with nothing to report."""
    import shutil
    # Both poles, asserted before reporting: a dead path MUST be caught, a live
    # one MUST NOT.
    pole_bad = _hook_path_problems('X=$(git diff | grep -E "^data/zz-nonexistent/")', REPO)
    pole_good = _hook_path_problems("py -3 5-machinery/scripts/loop_health.py", REPO)
    if pole_bad != ["data/zz-nonexistent/"] or pole_good:
        return [("FAIL", f"hook-wiring check MISCALIBRATED (bad={pole_bad}, good={pole_good}) — not reporting")]
    out = []
    py3 = shutil.which("python3") or ""
    py3_stub = "WindowsApps" in py3
    for name in SIBLINGS:
        repo = REPO.parent / name
        hooks_dir = repo / ".git" / "hooks"
        if not hooks_dir.is_dir():
            continue
        for hook in sorted(hooks_dir.iterdir()):
            if hook.suffix == ".sample" or not hook.is_file():
                continue
            text = hook.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
            tracked = next((repo / d / hook.name for d in ("5-machinery/validators/hooks", "validators/hooks")
                            if (repo / d / hook.name).exists()), None)
            problems = []
            if tracked is None:
                problems.append("no tracked copy in the repo")
            elif tracked.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") != text:
                problems.append(f"installed copy differs from {tracked.relative_to(repo).as_posix()}")
            gone = _hook_path_problems(text, repo)
            if gone:
                problems.append("gates/runs paths that do not exist: " + ", ".join(gone))
            if py3_stub and re.search(r"(?m)^[^#]*\bpython3\b", text):
                problems.append("calls `python3`, which is the Microsoft Store stub here")
            if problems:
                out.append(("FAIL", f"{name} {hook.name}: " + "; ".join(problems)))
            else:
                out.append(("ok", f"{name} {hook.name}: wired (tracked == installed, every gated path exists)"))
    # User-level resume hook: verified by SIDE EFFECT, not by reading its source —
    # run it with a family payload and require that it actually emits the
    # standing defaults (meta-wiki #77: "an unverified hook is prose wearing a
    # mechanism's name"). It silently emitted nothing 2026-06-28..2026-11-30.
    inj = Path.home() / ".claude" / "hooks" / "inject_standing_defaults.py"
    if inj.exists():
        import json as _json
        try:
            r = subprocess.run([sys.executable, str(inj)], input=_json.dumps({"cwd": str(REPO)}),
                               capture_output=True, text=True, encoding="utf-8", timeout=20)
            ctx = _json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"] if r.stdout.strip() else ""
        except Exception as e:
            ctx = ""
        if "STANDING BEHAVIORAL DEFAULTS" in ctx:
            out.append(("ok", "inject_standing_defaults.py: fired with a family payload and emitted the standing defaults"))
        else:
            out.append(("FAIL", "inject_standing_defaults.py ran but emitted no standing defaults — "
                                "the resume hook injects nothing"))
    return out or [("ok", "no installed hooks found")]


_PIN_RE = re.compile(r"\*\*Measured at:\*\*\s*`?(readers-[\w-]+|atu-method)@([0-9a-f]{7,40})`?(?:\s*—\s*`?([\w./-]+)`?)?")


# m42 (2026-11-30): deployed folders renamed by stage number + role. A pin keeps the
# name it was measured under (m42 guard 2); drift follows the folder to its successor,
# and a pure rename (git R100) is not drift. Keyed by repo: readers-tanakh's own
# data/text-files/v2/ is NOT renamed and must not be redirected.
_RENAMED = {
    ("readers-bofm", "data/text-files/v2"): "data/text-files/v5-published",
    ("readers-bofm", "data/text-files/v2-adjudicated"): "data/text-files/v4-editorial",
    ("readers-bofm", "data/text-files/v1-clause"): "data/text-files/v1-clauses",
}


def _pin_drift(repo: Path, sha: str, scope: str) -> str | None:
    """'N files changed since <sha>' under scope, or None if the sha is unknown.
    Follows an m42 folder rename; pure renames are not counted as change."""
    if not _git(repo, "rev-parse", "--verify", "--quiet", sha + "^{commit}"):
        return None
    scopes = [scope]
    succ = _RENAMED.get((Path(repo).name, scope.rstrip("/")))
    if succ:
        scopes.append(succ)
    status = _git(repo, "diff", "-M", "--name-status", f"{sha}..HEAD", "--", *scopes)
    changed = [ln for ln in status.splitlines() if ln.strip() and not ln.startswith("R100")]
    return str(len(changed))


def check_evidence_pins() -> list:
    """Decision m20 (2026-11-30): a measurement records the corpus commit it was
    taken on — `**Measured at:** readers-bofm@<sha> — data/text-files/v2` — and
    staleness is reported as files changed since, not file age. In an active
    corpus the number is never zero; it says how far a figure has drifted."""
    # Calibrate both poles on this repo: HEAD has drifted by 0; the first commit by >0.
    head = _git(REPO, "rev-parse", "--short", "HEAD")
    first = _git(REPO, "rev-list", "--max-parents=0", "HEAD").splitlines()[-1:]
    if not head or not first or _pin_drift(REPO, head, ".") != "0" or _pin_drift(REPO, first[0], ".") in (None, "0"):
        return [("FAIL", "evidence-pin check MISCALIBRATED (HEAD must show 0 drift, the root commit >0) — not reporting")]
    out = []
    for root in [REPO] + [REPO.parent / s for s in SIBLINGS]:
        ev = root / "2-evidence"
        if not ev.is_dir():
            continue
        for f in sorted(ev.glob("*.md")):
            for m in _PIN_RE.finditer(f.read_text(encoding="utf-8", errors="replace")):
                repo_name, sha, scope = m.group(1), m.group(2), m.group(3) or "."
                drift = _pin_drift(REPO.parent / repo_name, sha, scope)
                where = f"{root.name}/2-evidence/{f.name}"
                if drift is None:
                    out.append(("WARN", f"{where}: pinned to {repo_name}@{sha}, which that repo does not have"))
                else:
                    out.append(("ok" if drift == "0" else "WARN",
                                f"{where}: measured at {repo_name}@{sha[:9]}; {drift} file(s) under {scope} changed since"))
    return out or [("WARN", "no pinned measurements yet (m20: add **Measured at:** repo@sha — scope)")]


def _days_since(stamp: str) -> int | None:
    try:
        d = _dt.date.fromisoformat(stamp[:10])
    except ValueError:
        return None
    return (_dt.date.today() - d).days


_FROZEN_RE = re.compile(r"^\*\*STATUS: FROZEN\b", re.M)


def _frozen(claude_md_text: str) -> bool:
    """A repo Stan froze as deployed (atu-method m59, 2026-12-01: readers-lxx,
    readers-vulgate) does no new work, so a missing retraction log there is
    not a gap. The marker is the status line its CLAUDE.md opens with."""
    return bool(_FROZEN_RE.search(claude_md_text))


def check_retraction_logs() -> list:
    # Both poles, asserted before reporting: the m59 status line MUST read as
    # frozen; a line that merely mentions freezing MUST NOT.
    pole_bad = _frozen("**STATUS: FROZEN as deployed** (Stan, 2026-12-01, atu-method m59)")
    pole_good = _frozen("**STATUS:** live. Unfreezing LXX is a new decision; nothing is FROZEN here.")
    if not pole_bad or pole_good:
        return [("FAIL", f"frozen-repo test MISCALIBRATED (frozen={pole_bad}, live={pole_good}) — not reporting")]
    out = []
    for name in SIBLINGS:
        repo = REPO.parent / name
        if not repo.exists():
            continue
        cm = repo / "CLAUDE.md"
        if cm.exists() and _frozen(cm.read_text(encoding="utf-8", errors="replace")):
            out.append(("ok", f"{name}: frozen as deployed (m59) — no retraction log expected"))
            continue
        # The log's home keeps moving as repos reorganize: repo root originally,
        # docs/ on 2026-08-07 morning, 2-evidence/ by that afternoon. Hardcoding
        # locations produced a false "missing log" within hours, and a checker
        # that cries wolf gets ignored — the exact failure this script exists to
        # prevent. Search shallowly instead.
        log = next((p for p in sorted(repo.glob("*/retraction-log.md"))
                    if "_archive" not in p.parts and ".git" not in p.parts),
                   None)
        if (repo / "retraction-log.md").exists():
            log = repo / "retraction-log.md"
        if log is None:
            out.append(("WARN", f"{name}: no retraction-log.md"))
            continue
        text = log.read_text(encoding="utf-8", errors="replace")
        entries = len(re.findall(r"^### \d{4}-", text, re.M))
        promos = len(re.findall(r"^## .*DISCIPLINE PROMOTED", text, re.M))
        last = _git(repo, "log", "-1", "--format=%ad", "--date=short", "--",
                    str(log.relative_to(repo)).replace(os.sep, "/"))
        age = _days_since(last) if last else None
        flag = "WARN" if (age is not None and age > STALE_LOG_DAYS) else "ok"
        out.append((flag, f"{name}: {entries} entries, {promos} promotions, "
                          f"last touched {last or 'unknown'}"
                          + (f" ({age}d ago)" if age is not None else "")))
    total_promos = sum(int(re.search(r"(\d+) promotions", m[1]).group(1))
                       for m in out if "promotions" in m[1])
    if total_promos == 0 and any("entries" in m[1] for m in out):
        out.append(("FAIL", "retraction->promotion loop has NEVER fired: "
                            "entries accumulate, zero promotions corpus-wide"))
    return out


def check_baselines() -> list:
    # Both homes: the 2026-08-08..10 reorg moved validators/ to
    # 5-machinery/validators/. Looking only at the old path made this section
    # print NOTHING for every repo — a silent zero that read as "nothing to
    # report" for ~110 days. A repo with validators but no baseline is now said.
    out = []
    for name in SIBLINGS:
        repo = REPO.parent / name
        rel = next((r for r in ("5-machinery/validators/.baseline.json",
                                "validators/.baseline.json")
                    if (repo / r).exists()), None)
        if rel is None:
            if (repo / "5-machinery" / "validators").is_dir() or (repo / "validators").is_dir():
                out.append(("WARN", f"{name}: validators exist but no .baseline.json"))
            continue
        b_date = _git(repo, "log", "-1", "--format=%ad", "--date=short", "--", rel)
        c_date = _git(repo, "log", "-1", "--format=%ad", "--date=short", "--",
                      "data/")
        if b_date and c_date and b_date < c_date:
            out.append(("FAIL", f"{name}: baseline {b_date} predates newest "
                                f"corpus/parse commit {c_date} — the gate has "
                                f"stopped controlling; counts drift is "
                                f"accumulated intentional change, not decay"))
        elif b_date:
            out.append(("ok", f"{name}: baseline {b_date} current"))
    return out


def check_yardstick() -> list:
    hits = list((REPO.parent).glob("readers-*/private/substrate/**/"
                                   "*gold-yardstick*.json"))
    if not hits:
        return [("WARN", "no gold yardstick found — no outcome instrument")]
    out = []
    for h in hits:
        age = (_dt.date.today()
               - _dt.date.fromtimestamp(os.path.getmtime(h))).days
        flag = "WARN" if age > STALE_YARDSTICK_DAYS else "ok"
        repo_name = next((p for p in h.parts if p.startswith("readers-")), h.name)
        out.append((flag, f"{repo_name}: yardstick last "
                          f"modified {age}d ago"))
    return out


def check_fileback() -> list:
    # Standing default #5(c) files a cross-corpus answer to 2-evidence/ in the
    # same turn it is produced. The pre-2026-08-07 destination was
    # docs/synthesis/, which the reorg removed; checking that path reported
    # "never executed" against a loop that had in fact fired four times.
    ev = REPO / "2-evidence"
    if not ev.exists():
        return [("FAIL", "2-evidence/ does not exist — file-back has no destination")]
    pages = sorted(ev.glob("*.md"))
    if not pages:
        return [("WARN", "2-evidence/ is empty — standing default #5(c) "
                         "file-back has never executed")]
    # "Newest" is the SMALLEST age. Taking max() reported the oldest file and
    # made a loop that fired today look 9999 days stale. Uncommitted pages have
    # no git date; they are newer than anything committed, so treat them as 0.
    ages = []
    for p in pages:
        d = _days_since(_git(REPO, "log", "-1", "--format=%ad", "--date=short",
                             "--", str(p.relative_to(REPO))))
        ages.append(0 if d is None else d)
    newest = min(ages)
    return [("WARN" if newest > 30 else "ok",
             f"2-evidence/: {len(pages)} filed, newest {newest}d ago")]


def check_cleared_vs_shipped() -> list:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import cleared_vs_shipped
    return cleared_vs_shipped.check()


def check_rulings_execution() -> list:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rulings_execution
    return rulings_execution.check()


WIKI = REPO.parent.parent / "work" / "atu-nlp-wiki"
BOFM = REPO.parent / "readers-bofm"
TRIAGE = REPO / "5-machinery" / "sibling-rulings-triage.tsv"
# Stan 2026-12-06 (wiki session): "Rulings/decisions can come within wiki, method, and reader; you all need to be in
# sync on this". Every wiki w-ruling and readers-bofm a-ruling is cited in atu-method's carried text, or triaged in
# TRIAGE (no-bearing / owed + host). atu-nlp-wiki a0d99b0 (c) and 2e34aa1 (1).


def _sibling_findings(logs: dict, carried: str, triage: dict) -> list:
    """logs: letter -> Decision-Log text. Returns (level, message) rows."""
    out, owed = [], []
    for letter, text in logs.items():
        for n in sorted({int(x) for x in re.findall(rf"^\| \*\*{letter}(\d+)\*\* \|", text, re.M)}):
            i = f"{letter}{n}"
            cited = re.search(rf"\b{i}\b", carried)
            if cited and i in triage:
                out.append(("WARN", f"{i} is now cited; delete its triage row"))
            elif not cited and i not in triage:
                out.append(("WARN", f"{i} is neither cited in atu-method nor triaged in {TRIAGE.name}"))
            elif not cited and triage[i] == "owed":
                owed.append(i)
    if owed:
        out.append(("WARN", f"sibling rulings owed to the canon: {', '.join(owed)}"))
    return out


def _rulings_md_missing(logs: dict, rulings_md: str) -> list:
    return [f"{l}{n}" for l, text in logs.items()
            for n in sorted({int(x) for x in re.findall(rf"^\| \*\*{l}(\d+)\*\* \|", text, re.M)})
            if not re.search(rf"\b{l}{n}\b", rulings_md)]


def check_sibling_carry() -> list:
    """Calibrated before reporting: an uncited untriaged ruling, a cited ruling still triaged and an owed one must
    each be flagged; a cited untriaged and a no-bearing one must not. Rulings.md must hold every logged ID."""
    cal = _sibling_findings({"w": "| **w1** | x |\n| **w2** | y |\n| **w3** | z |\n",
                             "a": "| **a1** | x |\n| **a2** | y |\n"},
                            "carries w1 and w2", {"w2": "no-bearing", "a1": "owed", "a2": "no-bearing"})
    want = [("WARN", "w2 is now cited; delete its triage row"),
            ("WARN", f"w3 is neither cited in atu-method nor triaged in {TRIAGE.name}"),
            ("WARN", "sibling rulings owed to the canon: a1")]
    if cal != want or _rulings_md_missing({"m": "| **m1** | x |\n| **m2** | y |\n"}, "| m1 |") != ["m2"]:
        return [("FAIL", "sibling-carry check failed its calibration; not reporting")]
    from decision_paths import decision_file
    paths = {"w": decision_file(WIKI, "wiki"), "a": decision_file(BOFM, "bofm"), "m": decision_file(REPO, "method")}
    if not all(p.exists() for p in paths.values()):
        return [("WARN", "a sibling Decision-Log is missing: " + ", ".join(str(p) for p in paths.values() if not p.exists()))]
    logs = {k: p.read_text(encoding="utf-8") for k, p in paths.items()}
    carried = "".join((REPO / x).read_text(encoding="utf-8") for x in
                      ("1-method/framework.md", decision_file(REPO, "method").name, "4-process/log.md", "2-evidence/bofm-cleared-switches.json"))
    triage = {}
    if TRIAGE.exists():
        for line in TRIAGE.read_text(encoding="utf-8").splitlines()[1:]:
            c = line.split("\t")
            if len(c) >= 2:
                triage[c[0]] = c[1]
    rows = _sibling_findings({"w": logs["w"], "a": logs["a"]}, carried, triage)
    miss = _rulings_md_missing(logs, (REPO / "Rulings.md").read_text(encoding="utf-8"))
    if miss:
        rows.append(("WARN", f"Rulings.md lacks {len(miss)} logged ID(s): {', '.join(miss[:12])}"
                             f"{' …' if len(miss) > 12 else ''} - run 5-machinery/scripts/rulings_list.py"))
    return rows or [("ok", "every wiki and readers-bofm ruling is cited or triaged; Rulings.md is current")]


def check_queue() -> list:
    q = REPO / "memories" / "operational" / "_deferred_queue.md"
    if not q.exists():
        return [("WARN", "no _deferred_queue.md")]
    age = _days_since(_git(REPO, "log", "-1", "--format=%ad", "--date=short",
                           "--", str(q.relative_to(REPO))))
    return [("WARN" if (age or 0) > 30 else "ok",
             f"deferred queue last updated {age}d ago" if age is not None
             else "deferred queue age unknown")]


STAMP = REPO / ".loop-health-last-run"
AUDIT_STAMP = REPO / ".loop-audit-last-full"

# A "move" is one commit in any tracked repo. The full hostile audit comes due on
# whichever arrives first: MOVES_DUE accumulated changes, or DAYS_DUE elapsed.
MOVES_DUE = 20
DAYS_DUE = 7


def check_audit_due() -> list:
    """Move-count trigger for the full audit (Stan's call, 2026-08-07).

    Chosen 2026-08-07 over an out-of-session scheduler (m21 later added a weekly
    GitHub run, health_ci.py, for the checks that can run off this machine). A scheduled task firing into
    genuine dormancy produces reports nobody reads until someone returns — at
    which point check_dormancy() surfaces the gap anyway. The scheduler buys an
    earlier timestamp, not earlier action. Counting moves instead fires in
    proportion to accumulated risk, needs no system-state change outside git,
    and is inspectable.

    The known limit, stated rather than hidden: like any activity trigger this
    cannot fire during silence. check_dormancy() is the other half of the pair.
    """
    since = None
    if AUDIT_STAMP.exists():
        since = _dt.datetime.fromtimestamp(AUDIT_STAMP.stat().st_mtime)
    moves, per_repo = 0, []
    for name in ["atu-method"] + SIBLINGS:
        repo = REPO.parent / name if name != "atu-method" else REPO
        if not repo.exists():
            continue
        args = ["log", "--oneline"]
        if since:
            args += [f"--since={since:%Y-%m-%dT%H:%M:%S}"]
        else:
            args += ["-30"]
        n = len([l for l in _git(repo, *args).splitlines() if l.strip()])
        if n:
            per_repo.append(f"{name} {n}")
            moves += n
    days = (_dt.datetime.now() - since).days if since else None
    due = moves >= MOVES_DUE or (days is not None and days >= DAYS_DUE)
    if since is None:
        return [("WARN", f"full audit never recorded; {moves} recent moves "
                         f"({', '.join(per_repo) or 'none'}) — run the "
                         f"atu-audit-tier skill to set the mark")]
    detail = f"{moves} moves since the last full audit ({days}d ago)"
    if per_repo:
        detail += f" [{', '.join(per_repo)}]"
    if due:
        return [("FAIL", f"AUDIT DUE — {detail}; threshold is {MOVES_DUE} moves "
                         f"or {DAYS_DUE} days. Run the atu-audit-tier skill.")]
    return [("ok", detail)]


def check_dormancy() -> list:
    """How long was the silence before this run?

    A SessionStart hook fires only when something is happening, so it is NOT the
    calendar trigger Loop 4 requires — during the six-week dormancy that lost the
    memory namespace it would have fired zero times (verified: zero commits in
    July 2026 across atu-method and all three active reader repos).

    This does not fix that. What it does is make the silence VISIBLE at the
    moment it ends: the first session back learns how long nothing was checked,
    which is the signal that was missing in June-July. A true calendar trigger
    needs an out-of-session scheduler; health_ci.py on GitHub (m21) is one, but
    it cannot see this machine's stamp, so dormancy is still measured only here.
    """
    out = []
    now = _dt.datetime.now()
    if STAMP.exists():
        prev = _dt.datetime.fromtimestamp(STAMP.stat().st_mtime)
        gap = (now - prev).days
        flag = "FAIL" if gap > 30 else ("WARN" if gap > 7 else "ok")
        out.append((flag, f"{gap} days since the last loop-health run "
                          f"(previous: {prev:%Y-%m-%d})"
                          + (" — a dormancy window this long is exactly when "
                             "drift accumulates unseen" if gap > 30 else "")))
    else:
        out.append(("WARN", "no prior run recorded — first run, or the stamp "
                            "was cleared"))
    try:
        STAMP.touch()
    except OSError:
        pass
    return out


def check_private_tracked() -> list:
    """Nothing under private/ may be tracked. Mechanical, because memory failed.

    private/ is gitignored in every reader repo — but .gitignore never untracks a
    file already committed, so anything added before the rule existed stays
    tracked forever and, because Pages serves from the repo root, stays PUBLIC.

    Found 2026-08-09: five files tracked across three repos, four of them
    returning HTTP 200 on live domains. The rule was right; nothing checked it.
    A folder that sits at the bottom of a listing is easy to forget, and this is
    the check that makes forgetting impossible rather than merely unlikely.
    """
    # CALIBRATION, added after this check's own first run was wrong. "Tracked
    # under private/" is NOT the failure condition — readers-lxx and
    # readers-vulgate carry `/private/*` plus `!/private/README.md`, an explicit
    # negation making that one file deliberately public. Flagging it as a leak
    # would have had Stan untracking a decision someone made on purpose.
    #
    # The real failure is a file that is tracked AND would be ignored if it
    # were not — i.e. it predates the rule and only survives because .gitignore
    # cannot untrack. `git check-ignore --no-index` distinguishes them; without
    # --no-index git skips tracked paths entirely and reports nothing, which
    # reads exactly like "no rule matches" and is the trap here.
    out, deliberate = [], 0
    for name in SIBLINGS:
        root = REPO.parent / name
        if not (root / ".git").exists():
            continue
        files = [f for f in (_git(root, "ls-files", "private") or "").splitlines()
                 if f.strip()]
        leaked = []
        for f in files:
            rule = _git(root, "check-ignore", "-v", "--no-index", f)
            if rule and ":!" not in rule.replace("\t", ""):
                leaked.append(f)          # matched by a positive rule → accident
            elif rule:
                deliberate += 1           # matched by a `!` negation → intended
        if leaked:
            shown = ", ".join(x[len("private/"):] for x in leaked[:3])
            out.append(("FAIL", f"{name}: {len(leaked)} file(s) tracked under "
                                f"private/ that .gitignore would otherwise "
                                f"exclude — live if Pages serves the root ({shown})"))
    if not out:
        out.append(("ok", f"private/ clean — 0 accidental, "
                          f"{deliberate} deliberately un-ignored"))
    return out


def refresh_log() -> list:
    """Regenerate the derived operations log. Runs every session, unprompted.

    The hand-written log.md was built 2026-08-09 and was ten commits stale by
    that evening. Deriving it from git removes the failure mode rather than
    warning about it — there is no "remember to update the log" step left.
    """
    script = REPO / "5-machinery/scripts" / "build_log.py"
    if not script.exists():
        return [("WARN", "build_log.py missing — log.md is hand-written again")]
    r = subprocess.run([sys.executable, str(script)], cwd=REPO,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=60)
    msg = (r.stdout or "").strip().splitlines()[-1:] or ["no output"]
    return [("ok" if r.returncode == 0 else "FAIL", f"log: {msg[0]}")]


def check_lessons_capture() -> list:
    """Corrections happened; were any written down?

    lessons.md has a PROMOTION trigger but had no CAPTURE trigger, and the gap
    showed: on 2026-08-09 two failures — a miscalibrated private/ check and a
    .gitignore commit that silently did not land — went uncaptured while the
    file sat at zero open entries.

    The mechanical signal is correction-shaped commits since lessons.md last
    changed. A commit saying `fix:` or `correct:` is a correction by its own
    account; if none of them produced a lesson, the buffer is not being fed.
    Heuristic, and deliberately loud rather than clever.
    """
    f = REPO / "4-process" / "lessons.md"
    if not f.exists():
        return [("WARN", "lessons.md missing — no capture buffer")]
    since = _git(REPO, "log", "-1", "--format=%aI", "--", "4-process/lessons.md")
    if not since:
        return [("ok", "lessons.md never committed yet")]
    log = _git(REPO, "log", f"--since={since}", "--format=%s")
    corrections = [ln for ln in (log or "").splitlines()
                   if re.match(r"^(fix|correct|revert|untrack|security):", ln)]
    if not corrections:
        return [("ok", "no uncaptured corrections since lessons.md last changed")]
    shown = corrections[0][:60]
    return [("WARN", f"{len(corrections)} correction commit(s) since lessons.md "
                     f"last changed, 0 captured — e.g. \"{shown}\"")]


def check_lessons() -> list:
    """Unpromoted lessons are worry-beads — so give promotion a mechanical trigger.

    4-process/lessons.md exists because capturing a correction is not learning it;
    promotion into CLAUDE.md or a guard is. That promotion step is the bearing of
    the whole ops loop, and it has no trigger — which is how the file becomes the
    thing it was built to prevent.

    Demonstrated 2026-08-09: I wrote lessons.md with five entries, declared
    promotion "the audit's job", and then did not run the audit in the same
    session. Stan had to ask. A rule with no trigger is a rule nobody applies —
    the same defect as a detector with no calibration.
    """
    f = REPO / "4-process" / "lessons.md"
    if not f.exists():
        return [("WARN", "4-process/lessons.md missing — no capture buffer")]
    text = f.read_text(encoding="utf-8", errors="replace")
    # Count ONLY what sits under "## Open" — stop at the next H2. The first
    # version counted every "### [" heading in the file and so read the five
    # ARCHIVED captures as open, reporting 6 the moment one real item arrived.
    # A checker that cannot tell open from closed is the same defect as a
    # checker with no known-bad case; caught 2026-08-09, one hour after
    # promoting "a detector is itself a claim" into CLAUDE.md #6.
    open_n, in_open = 0, False
    for ln in text.splitlines():
        if ln.startswith("## "):
            in_open = ln.startswith("## Open")
            continue
        if in_open and ln.startswith("### [") and "~~" not in ln:
            open_n += 1
    if not open_n:
        return [("ok", "lessons.md: nothing awaiting promotion")]
    age = _days_since(_git(REPO, "log", "-1", "--format=%ad", "--date=short",
                           "--", "4-process/lessons.md"))
    flag = "WARN" if (open_n >= 5 or (age or 0) > 14) else "ok"
    return [(flag, f"lessons.md: {open_n} captured, not yet promoted"
                   f"{f' (oldest touch {age}d ago)' if age is not None else ''}"
                   f"{' — promotion has no trigger; run the audit' if flag == 'WARN' else ''}")]


def check_pointers() -> list:
    script = REPO / "5-machinery/scripts" / "check_broken_pointers.py"
    if not script.exists():
        return [("WARN", f"{script.relative_to(REPO).as_posix()} missing")]
    r = subprocess.run([sys.executable, str(script)], cwd=REPO,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=120)
    def grab(label):
        m = re.search(label + r":\s+(\d+)", r.stdout or "")
        return m.group(1) if m else "?"
    anchors, paths, wiki = (grab("broken anchors"), grab("broken doc paths"),
                            grab("broken wikilinks"))
    # Anchors and wikilinks are strict: both classes are ones we created and can
    # keep at zero. Doc paths carry known external/retired noise, so they report.
    flag = "FAIL" if {anchors, wiki} - {"0", "?"} else "ok"
    return [(flag, f"pointers: {anchors} broken anchors, {wiki} broken "
                   f"wikilinks, {paths} broken doc paths")]


def check_current_tasks() -> list:
    """Current-Tasks.md is RETIRED. Check that it stays a pointer, not a board.

    It was always meant to die. Its own header: "it is the seed for the GitHub
    Project board — when that exists, this file is retired rather than
    maintained alongside it." The board went live 2026-08-09 with 16 items.

    The drift check that used to live here was correct and kept firing — 23
    commits behind on 2026-08-11 — but it was measuring the wrong thing. Chasing
    that warning by updating the file would have restored the exact defect the
    board was built to end: two places to look for pending work, disagreeing.
    Stan's words: "the problem has been you have had lots of places to hide the
    pending things; if there's only one place to look, I'll be able to catch up."

    So the check inverts. Staleness is now EXPECTED and silent. What is reported
    is the file growing back into a board — because that, not age, is the
    failure. The board itself is not checkable from here; it lives in GitHub and
    `gh` may be absent or unauthenticated, so this deliberately verifies the
    local half only and says so.
    """
    board = REPO / "Current-Tasks.md"
    if not board.exists():
        return [("ok", "Current-Tasks.md retired — board is the single surface")]
    text = board.read_text(encoding="utf-8", errors="replace")
    # A pointer is short and names the board. A board has task structure:
    # checkboxes, or many headed sections.
    checkboxes = len(re.findall(r"^\s*[-*]\s*\[[ xX]\]", text, re.M))
    sections = len(re.findall(r"^#{2,3}\s", text, re.M))
    points_at_board = bool(re.search(r"projects?/1\b|colometry-project|Project board",
                                     text, re.I))
    if checkboxes or sections > 3:
        return [("WARN", f"Current-Tasks.md has regrown into a board "
                         f"({checkboxes} checkboxes, {sections} sections) — "
                         f"pending work belongs on the project board, not here")]
    if not points_at_board:
        return [("WARN", "Current-Tasks.md is retired but does not point at the board")]
    return [("ok", "Current-Tasks.md is a pointer to the board, as intended")]


def in_family(cwd: str) -> bool:
    """Is the invoking directory part of this program's repo family?

    Family, not repo: a readers-bofm session SHOULD open knowing atu-method's
    state, which is the whole point of the cross-repo checks. So the gate admits
    atu-method, every entry in SIBLINGS, and biblical-corpora.
    """
    if not cwd:
        return False
    norm = cwd.replace("\\", "/").lower()
    names = ["atu-method", "biblical-corpora", *SIBLINGS]
    return any(f"/{n}" in norm or norm.endswith(n) for n in (x.lower() for x in names))


def _hook_cwd() -> str:
    """Read the invoking directory Claude Code passes as JSON on stdin.

    Same shape as ~/.claude/hooks/check_bash_discipline.py, which already does
    `data = json.loads(sys.stdin.read())` then `data.get("cwd", "")`. Copied
    rather than reinvented.

    Returns "" when there is no stdin payload — i.e. a human ran the script by
    hand — and a hand run is never gated.
    """
    if sys.stdin is None or sys.stdin.isatty():
        return ""
    try:
        _calibrate_payload()
    except AssertionError as e:
        print(f"loop_health: stdin reader failed calibration, treating as a hand run: {e}", file=sys.stderr)
        return ""
    try:
        raw = _read_payload(sys.stdin.fileno(), 3.0)
    except Exception:
        return ""
    if not raw.strip():
        return ""
    try:
        return (json.loads(raw) or {}).get("cwd", "") or ""
    except Exception:
        return ""


def _read_payload(fd: int, wait: float) -> str:
    """Read the hook's JSON payload without ever leaving a read pending on stdin.

    The old `sys.stdin.read()` waited for end-of-file. A hook closes stdin, but a
    command run inside a session can inherit a stdin that stays open with nothing
    on it, and the read never returned (a 2026-12-15 run hung for 82 hours).
    A reader thread is no cure on Windows: its pending read on the shared pipe
    stalls every child that inherits stdin (git in cleared_vs_shipped.shipped_flags,
    stack dump 2026-12-18). So: ask how many bytes are waiting (PeekNamedPipe,
    or select on POSIX), read only those, stop when they parse as JSON, and give
    up after `wait` seconds. A stdin that is not a pipe (a file, NUL) cannot block
    for long, so it is read to its end."""
    import time
    deadline = time.time() + wait
    buf = b""
    if os.name == "nt":
        import ctypes
        import msvcrt
        from ctypes import wintypes
        handle = wintypes.HANDLE(msvcrt.get_osfhandle(fd))
        peek = ctypes.windll.kernel32.PeekNamedPipe
        while True:
            avail = wintypes.DWORD(0)
            if not peek(handle, None, 0, None, ctypes.byref(avail), None):
                if ctypes.windll.kernel32.GetFileType(handle) == 3:   # FILE_TYPE_PIPE: writer closed
                    return buf.decode("utf-8", errors="replace")
                while True:                                           # a file or NUL: finite
                    chunk = os.read(fd, 65536)
                    if not chunk:
                        return (buf).decode("utf-8", errors="replace")
                    buf += chunk
            if avail.value:
                buf += os.read(fd, avail.value)
                try:
                    json.loads(buf.decode("utf-8"))
                    return buf.decode("utf-8")
                except ValueError:
                    pass
            elif time.time() >= deadline:
                return buf.decode("utf-8", errors="replace")
            else:
                time.sleep(0.05)
    import select
    while True:
        ready, _, _ = select.select([fd], [], [], max(0.0, deadline - time.time()))
        if not ready:
            return buf.decode("utf-8", errors="replace")
        chunk = os.read(fd, 65536)
        if not chunk:
            return buf.decode("utf-8", errors="replace")
        buf += chunk
        try:
            json.loads(buf.decode("utf-8"))
            return buf.decode("utf-8")
        except ValueError:
            pass


def _calibrate_payload() -> None:
    """Must-find: a payload written to a pipe that stays open is read at once.
    Must-not: an open pipe with nothing on it returns "" within the wait."""
    import time
    r, w = os.pipe()
    os.write(w, b'{"cwd": "c:/x/atu-method"}')
    t0 = time.time()
    got = _read_payload(r, 2.0)
    assert json.loads(got)["cwd"] == "c:/x/atu-method" and time.time() - t0 < 1.0, \
        f"must-find: payload on an open pipe, got {got!r}"
    r2, w2 = os.pipe()
    t0 = time.time()
    assert _read_payload(r2, 0.2) == "" and time.time() - t0 < 1.0, "must-not: open empty pipe returns empty"
    for x in (w, r, w2, r2):
        try:
            os.close(x)
        except OSError:
            pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", action="store_true")
    args = ap.parse_args()

    # SCOPE GATE. This script is registered as a USER-level SessionStart hook, so
    # it runs in every workspace on the machine — and it reports on atu-method
    # plus SIBLINGS regardless of where it was called from, because REPO anchors
    # on the script's own location and nothing ever read the caller's directory.
    #
    # The cost was never tokens. turkish-wiki resumed from a compaction, received
    # nine findings about reader-repo baselines, and correctly answered "not this
    # workspace — ignoring it." Training unrelated sessions to ignore
    # SessionStart output, at a compaction resume when context is scarcest, is
    # how an alarm stops working everywhere. Silent exit, because a "not
    # applicable here" message is still noise.
    #
    # Same category error as a project skill in the global bucket: the test is
    # "does this serve every workspace, or one family?"
    # An EMPTY cwd means no hook payload — a human ran this by hand — and a hand
    # run is never gated. Only gate when we actually received a directory and it
    # is outside the family. Getting this backwards silenced the family repos
    # and the hand run too, which is a worse failure than the noise it fixes.
    _cwd = _hook_cwd()
    if args.brief and _cwd and not in_family(_cwd):
        return 0

    sections = [
        # First, so --brief's 8-line cut never hides it (Stan 2026-12-04: a cleared
        # rule left out of the batches is "an unacceptable failure in your core duty").
        ("BoFM cleared vs shipped", check_cleared_vs_shipped),
        ("dated reviews (a date in prose is not a trigger)", check_reviews_due),
        ("owed register (probe-backed; the wiki reads owed-register.json)", check_owed_register),
        ("rulings ruled vs carried out", check_rulings_execution),
        ("wiki + reader rulings carried into canon (Stan: in sync)", check_sibling_carry),
        ("environment (can the checks below run at all?)", check_environment),
        ("stray processes (Stan 2026-12-18: unexplained gets stopped)", check_stray_processes),
        ("hook wiring (do installed safeguards still fire?)", check_hooks),
        ("dormancy since last check", check_dormancy),
        ("full-audit due? (move-count trigger)", check_audit_due),
        ("retraction -> promotion loop", check_retraction_logs),
        ("validator baselines", check_baselines),
        ("outcome instrument (gold yardstick)", check_yardstick),
        ("evidence pins (m20: how far has each figure drifted?)", check_evidence_pins),
        ("file-back loop", check_fileback),
        ("private/ tracking", check_private_tracked),
        ("deferred queue", check_queue),
        ("current-tasks board", check_current_tasks),
        ("log (derived)", refresh_log),
        ("lessons <- capture", check_lessons_capture),
        ("lessons -> promotion", check_lessons),
        ("pointer integrity", check_pointers),
    ]

    findings = []
    for title, fn in sections:
        try:
            rows = fn()
        except Exception as e:                      # never break a session
            rows = [("WARN", f"check failed: {e.__class__.__name__}: {e}")]
        findings.append((title, rows))

    bad = [(t, m) for t, rows in findings for f, m in rows if f in ("FAIL", "WARN")
           for t in [t]]

    if args.brief:
        if not bad:
            print("loop-health: all checks ok")
            return 0
        print(f"loop-health: {len(bad)} item(s) need attention")
        for t, m in bad[:8]:
            print(f"  - {m}")
        print("  (full: python 5-machinery/scripts/loop_health.py)")
        return 0

    print("=" * 72)
    print("Loop health — are the maturation loops still turning?")
    print("=" * 72)
    for title, rows in findings:
        print(f"\n{title}")
        for flag, msg in rows:
            mark = {"ok": "  ok  ", "WARN": " WARN ", "FAIL": " FAIL "}[flag]
            print(f"  [{mark}] {msg}")
    print("\nThis reports; it does not block. Blocking gates live next to the "
          "corpus they protect.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
