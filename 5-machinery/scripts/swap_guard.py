#!/usr/bin/env python3
"""Replace a live guard (a hook) in ONE step, never in pieces.

Why: on 2026-11-30 a three-step in-place Edit of the Stop/PreToolUse hook left
a syntax error between steps, and the broken guard then blocked the edit that
would have fixed it (meta-wiki's "a mechanism can block the repair of its own
defect"; its fix is stage-and-swap). The session_pitfalls hook (P4) now refuses
in-place edits of guard files and points here.

    python swap_guard.py <target> <staged-copy> [-- <self-test args...>]

  1. the staged copy must compile (if .py);
  2. if self-test args are given, `python <staged-copy> <args>` must exit 0;
  3. the current target is backed up to <target>.bak-<timestamp>;
  4. the staged copy is copied over the target in one operation;
  5. the target is compiled again in place; on failure the backup is restored.
"""
import datetime
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main() -> int:
    argv = sys.argv[1:]
    selftest = []
    if "--" in argv:
        i = argv.index("--")
        argv, selftest = argv[:i], argv[i + 1:]
    if len(argv) != 2:
        print(__doc__)
        return 2
    target, staged = Path(argv[0]), Path(argv[1])
    if not staged.exists():
        print(f"staged copy not found: {staged}")
        return 1
    if staged.suffix == ".py":
        py_compile.compile(str(staged), doraise=True)
        print("staged copy compiles")
    if selftest:
        r = subprocess.run([sys.executable, str(staged), *selftest], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        print(r.stdout[-1500:])
        if r.returncode != 0:
            print("self-test FAILED on the staged copy — target untouched")
            return 1
    backup = None
    if target.exists():
        backup = target.with_name(target.name + ".bak-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(target, backup)
        print(f"backup: {backup}")
    shutil.copy2(staged, target)
    try:
        if target.suffix == ".py":
            py_compile.compile(str(target), doraise=True)
    except Exception as e:
        if backup:
            shutil.copy2(backup, target)
        print(f"target failed to compile in place ({e}) — backup restored")
        return 1
    print(f"swapped in: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
