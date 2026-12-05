#!/usr/bin/env python3
"""Rule-ID resolver (atu-method m61, Stan 2026-12-01: "agree this is long past
due"). One place answering "where does rule X live?" across atu-method and the
reader repos.

    python rule_index.py R28          # every definition of R28, every corpus
    python rule_index.py --write      # regenerate 2-evidence/rule-index.md
    python rule_index.py --calibrate  # parser poles only (no repo access)

What it reads: the canon files listed in SOURCES, for rule-ID headings and
Tanakh's constraint bullets, skipping fenced code; and the reader validators,
for files whose names carry a rule ID. What it reports: ID, corpus, title,
definition file:line, validators, and COLLISIONS (one ID defined twice in one
corpus, the R28 class fixed in readers-bofm 0e13fd3).

Privacy: readers-gnt's and readers-tanakh's canons live in their gitignored
private/ folders. This repo is public, so the generated file carries only IDs,
titles and paths for those, never rule text.

Not covered (v1): legacy IDs with no heading of their own (Tanakh's H-series,
e.g. H18.1, survive only as aliases inside the JM constraint catalog) —
the query mode falls back to a plain grep and says so.
"""
import argparse
import glob
import os
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HUB = Path(__file__).resolve().parents[2]
REPOS = HUB.parent
OUT = HUB / "2-evidence" / "rule-index.md"

# (corpus, repo, glob relative to the repo)
SOURCES = [
    ("framework (cross)", "atu-method", "1-method/framework.md"),   # inline {FW-...} tags (framework_ids.py)
    ("hebrew (cross)", "atu-method", "1-method/binding-rules-hebrew.md"),
    ("greek (cross)", "atu-method", "1-method/binding-rules-greek.md"),
    ("lxx", "atu-method", "1-method/binding-rules-lxx.md"),
    ("bofm", "readers-bofm", "1-method/colometry-canon.md"),
    ("gnt", "readers-gnt", "private/01-method/colometry-canon.md"),
    ("tanakh", "readers-tanakh", "private/01-method/colometry-canon.md"),
    ("tanakh", "readers-tanakh", "1-method/canon/constraint_catalog_v1.md"),
    ("tanakh", "readers-tanakh", "1-method/canon/constraints/*.md"),
]
VALIDATOR_DIRS = {
    "bofm": "readers-bofm/5-machinery/validators",
    "gnt": "readers-gnt/5-machinery/validators",
    "tanakh": "readers-tanakh/5-machinery/validators",
}

# A rule ID: optional corpus prefix (LXX-), optional §, letter(s) + number,
# optional sub-letter, optional -suffix (-ext, -GNT, -BoFM-1), optional .N
# base: R11, R18a, M4, G1, or EP-1 (letters-hyphen-number); then optional
# -GNT / -ext suffix and/or -N (M4-GNT-1, BOFM-M4-1); optional .N (H18.1)
ID = (r"§?(?:[A-Z]{2,4}-)?[A-Z]{1,2}(?:\d{1,3}[a-z]?|-\d{1,2})"
      r"(?:-[A-Za-z]+)?(?:-\d+)?(?:\.\d+)?")
HEADING = re.compile(
    r"^(?P<h>#{2,4})\s+(?:\d+(?:\.\d+)*[a-z]?\s+)?\**(?P<id>" + ID + r")\**"
    r"\s*(?:[—–:]|-\s|$)\s*(?P<title>.*?)\s*$")
JM_HEADING = re.compile(r"^#{2,4}\s+(?P<id>(?:TNK-)?JM(?:\d+[a-z]?)?-[a-z0-9-]+)\s*$")
# Greek binding rules: "## GRK-G1 Object-slot test" (ID, space, title; no dash)
GRK_HEADING = re.compile(r"^#{2,4}\s+(?P<id>GRK-G\d{1,2})\s+(?P<title>[A-Z].*?)\s*$")
# A rule-registry table row (readers-gnt canon: "| R2 | Never dangle a conjunction | Layer 1 | ..."):
# the ID alone in the first cell, a title in the second.
REGISTRY_ROW = re.compile(
    r"^\|\s*\**(?P<id>(?:(?:BOFM|GNT)-)?(?:R\d{1,2}[a-z]?(?:-[A-Za-z]+(?:-\d+)?)?|M\d-(?:[A-Za-z]+-)?\d))\**\s*\|"
    r"\s*\**(?P<title>[A-Za-z(][^|]*?)\**\s*\|")
