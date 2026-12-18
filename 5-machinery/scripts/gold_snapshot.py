"""Snapshot Stan's gold-study record into a local change history (gold-study back end, build plan "Back end", 82a41d6).

    py -3 -I gold_snapshot.py --gold <private gold-study folder> --history <local history folder>

What it does, in order:
  1. Takes a lock in the history folder (one snapshot at a time across sessions and the scheduled task).
  2. Reads the page's state file (retrying while the browser or Dropbox holds it); refuses state that does not parse.
     Warns about set-aside and conflicted copies in the gold folder.
  3. SEALS every unscored test chapter (w304: "no agent reads unscored test marks"): everything keyed to such a
     chapter - its verse records, log entries, retests, sections, passes - goes to sealed/, which is NOT tracked by
     git. A test chapter is scored only when its whole w304 score file exists under backend/scores/ (written
     by readers-bofm's gold_study_score.py; see scored(); a comparison score does not unseal).
  4. Writes the open part to open/state.json and copies backend/ files (not backend/witness/) into open/backend/.
  5. Commits to git only if something changed, with a summary computed from the parsed JSON: per chapter, verses
     committed / revised / frozen since the last snapshot; sealed chapters by count only.

The history folder must not be inside Dropbox or inside any repository, and it has no remote (a pre-push hook
refuses). Never run `git log -p` / `git diff` by hand on sealed material: it is never in git, by design.

Calibration (runs first, every time; the script refuses to snapshot if it fails): on a constructed state, a planted
test-chapter mark must not appear in the open file or the summary, and a planted dev-chapter mark must.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
import os

# Git exports GIT_INDEX_FILE, GIT_DIR and the like to a hook's children, and they outrank "git -C": a calibration repo would then
# write into the commit being made (CodAM, 2026-12-18). Every repo here is named explicitly, so drop them.
for _k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
    os.environ.pop(_k, None)

STATE = "gold-study-state.json"


def local_config():
    """Folder locations from ~/.gold-study.json (machine-local, in no repository): {gold, history, data, projects}."""
    p = Path.home() / ".gold-study.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def chapter_of(ref):
    return ref.rsplit(":", 1)[0]


def read_json_retry(path, tries=10):
    last = None
    for _ in range(tries):
        try:
            return json.loads(Path(path).read_text(encoding="utf-8"))
        except (PermissionError, OSError) as e:      # Windows sharing violation while the browser/Dropbox writes
            last = e
        except ValueError as e:
            last = e
        time.sleep(0.5)
    sys.exit(f"refusing: cannot read a parseable {path} ({last})")


def write_atomic(path, text):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    for _ in range(10):
        try:
            os.replace(tmp, path); return
        except PermissionError:
            time.sleep(0.5)
    sys.exit(f"refusing: cannot replace {path}")


def _v1_sha(gold, ch):
    """The SHA-256 the state records for the chapter's version-1, pass-1 freeze (S.sections, or S.sectionsOld after
    a re-freeze); None if the state keeps no single such section."""
    try:
        S = json.loads((Path(gold) / "gold-study-state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    secs = [(S.get("sections") or {}).get(ch)] + list((S.get("sectionsOld") or {}).get(ch) or [])
    v1 = [s for s in secs if isinstance(s, dict) and s.get("version") == 1 and s.get("pass") == 1]
    return v1[0].get("sha256") if len(v1) == 1 else None


def _complete_score(p, ch, v1sha):
    """A score file counts only when it is whole and is the chapter's w304 score, in the same terms as readers-bofm's
    gold_source.scored (publication design r3; one test for both): a JSON object naming this chapter and its write
    time, "w304": true, role "w304 (the chapter's one score)", holds "on", the file name's commit equal to the w304
    engine commit, and frozen_sha256 equal to the state's v1 section. A crash mid-write leaves a partial file, and a
    comparison or recompute is not the chapter's one score; none of these may unseal it."""
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return (isinstance(d, dict) and d.get("chapter") == ch and bool(d.get("written")) and d.get("w304") is True
            and p.parent.name == ch
            and d.get("role") == "w304 (the chapter's one score)" and d.get("holds") == "on"
            and bool(d.get("w304_engine_commit")) and p.name.startswith(f"{d['w304_engine_commit']}-holds-on")
            and d.get("engine_commit") == d.get("w304_engine_commit")
            and v1sha is not None and d.get("frozen_sha256") == v1sha)


