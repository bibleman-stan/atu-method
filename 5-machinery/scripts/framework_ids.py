"""Stable rule IDs for 1-method/framework.md (consolidation plan v2, step 4; Stan 2026-12-04:
"there should be compounding improvement").

The framework was cited by line number (`l.80`) in about 360 live places across atu-method,
readers-bofm and atu-nlp-wiki, and every edit moved them. This tool:

  --tag        (one-time, valid only while framework.md equals PIN apart from tags) inserts an inline ID tag `{FW-...}` at the start of each rule's own line, at the
               pinned SHA's line numbers. No line is added or removed, so every existing
               `l.NN` cite still lands on the same text while citers migrate.
  --map        writes 2-evidence/framework-line-map.json: for every line at the pinned SHA, the ID
               of the rule that governs it (the nearest tagged line at or above it, inside the same
               numbered section). Citers rewrite `l.NN` to the ID with this map; archival files
               keep `l.NN` and are read as `l.NN@<PIN>`.
  --resolve N  prints the ID governing line N at the pinned SHA.
  --calibrate  asserts both poles (also run first by every other mode).

Headings are never tagged (45 anchor links target the §2.1 heading text).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HUB = Path(__file__).resolve().parents[2]
FW = HUB / "1-method" / "framework.md"
MAP = HUB / "2-evidence" / "framework-line-map.json"
PIN = "01185edbff7aca33e3aa0069b392806c4a48e7ce"     # framework.md before tagging (w110, 2026-12-04)
TAG = re.compile(r"\{(?P<id>FW-[A-Z0-9]+(?:-[A-Z0-9]+)*)\} ")

# line at PIN -> ID. Granularity: one ID per rule a citer names (a bar, a seam, a default, a
# weight, a class), not per sub-bullet; a sub-bullet is governed by the rule above it.
IDS = {
    24: "FW-SEAM", 25: "FW-SEAM-SA", 29: "FW-SEAM-SA-SERIES", 33: "FW-SEAM-SG-RETIRED",
    34: "FW-SEAM-SB", 35: "FW-SEAM-SC", 41: "FW-SEAM-SD", 42: "FW-SEAM-SE", 43: "FW-SEAM-SF",
    44: "FW-SEAM-SH", 67: "FW-SEAM-NOPUNCT", 69: "FW-ADDRESS",
    70: "FW-GUARD", 72: "FW-BARS", 73: "FW-BAR-LINEEND", 74: "FW-BAR-AUX", 75: "FW-BAR-COMP",
    76: "FW-BAR-ADJCOMP", 77: "FW-BAR-CORREL", 78: "FW-BAR-CLEFT", 79: "FW-BAR-NP",
    80: "FW-BAR-REL", 82: "FW-BAR-CLOSURE", 84: "FW-GUARD-BC", 86: "FW-RBARS",
    87: "FW-RBAR-SHAREDAUX", 88: "FW-RBAR-SUBJ", 89: "FW-RBAR-AICTP", 90: "FW-RBAR-LONE",
    91: "FW-RBAR-FLOOR", 92: "FW-RBAR-OURS", 94: "FW-GUARD-SENT",
    95: "FW-ACT", 104: "FW-MOT", 105: "FW-MOT-D3", 106: "FW-MOT-D4", 112: "FW-MOT-D5",
    113: "FW-MOT-SCSF", 114: "FW-MOT-REF", 115: "FW-WT", 122: "FW-WT-OURS",
    123: "FW-WT-SAMEEVENT", 124: "FW-WT-N3", 125: "FW-WT-SUBJ", 126: "FW-WT-SHAREDAUX",
    140: "FW-WT-PAIR", 141: "FW-CF", 142: "FW-CF-CONT", 149: "FW-CALIB", 150: "FW-WITNESS",
    152: "FW-SIZE", 155: "FW-SIZE-JDSIGNS", 159: "FW-SIZE-FRAMECOUNT", 160: "FW-SIZE-BAND", 161: "FW-SIZE-OUTER",
    162: "FW-REVIEW", 169: "FW-GAUGE", 181: "FW-KEEP", 183: "FW-KEEP-JD", 185: "FW-KEEP-CEIL",
    186: "FW-KEEP-GOLD", 187: "FW-KEEP-R7", 188: "FW-SIZE-FORMULAS", 192: "FW-KEEP-SCOPE",
    196: "FW-BASIS", 204: "FW-W66", 212: "FW-W71",
    218: "FW-GUARD-STATUS", 224: "FW-REL-W47", 229: "FW-SERIES-W48", 234: "FW-TEST-FWD",
    236: "FW-TEST-BWD", 240: "FW-ASYM", 245: "FW-PERFORMATIVE", 247: "FW-QUOTE",
    249: "FW-REL-BIND", 251: "FW-REASON", 253: "FW-ALLOW", 263: "FW-CLASS", 265: "FW-CLASS-0",
    266: "FW-CLASS-1", 275: "FW-CAND-PERIOD", 282: "FW-CAND-REITSUBJ", 293: "FW-PUNCT",
    303: "FW-MARKER", 312: "FW-MARKER-REG", 314: "FW-DEFAULT", 316: "FW-MARKER-A1",
}
# a list marker or quote prefix the tag goes after: "  - ", "1. ", "> - ", ">   - ", or none
LEAD = re.compile(r"^(?P<lead>(?:>\s*)?\s*(?:[-*]\s+|\d+\.\s+)?)")


def pinned_lines():
    out = subprocess.run(["git", "-C", str(HUB), "show", f"{PIN}:1-method/framework.md"],
                         capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        sys.exit(f"FAIL: cannot read framework.md at {PIN[:7]}")
    return out.stdout.split("\n")


def tag_line(line, rid):
    if TAG.search(line):
        return line
    m = LEAD.match(line)
    return line[:m.end()] + "{" + rid + "} " + line[m.end():]


def section_starts(lines):
    return [i + 1 for i, ln in enumerate(lines) if re.match(r"^#{2,3} ", ln)]


def eff_indent(line):
    """Indent after any quote marker; a list item counts one deeper than a paragraph at its indent,
    so a list under a tagged paragraph is that paragraph's child."""
    s = line[1:] if line.startswith(">") else line
    raw = len(s) - len(s.lstrip())
    return raw + (1 if re.match(r"\s*(?:[-*]\s+|\d+\.\s+)", s) else 0)


