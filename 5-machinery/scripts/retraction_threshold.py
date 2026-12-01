#!/usr/bin/env python3
"""Count retraction sub-patterns cross-corpus and report 3-strike candidates.

WHY THIS EXISTS. The retraction protocol promotes a sub-pattern to
`memories/feedback_three_anti_default_factors.md` on 3 strikes under a shared
factor + sub-pattern. Each reader repo tracks its own counts by hand, and
readers-gnt's own note says the obvious thing: "cross-corpus alignment via the
sibling logs may narrow or rename them before promotion." Nobody had done that
count, so `loop_health` reported "31 entries, zero promotions" and left the
threshold question unanswerable from the number alone.

TWO WAYS TO GET THIS WRONG, both hit on the first attempt:

1. DOUBLE-COUNTING. Five entries dated 2026-05-17 appear verbatim in all three
   repos — one retraction event, logged three times. Counting rows makes a
   single event look like an instant 3-strike. Entries are therefore deduped on
   (date, title) before counting.

2. TRUNCATED NAMES. A first pass cut sub-patterns at the first hyphen, turning
   "rhetorical-figure smuggling" into "rhetorical" and merging it with anything
   else starting the same way. Every apparent 3-strike was an artifact. Names
   are now taken whole, to end of line.

    python retraction_threshold.py
    python retraction_threshold.py --calibrate
"""

import argparse
import collections
import os
import re
import sys
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPOS = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))
LOGS = ["readers-bofm", "readers-gnt", "readers-tanakh", "atu-method"]
THRESHOLD = 3

ENTRY = re.compile(r"^### (.+)$", re.M)
FACTOR = re.compile(r"\*\*Factor:\*\*\s*(.+)")
# To END OF LINE. Hyphens are part of sub-pattern names, not delimiters.
SUBPAT = re.compile(r"\*\*Sub-pattern:\*\*\s*(.+)")


def parse(repo: str):
    """Yield (repo, date, title, factor, subpattern) per entry."""
    for rel in ("2-evidence/retraction-log.md", "retraction-log.md"):
        p = os.path.join(REPOS, repo, rel)
        if os.path.exists(p):
            break
    else:
        return
    text = open(p, encoding="utf-8", errors="replace").read()
    if "## Retractions" not in text:
        return
    body = text.split("## Retractions", 1)[1]
    body = re.split(r"^## ", body, flags=re.M)[0]
    parts = re.split(r"^### ", body, flags=re.M)[1:]
    for blk in parts:
        head = blk.splitlines()[0].strip()
        m = re.match(r"(\d{4}-\d{2}-\d{2})\s*—\s*(.+)", head)
        date, title = (m.group(1), m.group(2)) if m else ("?", head)
        f = FACTOR.search(blk)
        s = SUBPAT.search(blk)
        fac = f.group(1).strip() if f else "(unclassified)"
        sub = s.group(1).strip() if s else "(unclassified)"
        # A sub-pattern line reads "name — gloss" or "name (gloss)". Keep the
        # NAME. Split only on the em-dash separator, never on hyphens, then drop
        # a trailing parenthetical.
        #
        # THIS NORMALISATION DECIDES THE ANSWER. Without the parenthetical strip,
        # "rhetorical-figure smuggling" and "rhetorical-figure smuggling
        # (treating a rhetorical pattern...)" count as two different sub-patterns
        # and the tally reports 0 at threshold. With it, they are one pattern at
        # 3. It does NOT merge different names: "new-rule reflex" (2) and
        # "new-rule reflex over uniform-application" (1) stay separate, as do
        # "grammatical-pattern-as-rule-source" and "... compression". Whether
        # those are one sub-pattern is a judgment, not normalisation. (Corrected
        # 2026-11-30; this comment used to claim new-rule reflex merged to 3.)
        # The glosses are commentary, not
        # identity, so they are stripped -- but a reader should know the count is
        # sensitive to this and check the names below before trusting a promotion.
        yield (repo, date, title, normalize(fac, is_factor=True), normalize(sub))


def normalize(raw: str, is_factor: bool = False) -> str:
    """The ONE normaliser -- parse() and calibrate() both call it, so the
    calibration exercises the code that counts (2026-11-30; before, calibrate()
    re-implemented the em-dash split and never touched the parenthetical strip)."""
    s = raw.strip()
    if not is_factor:
        s = re.split(r"\s+—\s+", s)[0].strip()
    return re.sub(r"\s*\(.*$", "", s).strip()