# framework.md rule IDs: an inline tag at the start of the rule's own line, "- {FW-BAR-COMP} separate ..."
FW_TAG = re.compile(r"^(?:>\s*)?\s*(?:[-*]\s+|\d+\.\s+)?\{(?P<id>FW-[A-Z0-9]+(?:-[A-Z0-9]+)*)\}\s+(?P<title>.*)$")
JM_BULLET = re.compile(r"^- \*\*(?P<id>(?:TNK-)?JM(?:\d+[a-z]?)?-[a-z0-9-]+)\*\*\s*[—–-]\s*(?P<title>.+)$")
FENCE = re.compile(r"^\s*(```|~~~)")
STATUS_WORDS = re.compile(r"SUBSUMED|RETIRED|RETRACTED|SUPERSEDED|DEPRECATED", re.I)
VALIDATOR_ID = re.compile(r"(?:check|validate)_(?P<id>m\d_[a-z]+_\d|[rbh]\d{1,2}[a-z]?)(?=_|\.py$)")


def parse(lines):
    """Yield (line_no, id, title) for every rule definition outside fenced code."""
    in_fence = False
    for n, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING.match(line) or JM_HEADING.match(line) or GRK_HEADING.match(line)
        kind = "heading"
        if not m:
            m, kind = REGISTRY_ROW.match(line), "registry"
        if not m:
            m, kind = JM_BULLET.match(line), "listing"
        if not m:
            m, kind = FW_TAG.match(line), "heading"
        if m:
            title = (m.groupdict().get("title") or "").strip("* ")
            if m.re is FW_TAG:     # the bold lead, else the first words
                b = re.match(r"\*\*(.+?)\*\*", title)
                title = (b.group(1) if b else " ".join(title.split()[:10])).strip("*: ")
            yield n, m.group("id").lstrip("§"), title, kind


# Tanakh constraint sub-files: "| JM154-verbless-clause-nucleus | validate_x.py (H18.1) | ..."
TABLE_ROW = re.compile(r"^\|\s*(?P<key>(?:TNK-)?JM\d+[a-z]?(?:-[a-z-]+)?)\s*\|\s*(?P<cell>[^|]*)\|")
# m77 corpus prefixes; a query may give the bare ID or the prefixed one
CORPUS_PREFIX = re.compile(r"^(?:BOFM|GNT|TNK|HEB|GRK|LXX)-", re.I)
PY = re.compile(r"\b\w+\.py\b")
ALIAS = re.compile(r"\((?P<alias>H\d+(?:\.\d+)?)\)")


def table_rows(lines):
    """Yield (key, [validator files], alias or None, proposed?) from validator tables."""
    for line in lines:
        m = TABLE_ROW.match(line)
        if not m:
            continue
        cell = m.group("cell")
        pys = PY.findall(cell)
        a = ALIAS.search(cell)
        if pys or a:
            yield m.group("key"), pys, a.group("alias") if a else None, "PROPOSED" in cell


def key_matches(key, rid):
    return rid == key or rid.startswith(key + "-")


