"""Fetch, or verify, the DISRPT 2025 shared-task data at its pinned commit.

39 discourse-segmentation and relation datasets in 16 languages (the 2025 overview).
Stan, 2026-12-18, relayed by atu-nlp-wiki: "definitely we want all the datasets and
materials needed to make the readers project successful". Notes:
2-evidence/external-disrpt.md.

Lives in ../biblical-corpora/disrpt-2025 as a plain clone, never committed to a public
repository. Four datasets ship without text and need licensed LDC source files that we do
not hold (NO_TEXT below); they keep their structure only. The two GUM-based sets ship with
their Reddit documents blanked; `--restore-gum` fills them in using DISRPT's own
utils/process_underscore_2025.py (Stan accepted Reddit's non-commercial terms 2026-12-18).

Usage:  py -3 -I 5-machinery/scripts/fetch_disrpt.py                # clone if missing, then verify
        py -3 -I 5-machinery/scripts/fetch_disrpt.py --verify       # verify only
        py -3 -I 5-machinery/scripts/fetch_disrpt.py --restore-gum  # restore GUM's Reddit text, then verify
"""
import re
import subprocess
import sys
from pathlib import Path

URL = "https://github.com/disrpt/sharedtask2025.git"
PIN = "502127398142a368840d0bde79aa5c6dec0ab642"   # 2026-03-18, fetched 2026-12-18
DEST = Path(__file__).resolve().parents[2].parent / "biblical-corpora" / "disrpt-2025"
NO_TEXT = {"eng.pdtb.pdtb", "eng.rst.rstdt", "tur.pdtb.tdb", "zho.pdtb.cdtb"}   # LDC-licensed text
GUM_SETS = ("eng.erst.gum", "eng.pdtb.gum")


def tokens(dataset: str) -> tuple:
    total = blank = 0
    for f in (DEST / "data" / dataset).glob("*.conllu"):
        for line in f.open(encoding="utf-8"):
            if re.match(r"^\d+\t", line):
                total += 1
                if set(line.split("\t")[1]) == {"_"}:
                    blank += 1
    return total, blank


def calibrate() -> None:
    """Must-find: an LDC set is almost entirely blank. Must-not: a free set (GENTLE) has text."""
    t, b = tokens("eng.rst.rstdt")
    assert t and b / t > 0.9, f"must-find: eng.rst.rstdt should be blank, got {b} of {t}"
    t, b = tokens("eng.erst.gentle")
    assert t and b == 0, f"must-not: eng.erst.gentle should have its text, got {b} blank of {t}"


def main() -> int:
    if "--verify" not in sys.argv and not DEST.exists():
        subprocess.run(["git", "clone", URL, str(DEST)], check=True, stdin=subprocess.DEVNULL)
        subprocess.run(["git", "-C", str(DEST), "checkout", PIN], check=True, stdin=subprocess.DEVNULL)
    if not DEST.exists():
        print(f"missing: {DEST}")
        return 1
    if "--restore-gum" in sys.argv:
        for c in GUM_SETS:
            subprocess.run([sys.executable, "process_underscore_2025.py", "-c", c, "-m", "add"],
                           cwd=DEST / "utils", check=True, stdin=subprocess.DEVNULL)
    head = subprocess.run(["git", "-C", str(DEST), "rev-parse", "HEAD"], capture_output=True, text=True,
                          stdin=subprocess.DEVNULL).stdout.strip()
    calibrate()
    sets = sorted(p.name for p in (DEST / "data").iterdir() if p.is_dir())
    print(f"DISRPT 2025 at {DEST} - HEAD {head[:12]} ({'pinned' if head == PIN else 'NOT the pin'}), {len(sets)} datasets")
    ok = head == PIN and len(sets) == 39
    for c in sorted(NO_TEXT) + list(GUM_SETS):
        t, b = tokens(c)
        state = "no text (LDC)" if c in NO_TEXT else ("Reddit restored" if b <= 1 else f"Reddit blank ({b} words)")
        print(f"  {c:16s} tokens {t:>9,}  blank {b:>9,}  {state}")
    print("ok" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
