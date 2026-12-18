#!/usr/bin/env python3
"""Keep Stan's Obsidian annotation vault in step with the repos — without ever
overwriting his notes, and without letting him annotate a stale copy.

THE SETUP. Stan reads and annotates COPIES of repo files in
`C:\\yogurt-vaults\\bom-reader\\{atu-method,readers-bofm}\\...` (same relative
paths as the repos). His notes are ALL CAPS, from 2026-11-30 in [BRACKETS].
The repo is the source of truth; the vault is the markup copy.
(Memory: memories/operational/feedback_vault_annotations_workflow.md.)

WHY A SCRIPT. Stan, 2026-11-30: "if i'm annotating an older version, that's a
problem." A promise to "keep it synced" is a rule enforced by attention, and
two sessions (atu-method, readers-bofm) write into the same vault. So each
vault file is classified against the CURRENT repo file (working tree):

  IN-SYNC        vault text == repo text
  NOTES          vault == repo + ALL-CAPS insertions only  -> notes on the current version
  STALE          vault (notes removed) == an OLDER committed version of the repo file
                 -> Stan would be reading superseded text. If it also carries notes,
                    it is reported as STALE+NOTES: the notes may no longer fit.
  DIFFERS        anything else (non-caps edits in the vault, or unknown history)
  REPO-MISSING   the file no longer exists in the repo

Brackets alone cannot identify Stan's notes — repo text already contains 168
`[OURS]`/`[UNPROVEN]`/`[MECHANICAL]`-style labels — so a note is defined as
text present in the vault and absent from the repo that is mostly upper-case
(>=80% of its letters; see mostly_caps).

    python sync_vault.py              # check everything, change nothing
    python sync_vault.py --refresh    # copy repo -> vault ONLY for STALE files without notes
    python sync_vault.py --push PATH  # after carrying a file's notes into the repo:
                                      # overwrite that one vault file from the repo
    python sync_vault.py --calibrate  # both poles, asserted; refuses to report if they fail

Comparison normalises line endings (vault copies may be CRLF, repo LF).
"""

import argparse
import datetime as _dt
import difflib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
import os

# Git exports GIT_INDEX_FILE, GIT_DIR and the like to a hook's children, and they outrank "git -C": a calibration repo would then
# write into the commit being made (CodAM, 2026-12-18). Every repo here is named explicitly, so drop them.
for _k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
    os.environ.pop(_k, None)
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

VAULT = Path(r"C:\yogurt-vaults\bom-reader")
REPOS = Path(r"C:\Users\bibleman\repos")
MIRRORED = ("atu-method", "readers-bofm")
HISTORY_DEPTH = 40
# m29 (Stan, 2026-11-30): Claude's working folders are not mirrored into Stan's
# reading vault. A vault file under one of these is reported CLAUDE-ONLY (it
# should not be there) and is never refreshed. The vault copies were moved out
# to C:\yogurt-vaults\_removed-from-bom-reader-2026-11-30\ (not deleted).
CLAUDE_ONLY = {"atu-method": (".archive", ".claude", "_old", "memories"),
               "readers-bofm": (".claude", "_archive")}


def norm(text: str) -> list:
    # splitlines + rstrip('\r'): survives CRLF, LF, and the '\r\r\n' that a
    # Windows text-mode write of '\r\n' produces (caught by calibration).
    lines = [l.rstrip("\r") for l in text.splitlines()]
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def mostly_caps(s: str) -> bool:
    """>=80% of letters uppercase and at least 3 letters. Not 'no lowercase at
    all': Stan's real notes carry citations like "CHAFE-1983, p. 322"."""
    letters = [c for c in s if c.isalpha()]
    return len(letters) >= 3 and sum(c.isupper() for c in letters) / len(letters) >= 0.8


_BRACKET = re.compile(r"\s*\[([^\]]*)\]")
_CAPS_RUN = re.compile(r"(?:\s*\b[A-Z][A-Z'’-]*\b[,;:?!]?){2,}")


def strip_spans(line: str) -> str:
    """Remove ALL-CAPS note-shaped spans, then normalise spacing. Applied to the
    repo line AND the vault line identically, so caps text that is genuinely in
    the repo (MUST NOT, [OURS], RFC 2119) cancels out and only additions remain."""
    line = _BRACKET.sub(lambda m: "" if mostly_caps(m.group(1)) else m.group(0), line)
    line = _CAPS_RUN.sub("", line)
    line = re.sub(r"\s+([.,;:?!)])", r"\1", line)
    return re.sub(r"\s+", " ", line).strip()


