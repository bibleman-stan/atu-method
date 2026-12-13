#!/usr/bin/env python3
"""Framework integrity: every ruling cited in framework.md resolves, no withdrawn ruling is cited as live,
and every string attributed to Stan is in a row or a record file word for word.

WHY (Stan 2026-12-11, via atu-nlp-wiki: "are there new hooks needed for method and reader?"; his rule: a
recurring miss gets a mechanical check, not a new paragraph). Misses this week that this would have caught:
w205, w208 and w117 cited as live after they were withdrawn; w212's reversal kept as live text after w286 made
it Stan's to rule (w287); a "Stan:" quote that no row holds; an ID cited that has no row.

CHECKS (on framework.md, or the files given)
  ID     a w / m / a ID that is in no Decision-Log row
  LIVE   a withdrawn ID (WITHDRAWN below) in a sentence with no status word (withdrawn, suspended, struck,
         superseded, retired, overtaken, amended, narrowed, reversed, replaced), or a sentence that cites w212
         together with "revers" and neither "suspend" nor w287
  QUOTE  a quoted string of 12+ characters right after "Stan" that is in no Decision-Log, Pending-Decisions
         or 2-evidence record, after whitespace, asterisk and quote-mark normalisation

NOT CHECKED, said plainly: whether a cited row says what the sentence claims (that is the wiki's meaning
check); whether a "Stan:" quote is attributed to the right ruling; row types (see check_row_types in
health_ci's companion, not built).

MACHINE-LOCAL. It needs the wiki's Decision-Log (../../work/atu-nlp-wiki) and readers-bofm's. On GitHub those
are absent: it prints SKIP and exits 0 rather than report a false pass or fail.

    python check_framework_integrity.py [--json out.json] [files...]
    python check_framework_integrity.py --calibrate
Calibration runs on every report: it must find a planted unresolved ID, a planted live withdrawn ID and a
planted false quote, and must NOT flag a real ID, a withdrawn ID with a status word, or a real quote.
"""
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[2]
WIKI = REPO.parent.parent / "work" / "atu-nlp-wiki"
BOFM = REPO.parent / "readers-bofm"
from decision_paths import decision_file  # new names first, old names as a transition fallback
LOGS = [decision_file(WIKI, "wiki"), decision_file(REPO, "method"), decision_file(BOFM, "bofm"),
        decision_file(WIKI, "wiki", "pending"), decision_file(REPO, "method", "pending")]
RECORDS = [decision_file(WIKI, "wiki", "pending"), decision_file(REPO, "method", "pending")] + sorted((REPO / "2-evidence").glob("*.md"))

# ID -> why it is withdrawn (row that withdrew it). Add here when a ruling is withdrawn.
WITHDRAWN = {"w205": "w285", "w208": "w284 (c)", "w117": "w122", "w229": "wiki Decision-Log"}
STATUS = re.compile(r"withdr|suspend|struck|supersed|retire|overtaken|amend|narrow|revers|replac|no longer|lifted", re.I)
ID_RE = re.compile(r"(?<![\w-])([wma]\d{1,3})(?![\w-])")
# a row may be one part of a ruling: "| **w171 (1)** |" (2026-12-13: w171's three part rows were read as no row at all)
ROW_RE = re.compile(r"^\|\s*\*\*([wma]\d{1,3})(?:\s*\([^)*|]{1,12}\))?\*\*\s*\|", re.M)
OPEN_RE = re.compile(r"^###\s+([wma]\d{1,3})\b", re.M)   # an open decision in Pending-Decisions resolves too
QUOTE_RE = re.compile(r"Stan[^\"“”\n]{0,24}[\"“]([^\"“”\n]{12,}?)[\"”]")
SPLIT = re.compile(r"(?<=[.;:?!])\s+|\n+")