def retest_pending(S):
    """Refs drawn for a blind retest and not yet retested (S.retest[].done false). Their frozen lines are never shown to
    Stan by any builder until the retest is done: showing them would cue his memory and void the retest (w304 (2)(a);
    the page blinds them the same way). Agents may still read them."""
    return {x["ref"] for x in (S.get("retest") or []) if not x.get("done")}


def withhold(text, pending):
    """text, or a withholding notice when it names a verse awaiting Stan's blind retest - in full ("1 Ne 1:18") or in the
    short form other sessions write ("1:18", "(1:20)"). A note naming one can quote or describe his lines there."""
    import re as _re
    for ref in pending:
        cv = ref.rsplit(" ", 1)[1]
        if ref in text or _re.search(rf"(?<![\d:]){_re.escape(cv)}(?![\d])", text):
            return "[withheld until your blind retest: this note names a verse that awaits it]"
    return text


def scored(gold, ch):
    """A test chapter is scored once its whole w304 score file exists at scores/<ch>/<w304 commit>-holds-on.json
    (readers-bofm gold_study_score.py). The old flat scores/<ch>.json layout is not read: nothing writes it, and it
    carried fewer terms than gold_source.scored checks (publication design r4, S4)."""
    d = Path(gold) / "backend" / "scores"
    v1 = _v1_sha(gold, ch)
    return any(_complete_score(p, ch, v1) for p in (d / ch).glob("*.json"))


def frozen_payload(gold, ch, sec, say=print):
    """(raw bytes, file name, source) of a chapter's frozen copy, or (None, None, None). source is "file" for the page's
    written file, or "pendingBody" when the page recorded the freeze but its file write failed (fileErr set, file
    missing or empty; Omni 1, 2026-12-17, a browser write error left frozen/omni1-v1.json at 0 bytes). The page keeps
    the exact body it meant to write in the state's pendingBody; reading it is read-only, and nothing here writes the
    state or frozen/. The file name comes from the state, else from the empty file the page created at the freeze."""
    gold = Path(gold)
    f = (gold / "frozen" / sec["file"]) if sec.get("file") else None
    if f is not None and f.exists() and f.stat().st_size > 0 and not sec.get("fileErr"):
        return f.read_bytes(), sec["file"], "file"
    pb = sec.get("pendingBody")
    try:
        ok = isinstance(pb, str) and isinstance(json.loads(pb), dict) and "gold" in json.loads(pb)
    except ValueError:
        ok = False
    if not ok:
        return None, None, None
    name = sec.get("file")
    if not name:
        t = (sec.get("t") or 0) / 1000
        near = [p for p in (gold / "frozen").glob(f"*-v{sec.get('version')}.json")
                if p.stat().st_size == 0 and abs(p.stat().st_mtime - t) < 10]
        if len(near) != 1:
            return None, None, None
        name = near[0].name
    say(f"NOTE {ch}: frozen file not written by the page; read from the state's pendingBody ({name}, v{sec.get('version')})")
    return pb.encode("utf-8"), name, "pendingBody"


def unwritten_freeze(gold, ch, sec, say=print):
    """True when the page recorded a freeze but did not finish writing its frozen file: the section has no 'file' (the
    page keeps 'fileErr' and 'pendingBody' until it retries), or the file is missing or empty. Omni 1, 2026-12-17: a
    browser write error left frozen/omni1-v1.json at 0 bytes. The builders name the chapter and skip it; the page is the
    file's only writer, so nothing here repairs it."""
    f = (Path(gold) / "frozen" / sec["file"]) if sec.get("file") else None
    if f is not None and f.exists() and f.stat().st_size > 0 and not sec.get("fileErr"):
        return False
    say(f"SKIPPED {ch}: the page did not finish writing its frozen file "
        f"({(sec.get('fileErr') or 'file missing or empty')[:90]}); re-save the chapter on the page")
    return True


