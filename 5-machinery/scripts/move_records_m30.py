#!/usr/bin/env python3
"""m30 (Stan, 2026-11-30): move the dated proposals, audits and the LLM-facing
project brief out of the live process folder into 4-process/records/, and
repoint every reference -- following .claude/skills/repoint-paths-safely.

Two reference forms are rewritten:
  A. markdown link targets ](...) -- resolved against the citing file, and
     recomputed if they land on a moved file (anchors kept);
  B. root-relative path tokens -- `4-process/<moved>` and
     `2-evidence/PROJECT-BRIEF-2026-08-08` with any `../` / `atu-method/` prefix,
     in prose, code spans and [[wikilinks]].
Inside the MOVED files, relative links are recomputed for the new depth.

NEVER rewritten (records name the world as it was): .archive/, _old/,
_archive/, private/03-sessions/, canon-index-receipts.md, 4-process/log.md
(derived; regenerated), *.jsonl. The theory wiki and meta-wiki are reported,
never edited (the wiki is write-protected from the field, m12).

    python move_records_m30.py --dry-run
    python move_records_m30.py
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPOS = Path(r"C:\Users\bibleman\repos")
HUB = REPOS / "atu-method"
NAMES = ["audit-linguistic", "audit-migration-cost", "audit-repo-architecture", "audit-web-design",
         "compounding-vs-additive", "draft-promotions-2026-08-07", "master-proposal-rebuild",
         "master-proposal-v2", "master-proposal-v3", "proposal-loop-1", "proposal-loop-2", "proposal-loop-3"]
MOVES = {f"4-process/{n}.md": f"4-process/records/{n}.md" for n in NAMES}
MOVES["2-evidence/PROJECT-BRIEF-2026-08-08.md"] = "4-process/records/PROJECT-BRIEF-2026-08-08.md"
ABS = {(HUB / o).resolve(): (HUB / n).resolve() for o, n in MOVES.items()}

SCOPE = [HUB] + [REPOS / r for r in ("readers-bofm", "readers-tanakh", "readers-gnt", "readers-lxx", "readers-vulgate")]
REPORT_ONLY = [Path.home() / "work" / "atu-nlp-wiki", Path.home() / "work" / "meta-wiki"]
EXT = {".md", ".py", ".json", ".yml", ".yaml", ".txt", ".js"}
NEVER_DIRS = {".git", ".archive", "_old", "_archive", "node_modules", ".venv", "books", "audio", ".obsidian", "data"}
NEVER_FILES = {"canon-index-receipts.md", "move_records_m30.py"}  # this file's calibration strings are fixtures
NEVER_REL = {"4-process/log.md", "private/03-sessions"}

name_alt = "|".join(re.escape(n) for n in NAMES)
B_PROC = re.compile(r"(?<![\w/-])((?:\.\./)*(?:atu-method/)?)4-process/(" + name_alt + r")(?=\.md|[\]|#)\s`'\"])")
B_BRIEF = re.compile(r"(?<![\w/-])((?:\.\./)*(?:atu-method/)?)2-evidence/(PROJECT-BRIEF-2026-08-08)(?=\.md|[\]|#)\s`'\"])")
LINK = re.compile(r"(\]\()(<?)([^)>\s]+)(>?)(\))")


def in_scope(p: Path) -> bool:
    if p.suffix.lower() not in EXT or p.name in NEVER_FILES or p.name.endswith(".jsonl"):
        return False
    parts = set(p.parts)
    if parts & NEVER_DIRS:
        return False
    for root in SCOPE + REPORT_ONLY:
        try:
            rel = p.relative_to(root).as_posix()
        except ValueError:
            continue
        return not any(rel == r or rel.startswith(r + "/") for r in NEVER_REL)
    return False


def rel_link(frm_dir: Path, target: Path) -> str:
    return Path(os.path.relpath(target, frm_dir)).as_posix()


def rewrite(text: str, file_now: Path, file_was: Path) -> str:
    """file_was: where the citing file lived when its relative links were written."""
    def link(m):
        tgt = m.group(3)
        if re.match(r"^(https?:|mailto:|#|~|/|[A-Za-z]:)", tgt):
            return m.group(0)
        path, _, anchor = tgt.partition("#")
        old_abs = (file_was.parent / path).resolve()
        new_abs = ABS.get(old_abs, old_abs)
        if new_abs == old_abs and file_now == file_was:
            return m.group(0)
        if not old_abs.exists() and old_abs not in ABS:
            return m.group(0)  # a link that was already broken stays as it was
        new = rel_link(file_now.parent, new_abs) + (f"#{anchor}" if anchor else "")
        return f"{m.group(1)}{m.group(2)}{new}{m.group(4)}{m.group(5)}"
    text = LINK.sub(link, text)
    text = B_PROC.sub(lambda m: f"{m.group(1)}4-process/records/{m.group(2)}", text)
    text = B_BRIEF.sub(lambda m: f"{m.group(1)}4-process/records/{m.group(2)}", text)
    return text


def calibrate() -> bool:
    H = HUB
    cases = [
        # known-good rewrites
        ("[a](../4-process/audit-linguistic.md#X)", H / "2-evidence/f.md", H / "2-evidence/f.md",
         "[a](../4-process/records/audit-linguistic.md#X)"),
        ("see `4-process/master-proposal-v3.md`", H / "00-start-here.md", H / "00-start-here.md",
         "see `4-process/records/master-proposal-v3.md`"),
        ("[[4-process/master-proposal-rebuild.md|W]]", H / "Pending-Decisions.md", H / "Pending-Decisions.md",
         "[[4-process/records/master-proposal-rebuild.md|W]]"),
        ("`atu-method/2-evidence/PROJECT-BRIEF-2026-08-08.md`", REPOS / "readers-bofm/CLAUDE.md", REPOS / "readers-bofm/CLAUDE.md",
         "`atu-method/4-process/records/PROJECT-BRIEF-2026-08-08.md`"),
        # a moved file's own link gains a level
        ("[f](../1-method/framework.md)", H / "4-process/records/proposal-loop-1.md", H / "4-process/proposal-loop-1.md",
         "[f](../../1-method/framework.md)"),
        # known-bad: must NOT change
        ("[l](lessons.md) and 4-process/lessons.md", H / "4-process/maturation-loops.md", H / "4-process/maturation-loops.md",
         "[l](lessons.md) and 4-process/lessons.md"),
        ("4-process/01-pipeline-and-gates.md", REPOS / "readers-bofm/CLAUDE.md", REPOS / "readers-bofm/CLAUDE.md",
         "4-process/01-pipeline-and-gates.md"),
        ("4-process/proposal-loop-10.md", H / "x.md", H / "x.md", "4-process/proposal-loop-10.md"),
    ]
    ok = True
    for src, now, was, want in cases:
        got = rewrite(src, now, was)
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {src[:60]!r} -> {got[:70]!r}" + ("" if good else f"  (want {want!r})"))
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    print("calibration — must pass before anything is moved")
    if not calibrate():
        print("MISCALIBRATED: refusing to run")
        return 1
    for o in MOVES:
        if not (HUB / o).exists():
            print(f"ABORT: {o} does not exist")
            return 1
    inv = {o: HUB / n for o, n in MOVES.items()}
    changes, report = {}, []
    for root in SCOPE + REPORT_ONLY:
        if not root.exists():
            continue
        for p in root.rglob("*"):
            if not p.is_file() or not in_scope(p):
                continue
            rp = p.resolve()
            was = rp
            now = ABS.get(rp, rp)
            if p.stat().st_size >= 5_000_000:
                continue
            try:
                t = p.read_text(encoding="utf-8", errors="strict")
            except UnicodeDecodeError:
                raw = p.read_bytes()
                if any(n.encode() in raw for n in NAMES + ["PROJECT-BRIEF-2026-08-08"]):
                    report.append(rp)  # not UTF-8 AND names a moved file: needs a human look
                continue
            new = rewrite(t, now, was)
            if new != t:
                if any(str(rp).startswith(str(r)) for r in REPORT_ONLY):
                    report.append(rp)
                else:
                    changes[rp] = new
    print(f"files to rewrite: {len(changes)}")
    for p in sorted(changes):
        print("   ", p)
    if report:
        print("REPORT ONLY (not edited — outside the field's write scope):")
        for p in report:
            print("   ", p)
    if a.dry_run:
        return 0
    # git mv first (stages the renames), then write contents at the NEW paths
    (HUB / "4-process" / "records").mkdir(exist_ok=True)
    for o, n in MOVES.items():
        subprocess.run(["git", "-C", str(HUB), "mv", o, n], check=True)
    for p, t in changes.items():
        target = ABS.get(p, p)
        target.write_text(t, encoding="utf-8")
    print(f"moved {len(MOVES)} files; rewrote {len(changes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
