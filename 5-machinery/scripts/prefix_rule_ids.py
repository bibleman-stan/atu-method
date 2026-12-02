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
    # Hebrew binding rules B1-B15+. NOT unambiguous corpus-wide (B1-B5 also name
    # M4 subject shapes and canon-index work items): run it only on files whose
    # bare B-IDs are all Hebrew rules, and hand-correct any line that is not.
    "heb": (re.compile(r"(?<![\w./\\§-])(?=B\d{1,2}(?![\w]))"), "HEB-"),
}
# Greek binding rules are written §G1; the § is part of the old spelling and is
# replaced, not kept (§G1 -> GRK-G1). Plain G1 names other things (Tanakh
# backward-compat labels, BoFM gates) and is never touched.
GRK = re.compile(r"(?<![\w./\\-])§G(?=\d{1,2}(?![\w]))")
FENCE = re.compile(r"^\s*(```|~~~)")

# GNT (ported from readers-bofm prefix_bofm_rule_ids.py, 53d61ba): the R family
# is shared with BoFM, so a line that names another corpus is HELD for a hand
# call, never changed. Suffix forms move to the front.
GNT_SUFFIX = [
    (re.compile(r"(?<![\w./\\-])M4-GNT-(\d+)(?![\w-])"), r"GNT-M4-\1"),
    (re.compile(r"(?<![\w./\\-])R(\d{1,2}[a-z]?)-GNT(?![\w-])"), r"GNT-R\1"),
    (re.compile(r"(?<![\w./\\-])R28-?ext(?![\w-])"), r"GNT-R28-ext"),
]
GNT_R = re.compile(r"(?<![\w./\\-])R(\d{1,2}[a-z]?)(?![\w-])")
GNT_OTHER = re.compile(r"\b(BoFM|BOFM|Book of Mormon|Hebrew|Tanakh|TNK|LXX|Vulgate|Latin|readers-bofm|"
                       r"readers-tanakh|bofm|tanakh|Nephi|Ne|Alma|Mosiah|Hel|Helaman|Ether|Moroni|Mormon|"
                       r"Jacob|Enos|Jarom|Omni|EME|KJV)\b")


def gnt_line(line):
    new, k = line, 0
    for rx, rep in GNT_SUFFIX:
        new, j = rx.subn(rep, new)
        k += j
    new, j = GNT_R.subn(r"GNT-R\1", new)
    return new, k + j


# BoFM, the mirror of GNT (m76 atu-method slice): for a file whose folder names
# BoFM (2-evidence/scholarship/bofm/). Suffix forms that carry their own corpus
# convert anywhere; a bare R gets BOFM-; a line naming another corpus is HELD.
BOFM_SUFFIX = [(re.compile(r"(?<![\w./\\-])M4-BoFM-(\d+)(?![\w-])"), r"BOFM-M4-\1"),
               (re.compile(r"(?<![\w./\\-])R(\d{1,2}[a-z]?)-BoFM(?![\w-])"), r"BOFM-R\1")] + GNT_SUFFIX
BOFM_OTHER = re.compile(r"\b(GNT|Greek|readers-gnt|Macula|SBLGNT|N1904|Hebrew|Tanakh|TNK|LXX|Vulgate|Latin|"
                        r"readers-tanakh|Matt|Mark|Luke|John|Acts|Rom|Cor|Gal|Eph|Phil|Col|Heb|Jas|Rev)\b"
                        r"|[Ͱ-Ͽἀ-῿֐-׿]")


def bofm_line(line):
    new, k = line, 0
    for rx, rep in BOFM_SUFFIX:
        new, j = rx.subn(rep, new)
        k += j
    new, j = GNT_R.subn(r"BOFM-R\1", new)
    return new, k + j


# A filename is never an ID (2026-12-01: "[R1.md](R1.md)" became "BOFM-R1.md",
# breaking links): every filename token is masked before a family runs.
FILENAME = re.compile(r"[\w.\-]+\.(?:md|py|json|ya?ml|txt|csv|html)\b")


def _mask(line):
    names = []

    def keep(m):
        names.append(m.group(0))
        return f"\x00{len(names) - 1}\x00"
    return FILENAME.sub(keep, line), names


def _unmask(line, names):
    return re.sub(r"\x00(\d+)\x00", lambda m: names[int(m.group(1))], line)


def prefix_text(text, family, held=None):
    lines = text.split("\n")
    masked = [_mask(l) for l in lines]
    new_text, n = _prefix_text(
        "\n".join(m for m, _ in masked), family, held)
    out = [_unmask(l, names) for l, (_, names) in zip(new_text.split("\n"), masked)]
    if held is not None:
        held[:] = [(i, _unmask(l, masked[i - 1][1])) for i, l in held]
    return "\n".join(out), n