def split_state(S, gold):
    """Return (open_state, sealed_state, sealed_chapters)."""
    sealed_ch = {ch for ch, sp in (S.get("split") or {}).items() if sp == "test" and not scored(gold, ch)}
    O = json.loads(json.dumps(S)); X = {"chapters": sorted(sealed_ch), "verses": {}, "log": [], "retest": [],
                                         "sections": {}, "sectionsOld": {}, "passes": {}, "pass": {}}
    for ref in list(O.get("verses", {})):
        if chapter_of(ref) in sealed_ch:
            X["verses"][ref] = O["verses"].pop(ref)
    for key in ("log", "retest"):
        keep = []
        for e in O.get(key, []):
            (X[key] if chapter_of(e.get("ref", "")) in sealed_ch else keep).append(e)
        O[key] = keep
    for key in ("sections", "sectionsOld", "passes", "pass"):
        for ch in list((O.get(key) or {}).keys()):
            if ch in sealed_ch:
                X[key][ch] = O[key].pop(ch)
    return O, X, sealed_ch


def summarize(old, new, sealed_new):
    """Counts per chapter of what changed in the open state; sealed chapters by count only."""
    def by_ch(S):
        d = {}
        for ref, r in (S or {}).get("verses", {}).items():
            d.setdefault(chapter_of(ref), {})[ref] = r
        return d
    o, n = by_ch(old), by_ch(new)
    lines = []
    for ch in sorted(set(o) | set(n)):
        a, b = o.get(ch, {}), n.get(ch, {})
        com = sum(1 for k, r in b.items() if r.get("committed") and not (a.get(k) or {}).get("committed"))
        rev = sum(1 for k, r in b.items() if r.get("revised") and r.get("revised") != (a.get(k) or {}).get("revised"))
        oth = sum(1 for k, r in b.items() if r != a.get(k)) - com - rev
        fz_old = ((old or {}).get("sections") or {}).get(ch); fz_new = (new.get("sections") or {}).get(ch)
        fz = f"; frozen v{fz_new.get('version')}" if fz_new and fz_new != fz_old else ""
        if com or rev or oth > 0 or fz:
            lines.append(f"{ch}: {com} committed, {rev} revised, {max(oth, 0)} other changes{fz}")
    for ch in sorted(sealed_new["chapters"]):
        c = sum(1 for ref, r in sealed_new["verses"].items() if chapter_of(ref) == ch and r.get("committed"))
        lines.append(f"{ch}: test chapter, sealed until scored; {c} verses committed")
    return lines


