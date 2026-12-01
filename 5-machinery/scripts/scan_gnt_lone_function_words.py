#!/usr/bin/env python3
"""Class scan: live GNT lines that are a single closed-class word with no predicate
(the Matt 4:4 'Οὐκ' class — framework §2.1 forward closure fails: no predication).

Calibrated in-script before it may report:
  must find  Matt 4:4 line 15 'Οὐκ'
  must skip  Matt 4:4 line 14 'Γέγραπται·' (a one-word finite verb is a legitimate line)

    py -3 5-machinery/scripts/scan_gnt_lone_function_words.py [--list]
"""
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3] / "readers-gnt" / "data" / "text-files" / "v1.5" / "grk"
SIGNS = re.compile(r"[⸀⸁⸂⸃⸄⸅\[\]()·.,;:!?'’ʼ“”·;]")
CLOSED = set("""ου ουκ ουχ ουχι ουκετι μηκετι μη ουδε μηδε ουτε μητε ο η το οι αι τα τον την του της τω τη των τοις ταις τους τας
και δε γαρ ουν αλλα αλλ τε μεν ινα οτι ως ωστε ει εαν αν καθως εως πριν
εν εις εκ εξ απο απ αφ επι επ εφ προς δια δι κατα κατ καθ μετα μετ μεθ παρα παρ περι υπο υπ υφ υπερ αντι συν προ
ιδου ιδε ω ουαι ναι αμην""".split())


def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()


def scan():
    hits = []
    for f in sorted(ROOT.rglob("*.txt")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            b = SIGNS.sub("", line).strip()
            if b and not re.fullmatch(r"\d+:\d+", b) and len(b.split()) == 1 and strip_acc(b) in CLOSED:
                hits.append((f.relative_to(ROOT).as_posix(), n, line.strip()))
    return hits


def is_hit(line):
    b = SIGNS.sub("", line).strip()
    return bool(b) and not re.fullmatch(r"\d+:\d+", b) and len(b.split()) == 1 and strip_acc(b) in CLOSED


def main():
    # Calibrate on a FIXTURE, not on live text: the live must-find (Matt 4:4 'Οὐκ')
    # was itself the defect, and fixing it (readers-gnt R4, 2026-11-30) made a
    # live-anchored calibration fail. The fixture is the pre-fix Matt 4:4 shape.
    ok_find = is_hit("Οὐκ") and is_hit("⸀οὐ") and is_hit("Οὐχί,")
    ok_skip = not is_hit("Γέγραπται·") and not is_hit("4:4") and not is_hit("οὐκ ἦλθον καταλῦσαι")
    hits = scan()
    print(f"calibration (fixture): must-find lone negators {'PASS' if ok_find else 'FAIL'}; must-skip verb / ref / clause {'PASS' if ok_skip else 'FAIL'}")
    if not (ok_find and ok_skip):
        sys.exit("MISCALIBRATED — refusing to report")
    print(f"closed-class single-word lines: {len(hits)}")
    for w, c in Counter(strip_acc(SIGNS.sub("", h[2]).strip()) for h in hits).most_common():
        print(f"  {c:4}  {w}")
    if "--list" in sys.argv:
        for h in hits:
            print(f"  {h[0]}:{h[1]}  {h[2]}")


if __name__ == "__main__":
    main()
