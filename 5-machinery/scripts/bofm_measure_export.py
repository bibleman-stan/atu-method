"""Measurement-lane export for readers-bofm (m189 (a); procedure in 3-implementation/measurement-lane.md).

atu-method runs BoFM's read-only measurements from an export of a NAMED readers-bofm commit, never from
readers-bofm's live working tree (which another session edits while we read). Gitignored inputs that a
`git archive` lacks are LINKED read-only from the working tree (a directory junction, or a hard link for a
file), never copied, and hashed before the run and again after, so a run can prove it wrote nothing there.

Commands
  export   --repo R --commit C --root DIR [--link REL ...]   -> DIR/<commit12>/ with tree + MEASURE-MANIFEST.json
  verify   --dir DIR/<commit12>                                -> exit 1 if any linked input changed since export
  remove   --dir DIR/<commit12>                                -> unlink every link first, then delete the export
  --calibrate                                                  -> self-test on a throwaway git repo; exit 1 on failure

The root must be a local folder outside every repo and outside any synced folder (Dropbox, OneDrive ...),
since a sync client could upload what the links point to and Skousen's line data stays local. Pass it with
--root or BOFM_MEASURE_ROOT; this script holds no private path. Run with `py -3 -I`.
Never delete an export with a plain recursive delete: use `remove`, which unlinks first.
"""
import argparse, hashlib, io, json, os, shutil, subprocess, sys, tarfile, tempfile
from pathlib import Path
import os

# Git exports GIT_INDEX_FILE, GIT_DIR and the like to a hook's children, and they outrank "git -C": a calibration repo would then
# write into the commit being made (CodAM, 2026-12-18). Every repo here is named explicitly, so drop them.
for _k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
    os.environ.pop(_k, None)

DEFAULT_LINKS = [
    "data/parses/audit",                  # lever 2's candidate files
    "6-stan-edits",                       # v6
    "data/text-files/parry",
    "data/text-files/v1-clauses",
    "data/text-files/v1-skousen-breaks",  # gauges only; counts may leave, line data never
    "data/text-files/v0-bofm-original",   # optional: bofm_generate rebuilds v0 from the tracked cache without it
    "data/parry_index.json", "data/parallel_index.json",  # the other data/*_index.json files are tracked
    "data/text-files/lds-scriptures.txt",                  # consult-only 2013/2020 text: read, never copied out
]
MANIFEST = "MEASURE-MANIFEST.json"


def git(repo, *args, binary=False):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True)
    return r.stdout if binary else r.stdout.decode("utf-8").strip()