def tally(rows):
    """rows: (repo, date, title, factor, sub). A strike is a distinct EVENT
    (date + title), not a log row (m10): the same retraction cascaded into three
    repos counts once."""
    seen, distinct = set(), []
    dupes = collections.defaultdict(list)
    for repo, date, title, fac, sub in rows:
        key = (date, title)
        dupes[key].append(repo)
        if key in seen:
            continue
        seen.add(key)
        distinct.append((date, title, fac, sub))
    return distinct, collections.Counter((f, s) for _, _, f, s in distinct), dupes


PROMOTED_RE = re.compile(r"^## \d{4}-\d{2}-\d{2}\s*—\s*DISCIPLINE PROMOTED\s*—\s*(.+?)\s*$", re.M)


def promoted() -> set:
    """Sub-patterns already promoted (a DISCIPLINE PROMOTED block in any log),
    so the report stops flagging them as due."""
    out = set()
    for repo in LOGS:
        for rel in ("2-evidence/retraction-log.md", "retraction-log.md"):
            path = os.path.join(REPOS, repo, rel)
            if os.path.exists(path):
                out |= {normalize(m) for m in PROMOTED_RE.findall(open(path, encoding="utf-8", errors="replace").read())}
                break
    return out


def calibrate() -> bool:
    ok = True
    cases = [
        ("**Sub-pattern:** rhetorical-figure smuggling — breath as a gate",
         "rhetorical-figure smuggling", "hyphenated name survives; em-dash gloss dropped"),
        ("**Sub-pattern:** surface-evidence-overweight",
         "surface-evidence-overweight", "multi-hyphen name survives whole"),
        ("**Sub-pattern:** new-rule reflex over uniform-application",
         "new-rule reflex over uniform-application", "spaces and hyphens both survive"),
    ]
    cases += [
        ("**Sub-pattern:** rhetorical-figure smuggling (treating a rhetorical pattern as a licence)",
         "rhetorical-figure smuggling", "parenthetical gloss stripped (decides the m27 count)"),
    ]
    for line, want, why in cases:
        m = SUBPAT.search(line)
        got = normalize(m.group(1)) if m else None
        hit = got == want
        ok &= hit
        print(f"  [{'PASS' if hit else 'FAIL'}] {why}", file=sys.stderr)
        if not hit:
            print(f"        got {got!r}", file=sys.stderr)
    # tally poles: one event logged in two repos counts ONCE; different names never merge
    rows = [("bofm", "2026-04-19", "A", "A", "x"), ("gnt", "2026-04-19", "A", "A", "x"),
            ("bofm", "2026-04-23", "B", "A", "x"),
            ("bofm", "2026-05-14", "C", "B", "new-rule reflex"),
            ("gnt", "2026-05-15", "D", "B", "new-rule reflex over uniform-application")]
    _, counts, _ = tally(rows)
    for (key, want, why) in [(("A", "x"), 2, "cascaded copy of one event counts once"),
                             (("B", "new-rule reflex"), 1, "different names are not merged (known-bad guard)")]:
        hit = counts.get(key) == want
        ok &= hit
        print(f"  [{'PASS' if hit else 'FAIL'}] {why} (got {counts.get(key)}, want {want})", file=sys.stderr)
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--calibrate", action="store_true")
    args = ap.parse_args()

    if args.calibrate:
        print("calibration -- sub-pattern names keep their hyphens", file=sys.stderr)
        ok = calibrate()
        print("\nCALIBRATED" if ok else "\nMISCALIBRATED", file=sys.stderr)
        return 0 if ok else 1
    if not calibrate():
        print("MISCALIBRATED -- refusing to report", file=sys.stderr)
        return 1

    rows = [r for repo in LOGS for r in parse(repo)]
    distinct, counts, dupes = tally(rows)
    done = promoted()
    shared = {k: v for k, v in dupes.items() if len(v) > 1}

    print(f"\n    rows across all logs      : {len(rows)}")
    print(f"    distinct retractions      : {len(distinct)}")
    print(f"    logged in >1 repo         : {len(shared)}"
          f"  (one event, {sum(len(v) for v in shared.values())} rows)")
    print(f"\n    sub-pattern counts (deduped), threshold = {THRESHOLD}:\n")
    hits = 0
    for (f, s), n in counts.most_common():
        due = n >= THRESHOLD and s not in done
        flag = "   <== AT THRESHOLD" if due else ("   (promoted)" if s in done else "")
        hits += due
        print(f"      {n}  [{f}] {s}{flag}")
    print(f"\n    sub-patterns at or over threshold and not yet promoted: {hits}")
    if not hits:
        print("    Nothing is due: every sub-pattern that reached the threshold has")
        print("    been promoted, and no other has recurred often enough.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