def calibrate():
    """Both poles, asserted before any report."""
    good = [
        "### R28: Speech-Act Announcement After Frame",
        "## B5 — Wayhi temporal frame binds forward",
        "### LXX-B5 — Bare λέγων / εἶπεν speech-frame complement binds forward",
        "### 3.6.1 R28-ext — Speech-Act Announcement After Frame",
        "### 3.18 M4-GNT-1: Subject-Orphan Predicate Completion",
        "### 3.9a R18a-GNT — Patriarch-Deity-Triad Indivisibility",
        "### §G1 — Causal ὅτι",
        "- **JM125-verb-object-bond** — Verb–direct-object nucleus bond (Prec 2, HARD, BIND)",
        "### JM13-maqqef-group",
        "### TNK-JM154-verbless-clause-nucleus",                       # m77 prefixed forms
        "- **TNK-JM103e-compound-prep-object** — Compound-preposition object stranding",
        "### TNK-JM-oath-formula",
        "### GNT-R11 — Direct Speech Introduction",
        "### BOFM-EP-1: \"According To\" Manner vs. Source",
        "### BOFM-M4-1: Subject-Orphan Predicate Completion",
        "## GRK-G1 Object-slot test[^1]",
        "   - {FW-BAR-COMP} separate a verb from a complement it requires.",
        ">   - {FW-REL-W47} **Relatives and participles on a noun (atu-nlp-wiki w47).** Grammar",
    ]
    want = ["R28", "B5", "LXX-B5", "R28-ext", "M4-GNT-1", "R18a-GNT", "G1",
            "JM125-verb-object-bond", "JM13-maqqef-group",
            "TNK-JM154-verbless-clause-nucleus", "TNK-JM103e-compound-prep-object",
            "TNK-JM-oath-formula", "GNT-R11", "BOFM-EP-1", "BOFM-M4-1", "GRK-G1",
            "FW-BAR-COMP", "FW-REL-W47"]
    bad = [
        "```", "# R11 — Direct speech introduction (canon §3.6)", "```",  # inside a fence
        "### H1. The 2026-04-30 cascade-on-main-thread anti-pattern",       # numbered list, not a rule
        "### 3.2 Overview of the rules",
        "## Constraints in this file",
        "R28 — a mention in running prose",
        "the bar (see {FW-BAR-COMP} above) in running prose",           # a cite, not a definition
    ]
    got = [i for _, i, _, _ in parse(good)]
    stray = [i for _, i, _, _ in parse(bad)]
    v_good = [VALIDATOR_ID.search(f).group("id") for f in
              ("check_r11_speech_intro.py", "check_m4_gnt_1_subject_orphan.py", "check_r18a_patriarch_triad.py")]
    v_bad = VALIDATOR_ID.search("check_reproducibility.py")
    rows = list(table_rows([
        "| JM154-verbless-clause-nucleus | validate_clause_nucleus_split.py (H18.1) | Macula |",
        "| JM168 | validate_purpose_clause_binding.py (PROPOSED — §7.3 audit required) |",
        "| JM168-purpose-clause | ≤3 prosodic words | ≥5 prosodic words |",   # threshold table, not validators
    ]))
    t_ok = rows == [("JM154-verbless-clause-nucleus", ["validate_clause_nucleus_split.py"], "H18.1", False),
                    ("JM168", ["validate_purpose_clause_binding.py"], None, True)]
    km_ok = key_matches("JM158-restrictive", "JM158-restrictive-relative") and not key_matches("JM15", "JM154-x")
    v_ok = v_good == ["r11", "m4_gnt_1", "r18a"] and v_bad is None
    def mk(rid, corpus, where, kind="heading"):
        return {"id": rid, "corpus": corpus, "where": where, "kind": kind, "title": ""}
    # the pre-0e13fd3 readers-bofm R28 pair MUST collide; one ID in two corpora,
    # or a heading plus its sub-file listing, MUST NOT
    c_bad = collisions([mk("R28", "bofm", "a:91"), mk("R28", "bofm", "a:116")])
    c_good = collisions([mk("R11", "bofm", "a:1"), mk("R11", "gnt", "b:1"),
                         mk("JM13-x", "tanakh", "c:1"), mk("JM13-x", "tanakh", "d:1", "listing")])
    c_ok = len(c_bad) == 1 and not c_good
    print(f"  [{'PASS' if c_ok else 'FAIL'}] collisions: same-corpus pair caught, cross-corpus and listing not")
    reg = [(i, k) for _, i, _, k in parse([
        "| R2 | Never dangle a conjunction | Layer 1 | Layer 1 table | `validators/x.py` |",  # must find
        "| R10 | +62 | 14 |",                                                                # count table: skip
        "| Rule | Title |",                                                                  # header: skip
        # m76/m77 prefixed row MUST be found (2026-12-01: the GNT relabel made 9 GNT rules
        # invisible because this pattern accepted only a bare R)
        "| GNT-R3 | Never end on article | Layer 1 | Layer 1 table | `validators/y.py` |",
        "| **GNT-R10 cognition / perception verbs** (merge with ὅτι) | οἶδα |",               # closed-list row: skip
    ])]
    r_ok = reg == [("R2", "registry"), ("GNT-R3", "registry")]
    print(f"  [{'PASS' if r_ok else 'FAIL'}] registry rows: definition found, count/header rows skipped ({reg})")
    vm = (vid_matches(("bofm", "M4-BOFM-1"), mk("M4-BoFM-1", "bofm", "")),
          vid_matches(("gnt", "R18a"), mk("R18a-GNT", "gnt", "")),
          vid_matches(("gnt", "R1"), mk("R18", "gnt", "")),
          vid_matches(("gnt", "R11"), mk("R11", "bofm", "")),
          vid_matches(("bofm", "M4-BOFM-1"), mk("BOFM-M4-1", "bofm", "")),   # m77 prefixed canon, bare filename
          vid_matches(("gnt", "R11"), mk("GNT-R11", "gnt", "")),
          vid_matches(("bofm", "R1"), mk("BOFM-R18", "bofm", "")))
    vm_ok = vm == (True, True, False, False, True, True, False)
    print(f"  [{'PASS' if vm_ok else 'FAIL'}] validator->rule: case and suffix tolerant; R1 not R18; corpus kept ({vm})")
    ok = got == want and not stray and v_ok and t_ok and km_ok and c_ok and r_ok and vm_ok
    print(f"  [{'PASS' if got == want else 'FAIL'}] must-find: {got}")
    print(f"  [{'PASS' if not stray else 'FAIL'}] must-skip (fence, numbered list, prose): {stray}")
    print(f"  [{'PASS' if v_ok else 'FAIL'}] validator names: {v_good}, non-rule={v_bad}")
    print(f"  [{'PASS' if t_ok and km_ok else 'FAIL'}] Tanakh validator tables: alias + PROPOSED read, threshold rows skipped, prefix match exact")
    return ok


