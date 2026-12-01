#!/usr/bin/env python3
"""Is a reference work on disk? Answer from EVERY shelf, never from one.

WHY (2026-11-30). Three review agents reported "no Greek reference grammar on
disk" after searching only atu-nlp-wiki/raw/. BDF, Wallace, Robertson and Porter
were in work/koine-greek/raw/ all along; Runge was in Dropbox. Claude relayed the
negative into a decision (m32) and Stan started re-supplying books he already
had. A zero from a one-folder probe is the m23 failure ("a zero is a claim too"),
so this script is the only allowed answer to "is X on disk?" -- for Claude and
for any sub-agent spec that cites a source.

SHELVES: every work/*/raw, Zotero storage, Dropbox (whole), Desktop, Documents,
Downloads, the yogurt vaults. CALIBRATION: it must find BDF (Blass-1961) and
Quirk-1985 and must not find a phantom; otherwise it refuses to report.

    python find_reference.py blass wallace "allen.*greenough"
    python find_reference.py --list          # every reference-shaped file, all shelves
    python find_reference.py --calibrate
"""
import argparse
import re
import sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HOME = Path.home()
SHELVES = [*sorted((HOME / "work").glob("*/raw")), HOME / "Zotero" / "storage", HOME / "Dropbox",
           HOME / "Desktop", HOME / "Documents", HOME / "Downloads", Path(r"C:\yogurt-vaults")]
EXT = {".pdf", ".epub", ".djvu", ".mobi", ".azw3"}
SKIP = re.compile(r"[\\/](\.git|node_modules|\.venv|site-packages|\.obsidian)[\\/]", re.I)


def files():
    seen = set()
    for shelf in SHELVES:
        if not shelf.exists():
            continue
        for p in shelf.rglob("*"):
            # .txt counts only on raw/ shelves (public-domain grammars are fetched as text there)
            ok_ext = p.suffix.lower() in EXT or (p.suffix.lower() == ".txt" and "raw" in p.parts)
            if ok_ext and not SKIP.search(str(p)) and p.is_file():
                key = (p.name.lower(), p.stat().st_size)
                yield p, key in seen
                seen.add(key)


def search(patterns, catalog):
    rx = [re.compile(x, re.I) for x in patterns]
    return [(p, dup) for p, dup in catalog if any(r.search(p.name) or r.search(str(p.parent)) for r in rx)]


def calibrate(catalog) -> bool:
    ok = True
    for pat, want in (("blass|bdf", True), ("quirk", True), ("zz-phantom-grammar-zz", False)):
        got = bool(search([pat], catalog))
        ok &= got == want
        print(f"  [{'PASS' if got == want else 'FAIL'}] {pat!r} found={got} (want {want})")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("patterns", nargs="*", help="regexes matched against file and folder names")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()
    catalog = list(files())
    print(f"shelves: {sum(s.exists() for s in SHELVES)} searched · {len(catalog)} files")
    print("calibration — must pass before this tool may report")
    if not calibrate(catalog):
        print("MISCALIBRATED: refusing to report")
        return 1
    if a.calibrate:
        return 0
    hits = catalog if a.list else search(a.patterns, catalog)
    for p, dup in sorted(hits, key=lambda h: str(h[0]).lower()):
        print(f"  {p.stat().st_size / 2**20:8.1f} MB  {'(copy) ' if dup else ''}{p}")
    if a.patterns and not hits:
        print(f"  NOT FOUND on any of the {sum(s.exists() for s in SHELVES)} shelves: {a.patterns}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