def notes_only(repo_lines: list, vault_lines: list):
    """If vault == repo + ALL-CAPS notes, return [(vault_line_no, note_text)]; else None."""
    sm = difflib.SequenceMatcher(a=repo_lines, b=vault_lines, autojunk=False)
    notes = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert":                     # whole new lines in the vault
            for k, line in enumerate(vault_lines[j1:j2]):
                if line.strip() and strip_spans(line):
                    return None
                if line.strip():
                    notes.append((j1 + k + 1, line.strip()))
            continue
        if tag == "replace" and (i2 - i1) == (j2 - j1):   # lines edited in place
            for k in range(i2 - i1):
                a, b = repo_lines[i1 + k], vault_lines[j1 + k]
                if strip_spans(a) != strip_spans(b):
                    return None
                added = [m.group(1) for m in _BRACKET.finditer(b)
                         if mostly_caps(m.group(1)) and m.group(0) not in a]
                added += [m.group(0).strip() for m in _CAPS_RUN.finditer(_BRACKET.sub("", b))
                          if m.group(0).strip() not in a]
                notes.append((j1 + k + 1, " | ".join(added) or "(caps edit)"))
            continue
        return None                             # deletions or reshaped text
    return notes


def strip_notes(repo_lines, vault_lines):
    """Vault text with note-shaped spans removed — used to match against history."""
    return [strip_spans(l) for l in vault_lines if not (l.strip() and not strip_spans(l))]


def history(repo: Path, rel: str) -> list:
    """Older committed versions of the file, newest first: [(sha, lines)]."""
    out = subprocess.run(["git", "-C", str(repo), "log", f"-{HISTORY_DEPTH}",
                          "--format=%h", "--", rel], capture_output=True, text=True)
    vers = []
    for sha in out.stdout.split():
        blob = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:{rel}"],
                              capture_output=True)
        if blob.returncode == 0:
            vers.append((sha, norm(blob.stdout.decode("utf-8", "replace"))))
    return vers


def classify(repo_file: Path, vault_file: Path, repo_root: Path, rel: str):
    if not repo_file.exists():
        return "REPO-MISSING", []
    r = norm(repo_file.read_text(encoding="utf-8", errors="replace"))
    v = norm(vault_file.read_text(encoding="utf-8", errors="replace"))
    if r == v:
        return "IN-SYNC", []
    notes = notes_only(r, v)
    if notes is not None:
        return ("NOTES", notes) if notes else ("IN-SYNC", [])   # whitespace-only diffs
    # Stale? Compare the vault (notes removed) against older committed versions.
    v_plain = strip_notes(r, v)
    for sha, old in history(repo_root, rel):
        n = notes_only(old, v)
        if [strip_spans(l) for l in old] == v_plain or n is not None:
            return ("STALE+NOTES" if n else "STALE"), (n or []) + [(0, f"matches repo @ {sha}")]
    return "DIFFERS", []


def scan():
    rows = []
    for name in MIRRORED:
        base = VAULT / name
        if not base.exists():
            continue
        for vf in sorted(base.rglob("*")):
            if not vf.is_file() or ".obsidian" in vf.parts or vf.suffix.lower() not in (".md", ".txt", ".json", ".py", ".csv"):
                continue
            rel = vf.relative_to(base).as_posix()
            if rel.split("/", 1)[0] in CLAUDE_ONLY.get(name, ()):
                rows.append((name, rel, "CLAUDE-ONLY", [], vf))
                continue
            state, notes = classify(REPOS / name / rel, vf, REPOS / name, rel)
            rows.append((name, rel, state, notes, vf))
    return rows