def hash_tree(p):
    """sha256 per file under p (or of p itself if a file), keyed by path relative to p."""
    p = Path(p)
    files = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())
    out = {}
    for f in files:
        h = hashlib.sha256()
        with open(f, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        out["." if f == p else f.relative_to(p).as_posix()] = h.hexdigest()
    return out


def link(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        import _winapi  # Windows directory junction: no copy, no admin right needed
        _winapi.CreateJunction(str(src), str(dst))
    else:
        os.link(src, dst)  # hard link: same file, no copy


SYNCED = {"dropbox", "onedrive", "google drive", "icloud drive", "box"}


def remove(d):
    """Unlink every link first (never touching its target), then delete the rest of the export."""
    d = Path(d)
    m = json.loads((d / MANIFEST).read_text(encoding="utf-8"))
    for rel in m["linked"]:
        p = d / rel
        if p.is_dir():
            os.rmdir(p)  # removes a junction itself; fails rather than recursing if it were a real folder
        elif p.exists():
            os.unlink(p)  # removes one hard link; the original file stays
    left = [p for p in d.rglob("*") if p.is_junction() or (p.is_file() and os.stat(p).st_nlink > 1)]
    if left:
        sys.exit(f"refusing to delete: links not in the manifest: {left[:3]}")
    shutil.rmtree(d)
    print(f"removed {d}")


def export(repo, commit, root, links):
    repo = Path(repo).resolve()
    full = git(repo, "rev-parse", "--verify", commit + "^{commit}")
    dest = Path(root).resolve() / full[:12]
    if repo == dest or repo in dest.parents:
        sys.exit("refusing: the export root is inside the repo")
    if any(part.lower() in SYNCED for part in dest.parts):
        sys.exit("refusing: the export root is in a synced folder, which could upload what the links point to")
    if dest.exists():
        sys.exit(f"refusing: {dest} exists; verify it or remove it first")
    # every link is checked before anything is written, so a refusal never leaves a half-built export
    plan, missing = [], []
    for rel in links:
        if not (repo / rel).exists():
            missing.append(rel); continue
        if subprocess.run(["git", "-C", str(repo), "check-ignore", "-q", rel]).returncode != 0:
            sys.exit(f"refusing: {rel} is tracked, so it comes from the export, not a link")
        plan.append(rel)
    tar = git(repo, "archive", "--format=tar", full, binary=True)
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        clash = [rel for rel in plan if any(n == rel or n.startswith(rel + "/") for n in t.getnames())]
        if clash:
            sys.exit(f"refusing: the export already holds {clash}")
        dest.mkdir(parents=True)
        t.extractall(dest, filter="data")
    linked = {}
    for rel in plan:
        link(repo / rel, dest / rel)
        linked[rel] = hash_tree(repo / rel)
    # seam_sim's pipeline imports need PYTHONPATH=<atu-method>; record which atu-method the runs will read
    atu = Path(__file__).resolve().parents[2]
    atu_state = {"commit": git(atu, "rev-parse", "HEAD"),
                 "dirty": bool(git(atu, "status", "--porcelain", "--untracked-files=no"))}
    m = {"repo": repo.name, "commit": full, "linked": linked, "missing": missing, "atu_method": atu_state,
         "note": "linked inputs are read-only by rule; run with PYTHONPATH=<atu-method>; verify before reporting"}
    (dest / MANIFEST).write_text(json.dumps(m, indent=1, sort_keys=True), encoding="utf-8")
    print(f"exported {repo.name}@{full[:12]} -> {dest}; linked {len(linked)}, missing {len(missing)}: {missing}")
    return dest


def verify(d):
    d = Path(d)
    m = json.loads((d / MANIFEST).read_text(encoding="utf-8"))
    bad = [rel for rel, h in m["linked"].items() if hash_tree(d / rel) != h]
    if bad:
        print(f"CHANGED since export: {bad}"); return False
    print(f"verify ok: {len(m['linked'])} linked inputs unchanged ({m['repo']}@{m['commit'][:12]})")
    return True


def calibrate():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); repo = t / "repo"; repo.mkdir()
        run = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, check=True)
        run("init", "-q"); run("config", "user.email", "c@x"); run("config", "user.name", "c")
        (repo / "tracked.txt").write_text("t", encoding="utf-8")
        (repo / ".gitignore").write_text("private/\nidx.json\n", encoding="utf-8")
        (repo / "private").mkdir(); (repo / "private" / "a.txt").write_text("a", encoding="utf-8")
        (repo / "idx.json").write_text("{}", encoding="utf-8")
        run("add", "tracked.txt", ".gitignore"); run("commit", "-q", "-m", "c")
        d = export(repo, "HEAD", t / "out", ["private", "idx.json", "absent"])
        ok = (d / "tracked.txt").read_text(encoding="utf-8") == "t"                # must-find: tracked file exported
        ok &= (d / "private" / "a.txt").read_text(encoding="utf-8") == "a"          # must-find: ignored dir reachable
        ok &= (d / "idx.json").exists()                                              # must-find: ignored file reachable
        ok &= json.loads((d / MANIFEST).read_text(encoding="utf-8"))["missing"] == ["absent"]
        ok &= verify(d)                                                              # unchanged must pass
        (repo / "private" / "a.txt").write_text("b", encoding="utf-8")
        ok &= not verify(d)                                                          # must-not: planted change passes
        (repo / "private" / "a.txt").write_text("a", encoding="utf-8")
        try:
            export(repo, "HEAD", t / "out2", ["tracked.txt"]); ok = False             # must-not: link a tracked path
        except SystemExit:
            pass
        ok &= not (t / "out2").exists()                                              # a refusal leaves nothing behind
        try:
            export(repo, "HEAD", repo / "inside", []); ok = False                     # must-not: export inside the repo
        except SystemExit:
            pass
        try:
            export(repo, "HEAD", t / "Dropbox" / "x", []); ok = False                 # must-not: a synced root
        except SystemExit:
            pass
        remove(d)                                                                    # unlink first, then delete
        ok &= not d.exists()
        ok &= (repo / "private" / "a.txt").read_text(encoding="utf-8") == "a"       # link targets untouched
        ok &= (repo / "idx.json").exists()
    print("calibration pass" if ok else "CALIBRATION FAILED")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["export", "verify", "remove"])
    ap.add_argument("--repo"); ap.add_argument("--commit", default="HEAD")
    ap.add_argument("--root", default=os.environ.get("BOFM_MEASURE_ROOT"))
    ap.add_argument("--link", action="append"); ap.add_argument("--dir")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()
    if not calibrate():
        sys.exit(1)  # a tool that fails its own calibration refuses to run
    if a.calibrate or not a.cmd:
        sys.exit(0)
    if a.cmd == "export":
        if not (a.repo and a.root):
            sys.exit("export needs --repo and --root (or BOFM_MEASURE_ROOT)")
        export(a.repo, a.commit, a.root, a.link or DEFAULT_LINKS)
    elif a.cmd == "verify":
        sys.exit(0 if verify(a.dir) else 1)
    else:
        remove(a.dir)