def build_map(lines):
    """Each line is governed by its own tag, else by the nearest tagged line above it that it is
    nested under (a sibling or shallower line ends a tag's reach; a heading resets)."""
    gov, stack = {}, []
    for n in range(1, len(lines) + 1):
        ln = lines[n - 1]
        if re.match(r"^#{1,6} ", ln):
            stack = []
            continue
        if ln.strip() and ln.strip() != ">":
            e = eff_indent(ln)
            while stack and stack[-1][0] >= e:
                stack.pop()
            if n in IDS:
                stack.append((e, IDS[n]))
        if stack:
            gov[n] = stack[-1][1]
    return gov


def calibrate(lines):
    ok = True
    checks = []
    # must-find: the bars resolve to their own IDs; a wrapped sub-bullet resolves to its rule
    gov = build_map(lines)
    checks.append(("l.75 -> FW-BAR-COMP", gov.get(75) == "FW-BAR-COMP"))
    checks.append(("l.80 -> FW-BAR-REL", gov.get(80) == "FW-BAR-REL"))
    checks.append(("l.27 (S-a sub-bullet) -> FW-SEAM-SA", gov.get(27) == "FW-SEAM-SA"))
    checks.append(("l.183 -> FW-KEEP-JD", gov.get(183) == "FW-KEEP-JD"))
    checks.append(("l.29 -> FW-SEAM-SA-SERIES", gov.get(29) == "FW-SEAM-SA-SERIES"))
    checks.append(("l.32 (sibling after the series bullet) -> FW-SEAM-SA", gov.get(32) == "FW-SEAM-SA"))
    checks.append(("l.219 (quoted list under the status note) -> FW-GUARD-STATUS", gov.get(219) == "FW-GUARD-STATUS"))
    checks.append(("l.168 (untagged sibling after FW-REVIEW) -> FW-SIZE", gov.get(168) == "FW-SIZE"))
    checks.append(("l.155 -> FW-SIZE-JDSIGNS", gov.get(155) == "FW-SIZE-JDSIGNS"))
    # must-not: a heading is never tagged; a line before the first ID of its section maps to nothing
    checks.append(("no ID on a heading", all(not lines[n - 1].startswith("#") for n in IDS)))
    checks.append(("l.20 (§2 heading) unmapped", 20 not in gov))
    # every tagged line is non-empty at PIN, and tagging moves no line
    checks.append(("all ID lines non-empty", all(lines[n - 1].strip() for n in IDS)))
    t = [tag_line(ln, IDS[i + 1]) if i + 1 in IDS else ln for i, ln in enumerate(lines)]
    checks.append(("tagging keeps the line count", len(t) == len(lines)))
    checks.append(("untagging restores PIN exactly", [TAG.sub("", x) for x in t] == lines))
    checks.append(("every ID governs its own line", all(gov.get(n) == i for n, i in IDS.items())))
    checks.append(("IDs unique", len(set(IDS.values())) == len(IDS)))
    for name, good in checks:
        print(f"  [{'PASS' if good else 'FAIL'}] {name}")
        ok &= good
    return ok


def main():
    lines = pinned_lines()
    if not calibrate(lines):
        sys.exit("FAIL calibration: refusing to act")
    arg = sys.argv[1] if len(sys.argv) > 1 else "--calibrate"
    if arg == "--tag":
        now = FW.read_text(encoding="utf-8").split("\n")
        if [TAG.sub("", x) for x in now] != lines:
            sys.exit("FAIL: framework.md has changed since PIN (other than tags); re-pin first")
        new = [tag_line(ln, IDS[i + 1]) if i + 1 in IDS else ln for i, ln in enumerate(now)]
        FW.write_text("\n".join(new), encoding="utf-8")
        print(f"tagged {sum(1 for a, b in zip(now, new) if a != b)} lines; line count {len(new)} (PIN {len(lines)})")
    elif arg == "--map":
        gov = build_map(lines)
        MAP.write_text(json.dumps({"pin": PIN, "file": "1-method/framework.md",
                                   "about": "line at pin -> governing rule ID (framework_ids.py). Rewrite live `l.NN` cites to the ID; archival cites stay and read as l.NN@pin.",
                                   "lines": {str(k): v for k, v in gov.items()}}, indent=1), encoding="utf-8")
        print(f"wrote {MAP.relative_to(HUB)}: {len(gov)} lines mapped to {len(set(gov.values()))} IDs")
    elif arg == "--resolve":
        n = int(re.sub(r"\D", "", sys.argv[2]))
        print(build_map(lines).get(n, "(no rule: section prose or outside §2-§2.2)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
