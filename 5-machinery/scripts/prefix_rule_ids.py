#!/usr/bin/env python3
"""Apply the m76/m77 corpus prefix to rule IDs in live docs (Stan 2026-12-01:
"it's a cognitive aid for ME, not you"; form BOFM-R11, GNT-R11, TNK-JM154,
HEB-B5, GRK-G1, LXX-B5).

    python prefix_rule_ids.py --family tnk <file-or-glob> ...   # dry run: counts + samples
    python prefix_rule_ids.py --family tnk --apply <...>
    python prefix_rule_ids.py --calibrate

Only UNAMBIGUOUS families are handled here — a family whose bare form belongs
to exactly one corpus everywhere it is written:
    tnk : JM154, JM103e, JM-oath-formula            -> TNK-JM...
Families whose bare form is shared (R11 is BoFM in one file and GNT in the
next) need a per-mention call and are NOT handled by this script.

Never touched: fenced code blocks, an ID already prefixed (idempotent), an ID
inside a path or filename. Records are the caller's job to exclude (logs,
transcripts, archives, dated records): pass live docs only.
"""
import argparse
import glob
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FAMILIES = {
    # (?<![\w./-]) : not already prefixed (TNK-JM), not inside a path or word
    "tnk": (re.compile(r"(?<![\w./\\-])(?=JM(?:\d{1,3}[a-z]?(?![A-Za-z])|-[a-z]))"), "TNK-"),
}
FENCE = re.compile(r"^\s*(```|~~~)")


def prefix_text(text, family):
    rx, pre = FAMILIES[family]
    out, n, in_fence = [], 0, False
    for line in text.split("\n"):
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        new, k = rx.subn(pre, line)
        out.append(new)
        n += k
    return "\n".join(out), n


def calibrate():
    cases = [
        ("### JM154-verbless-clause-nucleus", "### TNK-JM154-verbless-clause-nucleus"),
        ("| JM103e | validate_x.py |", "| TNK-JM103e | validate_x.py |"),
        ("see `JM-oath-formula` and JM177.", "see `TNK-JM-oath-formula` and TNK-JM177."),
        ("already TNK-JM154 stays", "already TNK-JM154 stays"),           # idempotent
        ("path canon/JM154.md stays", "path canon/JM154.md stays"),       # inside a path
        ("JMX and JMP are not IDs", "JMX and JMP are not IDs"),           # not the family
        ("```\n### JM13-maqqef-group\n```", "```\n### JM13-maqqef-group\n```"),  # fenced code
    ]
    ok = True
    for src, want in cases:
        got, _ = prefix_text(src, "tnk")
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {src.splitlines()[0][:50]!r} -> {got.splitlines()[-1][:60]!r}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--family", choices=sorted(FAMILIES))
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()
    if not calibrate():
        print("prefix_rule_ids MISCALIBRATED — refusing to run")
        return 2
    if a.calibrate:
        return 0
    if not a.family or not a.paths:
        ap.error("--family and at least one path are required")
    files = sorted({p for g in a.paths for p in glob.glob(g, recursive=True)})
    total = 0
    for f in files:
        raw = Path(f).read_bytes().decode("utf-8")
        crlf = "\r\n" in raw
        text = raw.replace("\r\n", "\n")
        new, n = prefix_text(text, a.family)
        if not n:
            continue
        total += n
        print(f"{n:5}  {f}")
        if a.apply:
            Path(f).write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
    print(f"{'applied' if a.apply else 'dry run'}: {total} prefixes in {len(files)} files scanned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