def calibrate():
    with tempfile.TemporaryDirectory() as td:
        S = {"split": {"Dev 1": "dev", "Test 1": "test"}, "log": [{"ev": "commit", "ref": "Test 1:1", "t": 1}],
             "verses": {"Dev 1:1": {"committed": True, "blind": {"3": "b"}, "note": "DEVMARK"},
                        "Test 1:1": {"committed": True, "blind": {"4": "b"}, "note": "TESTMARK"}},
             "sections": {"Test 1": {"version": 1, "verses": {"Test 1:1": {"4": "b"}}}}, "retest": []}
        O, X, sc = split_state(S, td)
        blob = json.dumps(O) + "\n".join(summarize(None, O, X))
        ok = ("TESTMARK" not in blob and '"4": "b"' not in blob and "DEVMARK" in blob and sc == {"Test 1"}
              and "TESTMARK" in json.dumps(X))
        (Path(td) / "backend" / "scores").mkdir(parents=True)
        whole = json.dumps({"chapter": "Test 1", "written": "2026-12-14T00:00:00Z", "w304": True})
        (Path(td) / "backend" / "scores" / "Test 1.json").write_text(whole, encoding="utf-8")
        O2, X2, sc2 = split_state(S, td)
        ok &= ("TESTMARK" not in json.dumps(O2)) and sc2 == {"Test 1"}  # must-not: the flat layout never unseals
    with tempfile.TemporaryDirectory() as td:                       # the per-commit layout: the full w304 terms
        st = {"sections": {"Test 1": {"version": 2, "pass": 1, "sha256": "v2sha"}},
              "sectionsOld": {"Test 1": [{"version": 1, "pass": 1, "sha256": "v1sha"}]}}
        (Path(td) / "gold-study-state.json").write_text(json.dumps(st), encoding="utf-8")
        (Path(td) / "backend" / "scores" / "Test 1").mkdir(parents=True)
        _, _, sc3 = split_state(S, td)
        ok &= sc3 == {"Test 1"}                                     # an empty folder is not a score
        good = {"chapter": "Test 1", "written": "x", "w304": True, "role": "w304 (the chapter's one score)",
                "holds": "on", "engine_commit": "15da9d2abc", "w304_engine_commit": "15da9d2abc",
                "frozen_sha256": "v1sha"}
        f = Path(td) / "backend" / "scores" / "Test 1" / "15da9d2abc-holds-on.json"
        f.write_text(json.dumps(good)[:20], encoding="utf-8")       # a partial write is not a score
        ok &= split_state(S, td)[2] == {"Test 1"}
        for bad in ({"chapter": "Test 2"}, {"w304": False}, {"holds": "off"},          # must-nots: each one term off
                    {"role": "comparison: another pre-open engine against the same v1"},
                    {"frozen_sha256": "v2sha"}, {"w304_engine_commit": "3f5271b000"}):
            f.write_text(json.dumps(good | bad), encoding="utf-8")
            ok &= split_state(S, td)[2] == {"Test 1"}
        f.write_text(json.dumps(good), encoding="utf-8")            # must-unseal: every term met
        ok &= not split_state(S, td)[2]
        g = Path(td) / "backend" / "scores" / "Test 1" / "2893c10abc-holds-on.json"
        f.rename(g)                                                 # the file name's commit must be the w304 commit
        ok &= split_state(S, td)[2] == {"Test 1"}
    with tempfile.TemporaryDirectory() as td:                       # unwritten_freeze: must-find and must-not
        (Path(td) / "frozen").mkdir()
        (Path(td) / "frozen" / "ok1-v1.json").write_text("{}", encoding="utf-8")
        (Path(td) / "frozen" / "empty1-v1.json").write_text("", encoding="utf-8")
        q = lambda *a: None
        ok &= not unwritten_freeze(td, "Ok 1", {"file": "ok1-v1.json"}, q)
        ok &= unwritten_freeze(td, "Err 1", {"fileErr": "x", "pendingBody": "{}"}, q)
        ok &= unwritten_freeze(td, "Empty 1", {"file": "empty1-v1.json"}, q)
        ok &= unwritten_freeze(td, "Gone 1", {"file": "gone1-v1.json"}, q)
    with tempfile.TemporaryDirectory() as td:                       # frozen_payload: pendingBody read, refusals
        (Path(td) / "frozen").mkdir()
        (Path(td) / "frozen" / "ok1-v1.json").write_text("{}", encoding="utf-8")
        q = lambda *a: None
        body = json.dumps({"gold": {"Pend 1:1": {"2": "b"}}})
        (Path(td) / "frozen" / "pend1-v1.json").write_text("", encoding="utf-8")
        tt = (Path(td) / "frozen" / "pend1-v1.json").stat().st_mtime * 1000
        r = frozen_payload(td, "Pend 1", {"fileErr": "x", "pendingBody": body, "version": 1, "t": tt}, q)
        ok &= r[1] == "pend1-v1.json" and r[2] == "pendingBody" and r[0] == body.encode("utf-8")
        ok &= frozen_payload(td, "Ok 1", {"file": "ok1-v1.json"}, q)[2] == "file"
        ok &= frozen_payload(td, "Bad 1", {"fileErr": "x", "pendingBody": "not json", "version": 1, "t": tt}, q)[0] is None
        ok &= frozen_payload(td, "Far 1", {"fileErr": "x", "pendingBody": body, "version": 1, "t": tt + 60000}, q)[0] is None
    print(f"calibration (planted test mark sealed until a score file exists; dev mark open; unwritten freeze named): {'pass' if ok else 'FAIL'}")
    return ok