def _prefix_text(text, family, held=None):
    if family == "grk":
        rx, pre = GRK, "GRK-G"
    elif family not in ("gnt", "bofm"):
        rx, pre = FAMILIES[family]
    out, n, in_fence = [], 0, False
    for i, line in enumerate(text.split("\n"), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if family in ("gnt", "bofm"):
            new, k = (gnt_line if family == "gnt" else bofm_line)(line)
            if k and (GNT_OTHER if family == "gnt" else BOFM_OTHER).search(line):
                if held is not None:
                    held.append((i, line))
                new, k = line, 0
            out.append(new)
            n += k
            continue
        new, k = rx.subn(pre, line)
        if family == "heb":
            # a hyphen range B1-B14 leaves its second half bare (a preceding
            # hyphen reads as "already prefixed"): write it HEB-B1–HEB-B14
            new, k2 = re.subn(r"\bHEB-B(\d{1,2})-B(\d{1,2})\b", r"HEB-B\1–HEB-B\2", new)
            k += k2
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
    cases = [("tnk", s, w) for s, w in cases] + [
        ("heb", "## B5 — Wayhi temporal frame binds forward", "## HEB-B5 — Wayhi temporal frame binds forward"),
        ("heb", "Hebrew B1–B14; new rules use B15+", "Hebrew HEB-B1–HEB-B14; new rules use HEB-B15+"),
        ("heb", "the 14 rules (B1-B14, B4 retired)", "the 14 rules (HEB-B1–HEB-B14, HEB-B4 retired)"),
        ("heb", "LXX-B5 and HEB-B5 stay", "LXX-B5 and HEB-B5 stay"),            # already prefixed, either corpus
        ("heb", "BHSA B5x BB5 B100 §B2 stay", "BHSA B5x BB5 B100 §B2 stay"),     # not the family
        ("grk", "binding-rules-greek.md §G1–§G3", "binding-rules-greek.md GRK-G1–GRK-G3"),
        ("grk", "### §G2 — Deixis test", "### GRK-G2 — Deixis test"),
        ("grk", "G1 gate and G9 label stay", "G1 gate and G9 label stay"),      # plain G-labels are not rules
        ("gnt", "### 3.6 R11 — Direct Speech Introduction", "### 3.6 GNT-R11 — Direct Speech Introduction"),
        ("gnt", 'RULE_ID = "R10"', 'RULE_ID = "GNT-R10"'),
        ("gnt", '"R28ext": 177, "M4-GNT-1": 317,', '"GNT-R28-ext": 177, "GNT-M4-1": 317,'),
        ("gnt", "### 3.9a R18a-GNT — Triad; see R28-ext", "### 3.9a GNT-R18a — Triad; see GNT-R28-ext"),
        ("gnt", "check_r11_speech_intro.py, R-REL, GNT-R9, R100 stay",
                "check_r11_speech_intro.py, R-REL, GNT-R9, R100 stay"),          # filename, other label, prefixed, non-ID
        ("gnt", "the BoFM R20 analog of R1", "the BoFM R20 analog of R1"),       # names another corpus: HELD
        ("gnt", "M1 and J3 are cross-corpus principles", "M1 and J3 are cross-corpus principles"),
        ("bofm", "# R26 — Vocative scope; see R6 and R18a", "# BOFM-R26 — Vocative scope; see BOFM-R6 and BOFM-R18a"),
        ("bofm", "M4-BoFM-1 governs; R13a stays a sub-rule", "BOFM-M4-1 governs; BOFM-R13a stays a sub-rule"),
        ("bofm", "the GNT analog of R7 is R18a-GNT", "the GNT analog of R7 is R18a-GNT"),          # names GNT: HELD
        ("bofm", "Alma 32:28 under R15 (Moroni 7)", "Alma 32:28 under BOFM-R15 (Moroni 7)"),    # BoFM refs are not other corpora
        ("bofm", "compare Matt 5:3 for R6", "compare Matt 5:3 for R6"),                       # NT book: HELD
        ("bofm", "R-INV, BOFM-R9, scholarship/bofm/R17.md stay", "R-INV, BOFM-R9, scholarship/bofm/R17.md stay"),
        ("bofm", "| R1 | [`R1.md`](R1.md) | see M4-BoFM-1.md |", "| BOFM-R1 | [`R1.md`](R1.md) | see M4-BoFM-1.md |"),  # filenames kept
        ("gnt", "[R18a-GNT](R18a-GNT.md) and R28-ext.md", "[GNT-R18a](R18a-GNT.md) and R28-ext.md"),
        ("tnk", "see `JM154.md` for JM154", "see `JM154.md` for TNK-JM154"),
    ]
    ok = True
    for fam, src, want in cases:
        got, _ = prefix_text(src, fam)
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {src.splitlines()[0][:50]!r} -> {got.splitlines()[-1][:60]!r}")
    held = []
    prefix_text("x\nthe BoFM R20 analog of R1", "gnt", held)
    h_ok = held == [(2, "the BoFM R20 analog of R1")]
    ok &= h_ok
    print(f"  [{'PASS' if h_ok else 'FAIL'}] a mixed-corpus GNT line is reported as held ({held})")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--family", choices=sorted(FAMILIES) + ["grk", "gnt", "bofm"])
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
        held = []
        new, n = prefix_text(text, a.family, held)
        for i, line in held:
            print(f"   HELD {f}:{i}: {line.strip()[:170]}")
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