def norm_validator_id(vid):
    """check_m4_gnt_1 -> M4-GNT-1; check_r18a -> R18a."""
    if vid.startswith("m"):
        return "-".join(p.upper() for p in vid.split("_"))
    return vid[0].upper() + vid[1:]


def collect():
    """Return (rules, validators, missing). A rule's headings are its
    definitions; a 'listing' (Tanakh sub-file bullet) only lends a title and an
    'also listed at' location. Two HEADINGS for one ID in one corpus is a
    collision."""
    raw, tables, missing = [], [], []
    for corpus, repo, pattern in SOURCES:
        paths = sorted(glob.glob(str(REPOS / repo / pattern)))
        if not paths:
            missing.append(f"{repo}/{pattern}")
        for p in paths:
            rel = f"{repo}/{Path(p).relative_to(REPOS / repo).as_posix()}"
            lines = Path(p).read_text(encoding="utf-8", errors="replace").splitlines()
            for n, rid, title, kind in parse(lines):
                raw.append({"id": rid, "corpus": corpus, "title": title, "where": f"{rel}:{n}", "kind": kind})
            tables += [(corpus,) + row for row in table_rows(lines)]
    grouped = {}
    for r in raw:
        grouped.setdefault((r["corpus"].split()[0], r["id"]), []).append(r)
    rules = []
    for (_, rid), rs in grouped.items():
        # definition = heading(s); else the first registry row; else the first listing
        heads = ([r for r in rs if r["kind"] == "heading"]
                 or [r for r in rs if r["kind"] == "registry"][:1] or rs[:1])
        title = next((r["title"] for r in heads if r["title"]), "") or next((r["title"] for r in rs if r["title"]), "")
        also = [r["where"] for r in rs if r not in heads]
        for h in heads:
            rules.append(dict(h, title=h["title"] or title, also=also, aliases=[]))
    validators = {}
    for corpus, d in VALIDATOR_DIRS.items():
        files = [p for p in sorted(glob.glob(str(REPOS / d / "**" / "*.py"), recursive=True))
                 if "archive" not in Path(p).parts]
        by_name = {os.path.basename(p): Path(p).relative_to(REPOS).as_posix() for p in files}
        for p in files:
            m = VALIDATOR_ID.search(os.path.basename(p))
            if m:
                key = (corpus, norm_validator_id(m.group("id")))
                validators.setdefault(key, []).append(Path(p).relative_to(REPOS).as_posix())
        for t_corpus, key, pys, alias, proposed in tables:
            if t_corpus != corpus:
                continue
            for r in rules:
                if r["corpus"] == corpus and key_matches(key, r["id"]):
                    for py in pys:
                        v = by_name.get(py, py + " (not on disk)") + (" (PROPOSED)" if proposed else "")
                        lst = validators.setdefault((corpus, r["id"]), [])
                        if v not in lst:
                            lst.append(v)
                    if alias and alias not in r["aliases"]:
                        r["aliases"].append(alias)
    return rules, validators, missing