def git(hist, *args, check=True):
    return subprocess.run(["git", "-C", str(hist), *args], capture_output=True, text=True, check=check)


def ensure_repo(hist):
    hist.mkdir(parents=True, exist_ok=True)
    if not (hist / ".git").exists():
        git(hist, "init", "-q")
        (hist / ".gitignore").write_text("sealed/\n.snapshot.lock\n.tmp-*\n", encoding="utf-8")
        (hist / "README.md").write_text(
            "Local change history of Stan's gold-study record. No remote; never push.\n"
            "sealed/ holds unscored test chapters and is never tracked (w304). Do not read it.\n", encoding="utf-8")
        hook = hist / ".git" / "hooks" / "pre-push"
        hook.write_text("#!/bin/sh\necho 'gold-study history is local only; push refused' >&2\nexit 1\n", encoding="utf-8")
    if git(hist, "remote", check=False).stdout.strip():
        sys.exit("refusing: the history repository has a remote")


def main():
    ap = argparse.ArgumentParser()
    cfg = local_config()
    ap.add_argument("--gold", default=cfg.get("gold")); ap.add_argument("--history", default=cfg.get("history"))
    a = ap.parse_args()
    if not (a.gold and a.history):
        sys.exit("give --gold and --history, or put them in ~/.gold-study.json")
    gold, hist = Path(a.gold).resolve(), Path(a.history).resolve()
    if "dropbox" in str(hist).lower():
        sys.exit("refusing: the history folder must not be inside Dropbox")
    p = hist
    while p != p.parent:
        if (p / ".git").exists() and p != hist:
            sys.exit(f"refusing: the history folder is inside a repository ({p})")
        p = p.parent
    if not calibrate():
        sys.exit("calibration failed; nothing snapshotted")
    ensure_repo(hist)
    lock = hist / ".snapshot.lock"
    for _ in range(60):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
        except FileExistsError:
            if time.time() - lock.stat().st_mtime > 600:
                lock.unlink(missing_ok=True)
            time.sleep(1)
    else:
        sys.exit("refusing: another snapshot holds the lock")
    try:
        odd = [f.name for f in gold.iterdir() if f.is_file() and (
            "conflicted copy" in f.name.lower() or f.name.startswith("gold-study-state-set-aside"))]
        for n in odd:
            print(f"WARNING: {n} is in the gold folder - a set-aside or conflicted copy; tell Stan")
        S = read_json_retry(gold / STATE)
        O, X, sealed = split_state(S, gold)
        old_path = hist / "open" / "state.json"
        old = json.loads(old_path.read_text(encoding="utf-8")) if old_path.exists() else None
        write_atomic(old_path, json.dumps(O, ensure_ascii=False, indent=1, sort_keys=True))
        sx = json.dumps(X, ensure_ascii=False, indent=1, sort_keys=True)
        sp = hist / "sealed" / "sealed-latest.json"
        if not sp.exists() or sp.read_text(encoding="utf-8") != sx:
            write_atomic(sp, sx)
            write_atomic(hist / "sealed" / time.strftime("sealed-%Y%m%d-%H%M%S.json"), sx)
        be = gold / "backend"
        shutil.rmtree(hist / "open" / "backend", ignore_errors=True)      # mirror: a file removed from backend/ leaves
        if be.exists():
            for f in be.rglob("*.json"):
                rel = f.relative_to(be)
                if rel.parts[0] == "witness":
                    continue
                dst = hist / "open" / "backend" / rel; dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dst)
        git(hist, "add", "-A")
        if not git(hist, "status", "--porcelain").stdout.strip():
            print("no change since the last snapshot"); return
        lines = summarize(old, O, X) or ["backend files changed"]
        h = hashlib.sha256((gold / STATE).read_bytes()).hexdigest()[:12]
        msg = "gold snapshot " + time.strftime("%Y-%m-%d %H:%M") + f" (state {h})\n\n" + "\n".join(lines) + "\n"
        git(hist, "commit", "-q", "-m", msg)
        print(msg)
    finally:
        lock.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