def norm(s: str) -> str:
    s = re.sub(r"[*_`]", "", s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[\"']", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def row_ids(texts) -> set:
    ids = set()
    for t in texts:
        ids |= set(ROW_RE.findall(t)) | set(OPEN_RE.findall(t))
    return ids


def findings(text: str, ids: set, corpus_norm: str, name: str = "framework.md") -> list:
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        prev = ""
        for sent in SPLIT.split(line):
            ctx, prev = prev + " " + sent, sent
            for i in sorted(set(ID_RE.findall(sent))):
                if i not in ids:
                    out.append(f"ID {name}:{n}: {i} has no Decision-Log row")
            for i, why in WITHDRAWN.items():
                if re.search(rf"(?<![\w-]){i}(?![\w-])", sent) and not STATUS.search(ctx):
                    out.append(f"LIVE {name}:{n}: {i} (withdrawn: {why}) cited with no status word: {sent.strip()[:90]}")
            if re.search(r"(?<![\w-])w212(?![\w-])", sent) and re.search(r"revers", sent, re.I) \
                    and not re.search(r"suspend|w287", sent, re.I):
                out.append(f"LIVE {name}:{n}: w212's reversal given as live (suspended under w286; w287): {sent.strip()[:90]}")
        for q in QUOTE_RE.findall(line):
            if norm(q) not in corpus_norm:
                out.append(f"QUOTE {name}:{n}: attributed to Stan, in no row or record: \"{q[:70]}\"")
    return sorted(set(out))


def calibrate(ids: set, corpus_norm: str) -> bool:
    good_id = sorted(ids)[0]
    real_q = None
    for t in LOGS[:1]:
        m = QUOTE_RE.search(t.read_text(encoding="utf-8"))
        if m:
            real_q = m.group(1)
    ok_open = any(i in ids for i in ("w287", "w288"))   # open decisions resolve (poles: a known open ID)
    ok = True
    bad_id = findings("The rule w998 holds.", ids, corpus_norm)
    ok &= any(f.startswith("ID") for f in bad_id)
    ok &= findings(f"The rule {good_id} holds.", ids, corpus_norm) == []
    ok &= any(f.startswith("LIVE") for f in findings("w205 joins the clause.", ids | {"w205"}, corpus_norm))
    ok &= findings("w205 is withdrawn (w285).", ids | {"w205"}, corpus_norm) == []
    ok &= any(f.startswith("LIVE") for f in findings("w212 reverses w190 (a).", ids | {"w212"}, corpus_norm))
    ok &= findings("w212's reversal is suspended (w287).", ids | {"w212", "w287"}, corpus_norm) == []
    ok &= any(f.startswith("QUOTE") for f in findings('Stan: "a sentence nobody ever wrote in any row".', ids, corpus_norm))
    # a part row resolves its ID (must-find); a cell that only mentions an ID in bold mid-row does not (must-not)
    ok &= row_ids(["| **w9 (1)** | 2026 | x |\n| **w8** | 2026 | x |"]) == {"w9", "w8"}
    ok &= row_ids(["| x | **w7 (1)** ruled |"]) == set()
    if real_q:
        ok &= findings(f'Stan: "{real_q}".', ids, corpus_norm) == []
    return bool(ok and real_q and ok_open)


def main(argv) -> int:
    json_out = None
    args = list(argv)
    if "--json" in args:
        k = args.index("--json")
        json_out = Path(args[k + 1])
        del args[k:k + 2]
    cal = "--calibrate" in args
    args = [a for a in args if a != "--calibrate"]
    missing = [p for p in LOGS if not p.exists()]
    if missing:
        print("SKIP: Decision-Log not found (machine-local check): " + ", ".join(p.as_posix() for p in missing))
        return 0
    texts = [p.read_text(encoding="utf-8") for p in LOGS]
    ids = row_ids(texts)
    corpus_norm = norm("\n".join(texts + [p.read_text(encoding="utf-8") for p in RECORDS if p.exists()]))
    if not calibrate(ids, corpus_norm):
        print("MISCALIBRATED: the planted cases were not all found or not all passed; refusing to report")
        return 1
    if cal:
        print(f"calibration pass; {len(ids)} ruling rows loaded")
        return 0
    files = [Path(a) for a in args] or [REPO / "1-method" / "framework.md"]
    found = []
    for f in files:
        found += findings(f.read_text(encoding="utf-8"), ids, corpus_norm, f.name)
    if json_out:
        json_out.write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"framework integrity: {len(files)} file(s), {len(ids)} rows, {len(found)} finding(s)")
    for x in found:
        print("  " + x)
    return 0 if not found else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