def collisions(rules):
    seen, out = {}, []
    for r in rules:
        if r["kind"] != "heading":
            continue
        k = (r["corpus"].split()[0], r["id"])
        if k in seen:
            out.append((k, seen[k], r))
        seen.setdefault(k, r)
    return out


def vid_matches(vkey, rule):
    """A validator key (corpus, ID-from-filename) belongs to a rule in the same
    corpus with the same ID ignoring case, or a suffixed form (r18a -> R18a-GNT)."""
    corpus, vid = vkey
    if corpus != rule["corpus"].split()[0]:
        return False
    # m77: canon IDs carry a corpus prefix (BOFM-M4-1) while validator filenames
    # stay bare and may carry the corpus mid-name (validate_m4_bofm_1)
    vforms = {vid.lower(), re.sub(r"^(m\d)-[a-z]+-(\d)$", r"\1-\2", vid.lower())}
    rforms = {rule["id"].lower(), CORPUS_PREFIX.sub("", rule["id"]).lower()}
    return any(key_matches(v, r) for v in vforms for r in rforms)


def vals_for(r, validators):
    out = []
    for k, v in validators.items():
        if vid_matches(k, r):
            out += [x for x in v if x not in out]
    return out


def query(rid, rules, validators):
    q = rid.lower().lstrip("§")

    def forms(r):
        i = r["id"].lower()
        return {i, CORPUS_PREFIX.sub("", i)}
    hits = [r for r in rules if any(f == q or f.startswith(q + "-") for f in forms(r))
            or q in (a.lower() for a in r["aliases"])]
    for r in hits:
        alias = f"  (alias {', '.join(r['aliases'])})" if r["aliases"] else ""
        print(f"{r['id']:<14} {r['corpus']:<15} {r['where']}{alias}")
        print(f"{'':<14} {r['title'][:100]}")
        for a in r["also"]:
            print(f"{'':<14} also listed: {a}")
        for v in vals_for(r, validators):
            print(f"{'':<14} validator: {v}")
    if not hits:
        print(f"{rid}: no definition heading in any canon source. Plain mentions:")
        pat = re.compile(r"(?<![\w-])" + re.escape(rid) + r"(?![\w])")
        n = 0
        for repo in ("atu-method", "readers-bofm", "readers-gnt", "readers-tanakh"):
            for p in glob.glob(str(REPOS / repo / "**" / "*.md"), recursive=True):
                if any(x in p for x in ("_archive", ".archive", "03-sessions", "decision-index")):
                    continue
                for i, line in enumerate(Path(p).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if pat.search(line) and n < 15:
                        print(f"  {Path(p).relative_to(REPOS).as_posix()}:{i}")
                        n += 1
        if n == 0:
            print("  none")
    return 0 if hits else 1


def write(rules, validators, missing):
    col = collisions(rules)
    out = [
        "# Rule index — where every rule lives",
        "",
        "> **Generated** by `5-machinery/scripts/rule_index.py --write` (decision m61). Do not edit by hand; rerun it.",
        "> Query one rule: `python 5-machinery/scripts/rule_index.py R28`.",
        "> Rows from readers-gnt and readers-tanakh point into their gitignored `private/` canon: this public file carries only the ID, title and path.",
        "> Not covered: legacy IDs with no heading (Tanakh's H-series survives only as aliases in the JM catalog); the query mode greps for those.",
        "",
    ]
    if missing:
        out += ["**Sources not found on this machine:** " + ", ".join(f"`{m}`" for m in missing), ""]
    out += [f"## Collisions ({len(col)})", ""]
    if col:
        out += ["One ID, two definition headings in the same corpus:", ""]
        for (corpus, rid), a, b in col:
            out.append(f"- **{rid}** ({corpus}): `{a['where']}` *{a['title'][:60]}* vs `{b['where']}` *{b['title'][:60]}*")
    else:
        out.append("None.")
    out.append("")
    shared = {}
    for r in rules:
        shared.setdefault(CORPUS_PREFIX.sub("", r["id"]), {}).setdefault(r["corpus"], r["title"])
    shared = {i: c for i, c in shared.items() if len(c) > 1}
    out += [f"## Same number, different corpora ({len(shared)})", "",
            "These rule numbers exist in more than one corpus; the titles show whether it is the same rule. "
            "Since m76/m77 each carries its corpus prefix (BOFM-R11, GNT-R11) wherever it is written.", ""]
    for i, c in sorted(shared.items(), key=lambda x: (len(x[0]), x[0])):
        out.append(f"- **{i}**: " + " · ".join(f"{k}: *{t[:55]}*" for k, t in c.items()))
    out.append("")
    by_corpus = {}
    for r in rules:
        by_corpus.setdefault(r["corpus"], []).append(r)
    for corpus, rs in by_corpus.items():
        out += [f"## {corpus} ({len(rs)})", "", "| ID | Title | Defined at | Validators |", "|---|---|---|---|"]
        for r in rs:
            status = " ⚠" if STATUS_WORDS.search(r["title"]) else ""
            title = r["title"].replace("|", "\\|")[:110]
            v = "<br>".join(f"`{x}`" for x in vals_for(r, validators)) or "—"
            alias = f" (alias {', '.join(r['aliases'])})" if r["aliases"] else ""
            out.append(f"| **{r['id']}**{status}{alias} | {title} | `{r['where']}` | {v} |")
        out.append("")
    orphan_v = sorted((k, v) for k, v in validators.items() if not any(vid_matches(k, r) for r in rules))
    out += [f"## Validators naming a rule with no definition heading ({len(orphan_v)})", ""]
    out += [f"- {c} **{rid}**: " + ", ".join(f"`{x}`" for x in v) for (c, rid), v in orphan_v] or ["None."]
    out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(HUB).as_posix()}: {len(rules)} rules, {len(col)} collisions, "
          f"{len(orphan_v)} orphan validators, {len(missing)} missing sources")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rule", nargs="?")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()
    if not calibrate():
        print("rule_index MISCALIBRATED — not reporting")
        return 2
    if a.calibrate:
        return 0
    rules, validators, missing = collect()
    if a.write:
        write(rules, validators, missing)
        return 0
    if a.rule:
        return query(a.rule, rules, validators)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
