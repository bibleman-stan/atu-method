"""Layout-outlier detector for the live BoFM (consistency, not correctness).

For each word in a closed list of linking adverbs, count how often its occurrences
in the published books open a line (after at most a coordinator / yea / behold)
versus sit mid-line. Where one layout holds >= THRESH of the word's occurrences, list
the minority instances: the same construction laid out against the corpus's own
practice. A review list for atu-method's read, never a rule: each hit is situated
against canon before anything is changed.

Why: Stan, 2026-12-04, on 1 Ne 2:16 "being exceedingly young, nevertheless being large
in stature" ("I already pointed this out ... in 1 Ne 1:1; you should have picked up on
that"). 171 of 175 live "nevertheless" open their line; 2:16 was the outlier, found by a
scan over the construction that nobody ran after the 1:1 flag.

Calibrated in-script: must list 1 Ne 2:16's "nevertheless"; must not list 1 Ne 1:1's.
Usage: python -I 5-machinery/scripts/bofm_layout_outliers.py [books_dir]
"""
import glob
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

WORDS = ["nevertheless", "notwithstanding", "wherefore", "therefore", "moreover",
         "howbeit", "insomuch", "inasmuch", "nonetheless", "furthermore"]
LEAD_OK = {"", "and", "but", "yea", "behold", "and behold", "but behold", "yet", "for", "now", "o"}
THRESH = 0.85
DEFAULT_DIR = Path(__file__).resolve().parents[3] / "readers-bofm" / "books"


def scan(books_dir):
    hits = defaultdict(list)                      # word -> [(where, ref, line)]
    for f in sorted(glob.glob(os.path.join(books_dir, "*.html"))):
        t = open(f, encoding="utf-8").read()
        bk = os.path.basename(f)[:-5]
        for m in re.finditer(r'<span class="verse-num">([0-9]+:[0-9]+)</span>(.*?)</div>', t, re.S):
            lines = [re.sub(r"<[^>]+>", "", x)
                     for x in re.findall(r'class="line">(.*?)</span>\s*\n', m.group(2))]
            for ln in lines:
                for w in WORDS:
                    for mm in re.finditer(rf"\b{w}\b", ln, re.I):
                        pre = re.sub(r"[^\w\s]", " ", ln[:mm.start()]).split()
                        where = "initial" if " ".join(pre).lower() in LEAD_OK else "mid"
                        hits[w].append((where, f"{bk} {m.group(1)}", ln.strip()))
    return hits


def outliers(hits):
    out = {}
    for w, rows in hits.items():
        n = len(rows)
        ini = sum(1 for r in rows if r[0] == "initial")
        for major in ("initial", "mid"):
            k = ini if major == "initial" else n - ini
            if n >= 10 and k / n >= THRESH and k < n:
                out[w] = (major, k, n, [r for r in rows if r[0] != major])
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    d = sys.argv[1] if len(sys.argv) > 1 else str(DEFAULT_DIR)
    res = outliers(scan(d))
    refs = {(w, r[1]) for w, v in res.items() for r in v[3]}
    if ("nevertheless", "1nephi 2:16") not in refs or ("nevertheless", "1nephi 1:1") in refs:
        print("CALIBRATION FAILED (must list 1 Ne 2:16, must not list 1 Ne 1:1); refusing to report")
        return 2
    print("calibration: ok")
    for w, (major, k, n, rows) in sorted(res.items()):
        print(f"== {w}: {k}/{n} {major}; {len(rows)} against practice")
        for _, ref, ln in rows:
            print(f"   {ref}: {ln[:150]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