def calibrate() -> bool:
    if not shutil.which("git"):
        print("MISCALIBRATED: git is not on PATH, so the calibration cannot build its test repo")
        return False
    ok = True
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        # A hook's index must never reach the test repo below: run this file's own import with one set, and look for the drop.
        leak = subprocess.run([sys.executable, "-I", "-c", "import importlib.util, os, sys; s = importlib.util.spec_from_file_location('v', sys.argv[1]); "
                               "s.loader.exec_module(importlib.util.module_from_spec(s)); print(os.environ.get('GIT_INDEX_FILE'))", str(Path(__file__).resolve())],
                              env={**os.environ, "GIT_INDEX_FILE": str(td / "alternate.idx")}, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if leak.stdout.strip() != "None":
            print("MISCALIBRATED: a hook's GIT_INDEX_FILE reaches the calibration repo")
            return False
        repo, vault = td / "repo", td / "vault"
        repo.mkdir(); vault.mkdir()
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        f = repo / "a.md"
        f.write_text("line one\nthe old wording\nThe unit is not the atomic predication. It MUST NOT split [OURS].\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
        subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-q", "-m", "v1"], check=True)
        T = "The unit is not the atomic predication. It MUST NOT split [OURS].\n"
        f.write_text("line one\nthe new wording\n" + T, encoding="utf-8")
        subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-q", "-am", "v2"], check=True)
        cases = [
            ("line one\r\nthe new wording\r\n" + T.replace("\n", "\r\n"), "IN-SYNC"),
            ("line one [WHY IS THIS HERE?]\nthe new wording\n" + T, "NOTES"),
            ("line one\nTHOUGH THIS MIGHT OVERLAP\nthe new wording\n" + T, "NOTES"),
            # Stan's real shapes: a caps run before a full stop; a bracket with "p. 322"
            ("line one\nthe new wording\nThe unit is not the atomic predication THOUGH THESE MIGHT OFTEN OVERLAP, PRAGMATICALLY. "
             "It MUST NOT split [OURS].\n", "NOTES"),
            ("line one [NEED A CITATION; EITHER \"CHAFE-1983, p. 322,\" OR \"MY THEORY\"]\nthe new wording\n" + T, "NOTES"),
            ("line one\nthe old wording\n" + T, "STALE"),
            ("line one [CHECK THIS]\nthe old wording\n" + T, "STALE+NOTES"),
            ("line one\nthe new wording, edited by hand\n" + T, "DIFFERS"),
            # caps text that is ALREADY in the repo (MUST NOT, [OURS]) is not a note
            ("line one\nthe new wording\nThe unit is not the atomic predication. It MUST split [OURS].\n", "DIFFERS"),
        ]
        for text, want in cases:
            (vault / "a.md").write_bytes(text.encode("utf-8"))   # exact bytes, no newline translation
            got, _ = classify(f, vault / "a.md", repo, "a.md")
            good = got == want
            ok &= good
            print(f"  [{'PASS' if good else 'FAIL'}] {want:12} <- {text.strip()[:44]!r} (got {got})")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--push", metavar="PATH")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()

    print("calibration — every pole must pass before this tool may report")
    if not calibrate():
        print("MISCALIBRATED — refusing to report")
        return 1
    if a.calibrate:
        return 0

    if a.push:
        p = Path(a.push).resolve()
        for name in MIRRORED:
            root = (REPOS / name).resolve()
            if root in p.parents:
                rel = p.relative_to(root).as_posix()
                dst = VAULT / name / p.relative_to(root)
                # 2026-11-30 (phone sync): never overwrite something only the vault holds.
                # A copy carrying notes or unexplained edits is archived verbatim first;
                # a merely stale copy is just replaced.
                if dst.exists():
                    state, _ = classify(p, dst, root, rel)
                    if state in ("NOTES", "STALE+NOTES", "DIFFERS"):
                        stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
                        arch = REPOS / "atu-method" / ".archive" / "vault-notes" / name / f"{rel}.{stamp}.md"
                        arch.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(dst, arch)
                        print(f"archived the vault copy first ({state}) -> {arch}")
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, dst)
                same = norm(p.read_text(encoding="utf-8", errors="replace")) == \
                    norm(dst.read_text(encoding="utf-8", errors="replace"))
                print(f"pushed {name}/{p.relative_to(root).as_posix()} -> vault  verified={same}")
                return 0 if same else 1
        print(f"not under a mirrored repo: {p}")
        return 1

    rows = scan()
    counts = {}
    for name, rel, state, notes, vf in rows:
        counts[state] = counts.get(state, 0) + 1
    print(f"\nvault {VAULT}: {len(rows)} mirrored files — " +
          ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for name, rel, state, notes, vf in rows:
        if state == "IN-SYNC":
            continue
        print(f"\n  {state:12} {name}/{rel}")
        if state == "REPO-MISSING" and re.search(r"conflict|\(\d+\)\.md$|copy\.md$", rel, re.I):
            print("      ↳ looks like a SYNC CONFLICT COPY (phone/laptop edited the same file) — "
                  "compare it with the original before deleting either")
        for line, text in notes:
            print(f"      {'line ' + str(line) + ': ' if line else ''}{text[:160]}")

    if a.refresh:
        n = 0
        for name, rel, state, notes, vf in rows:
            if state == "STALE":            # never touch NOTES, STALE+NOTES or DIFFERS
                shutil.copy2(REPOS / name / rel, vf)
                n += 1
                print(f"refreshed {name}/{rel}")
        print(f"\nrefreshed {n} stale file(s); files with notes or unexplained differences left alone")
    return 0


if __name__ == "__main__":
    sys.exit(main())
