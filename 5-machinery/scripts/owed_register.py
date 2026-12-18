"""The owed register: one list of owed work, each row with an owner, an age and, where one exists, an artifact probe.

atu-nlp-wiki's dropped-work audit (2026-12-18, fix 2): owed work dropped out because status lived on about
12 surfaces, typed or regex-inferred, never computed from artifacts; and nothing printed the oldest items.
This reads the BoFM ledger's owed classes (2-evidence/bofm-cleared-switches.json), gives each row:
  - filed: the first date in its 'found' text (else the first date anywhere in it);
  - moved: the latest date anywhere in the entry (status, notes) - a proxy for its last movement;
  - owner: readers-bofm / atu-method / atu-nlp-wiki / Stan if the entry names one as owing, else 'unassigned';
  - parked: a dated park reason if the entry says PARKED;
  - probe: for rows with a registered artifact probe, whether the artifact shows the work done.
It writes 2-evidence/owed-register.md (for people) and owed-register.json (for the wiki's watch), and prints
the 10 rows idle longest. loop_health shows those at every session start; the compaction-resume skill reads them.

Calibrated in-script: the date parser on known strings; each probe's counter on synthetic input.
Usage: py -3 -I 5-machinery/scripts/owed_register.py
"""
import datetime as dt
import json
import re
import subprocess
import tempfile
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
BOFM = HUB.parent / "readers-bofm"
LEDGER = HUB / "2-evidence" / "bofm-cleared-switches.json"
OUT_MD = HUB / "2-evidence" / "owed-register.md"
OUT_JSON = HUB / "2-evidence" / "owed-register.json"
DATE = re.compile(r"20\d\d-\d\d-\d\d")
OWNER_GRACE_UNTIL = "2026-12-21"   # after this, an owed row with no owner or dated park reason FAILs (wiki, 2026-12-18)


def dates(text: str) -> list:
    return sorted(DATE.findall(text or ""))


def owner_of(text: str) -> str:
    t = text.lower()
    for who, pats in (("readers-bofm", (r"owed \(readers-bofm", r"readers-bofm (builds|applies|to |wires|generates)", r"owed: readers-bofm")),
                      ("atu-method", (r"owed \(atu-method", r"atu-method (owes|to |builds)", r"owner: atu-method")),
                      ("atu-nlp-wiki", (r"owed \(atu-nlp-wiki", r"to the wiki", r"the wiki's to")),
                      ("Stan", (r"stan's call", r"waits on stan", r"for stan to rule"))):
        if any(re.search(p, t) for p in pats):
            return who
    return "unassigned"


# ---- artifact probes: id -> function returning (done: bool, evidence: str) ----

def _relative_that_obl(conllu_dir: Path) -> int:
    nouns = {"day", "days", "year", "years", "time", "times", "place", "places", "cause", "reason", "hour",
             "moment", "season", "manner", "way", "month", "night", "morning", "land"}
    n = 0
    for f in sorted(conllu_dir.glob("*.conllu")):
        sent = []
        for line in list(f.open(encoding="utf-8")) + [""]:
            line = line.rstrip("\n")
            if line and not line.startswith("#"):
                c = line.split("\t")
                if c[0].isdigit():
                    sent.append(c)
                continue
            if not line and sent:
                rows = {int(c[0]): c for c in sent}
                for i, c in rows.items():
                    if c[2].lower() == "that" and c[3] == "PRON" and c[7] == "obl":
                        h = rows.get(int(c[6]))
                        if h and h[7] == "acl:relcl":
                            noun = rows.get(int(h[6]))
                            if noun and noun[2].lower() in nouns:
                                n += 1
                sent = []
    return n


def probe_w300():
    n = _relative_that_obl(BOFM / "data" / "parses" / "v0-cache-conllu")
    return n == 0, f"relative 'that' as PRON obl on time/place/reason/manner nouns in v0-cache-conllu: {n}"


def _grep_files(needle: str, files: list) -> list:
    hits = []
    for rel in files:
        p = BOFM / rel
        if p.exists() and needle in p.read_text(encoding="utf-8", errors="replace"):
            hits.append(rel)
    return hits


def probe_audit_guard():
    hits = _grep_files("audit_guard_check", ["5-machinery/scripts/publish_edition.py", "5-machinery/scripts/publish_steps.py",
                                             ".git/hooks/pre-commit", ".githooks/pre-commit"])
    return bool(hits), f"audit_guard_check called from: {', '.join(hits) or 'nowhere outside itself'}"


def probe_words_behind():
    hits = _grep_files("PARSE_WORDS_BEHIND_TEXT", ["5-machinery/scripts/publish_edition.py", "5-machinery/scripts/publish_steps.py",
                                                   ".git/hooks/pre-commit", ".githooks/pre-commit"])
    return bool(hits), f"a build check naming PARSE_WORDS_BEHIND_TEXT in: {', '.join(hits) or 'none'}"


def probe_lda_wave3():
    p = BOFM / "5-machinery" / "parse" / "ledger.jsonl"
    n = sum(1 for line in p.open(encoding="utf-8") if "lda-wave3" in line) if p.exists() else 0
    return n >= 21, f"ledger.jsonl records tagged lda-wave3: {n} (21 of 24 verses to restore)"


LEST_VERSES = [("1_nephi", "18:10"), ("1_nephi", "20:5"), ("alma", "36:11"), ("alma", "50:28"), ("helaman", "4:20")]


def _verse_lines(book_key: str, ref: str) -> list:
    d = BOFM / "data" / "text-files" / "v5-published"
    f = next((x for x in d.glob("*.txt") if book_key in x.name.lower()), None)
    if not f:
        return []
    out, on = [], False
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip() == ref:
            on = True
            continue
        if on and re.fullmatch(r"\d+:\d+", line.strip()):
            break
        if on and line.strip():
            out.append(line.strip())
    return out


def probe_lest():
    broken = [f"{b} {r}" for b, r in LEST_VERSES if any(l.lower().startswith("lest") for l in _verse_lines(b, r))]
    return not broken, f"verses still breaking before 'lest' in v5-published: {', '.join(broken) or 'none'}"


PROBES = {
    "W300_RELATIVE_THAT_NOT_APPLIED": probe_w300,
    "PARSE_REPAIRS_OVERWRITE_AUDIT": probe_audit_guard,
    "PARSE_WORDS_BEHIND_TEXT": probe_words_behind,
    "PARSE_CACHE_PROVENANCE": probe_lda_wave3,
    "SEAM_LEST_FEAR_LIST_MISSES": probe_lest,
}


def calibrate(tmp: Path) -> None:
    assert dates("found 2026-12-04; noted 2026-12-15 and 2026-12-10") == ["2026-12-04", "2026-12-10", "2026-12-15"]
    assert owner_of("Owed (readers-bofm): wire it") == "readers-bofm" and owner_of("no owner named") == "unassigned"
    tmp.mkdir(parents=True, exist_ok=True)
    bad = ("1\tthe\tthe\tDET\t_\t_\t2\tdet\t_\t_\n2\ttime\ttime\tNOUN\t_\t_\t0\troot\t_\t_\n"
           "3\tthat\tthat\tPRON\t_\t_\t5\tobl\t_\t_\n4\the\the\tPRON\t_\t_\t5\tnsubj\t_\t_\n5\tcame\tcome\tVERB\t_\t_\t2\tacl:relcl\t_\t_\n\n")
    (tmp / "a.conllu").write_text(bad, encoding="utf-8")
    assert _relative_that_obl(tmp) == 1, "must-find: a PRON obl relative that on 'time'"
    (tmp / "a.conllu").write_text(bad.replace("PRON\t_\t_\t5\tobl", "SCONJ\t_\t_\t5\tmark"), encoding="utf-8")
    assert _relative_that_obl(tmp) == 0, "must-not: the converted SCONJ mark"


def build(today: str) -> list:
    owed = json.loads(LEDGER.read_text(encoding="utf-8"))["defect_classes_owed"]["classes"]
    rows = []
    for cid, e in owed.items():
        text = json.dumps(e, ensure_ascii=False)
        ds = dates(text)
        filed = (dates(str(e.get("found", ""))) or ds or [""])[0]
        moved = ds[-1] if ds else ""
        park = ""
        m = re.search(r"PARKED[^.]{0,160}", text)
        if m:
            park = m.group(0)
        row = {"id": cid, "owner": (e.get("owner") or owner_of(text)), "filed": filed, "moved": moved, "parked": park,
               "reach_verses": e.get("reach_verses")}
        if cid in PROBES:
            try:
                done, ev = PROBES[cid]()
            except Exception as ex:   # a probe that cannot run says so
                done, ev = False, f"probe failed: {ex.__class__.__name__}: {ex}"
            row["probe"] = {"done": done, "evidence": ev}
        def days(d):
            return (dt.date.fromisoformat(today) - dt.date.fromisoformat(d)).days if d else None
        row["age_days"], row["idle_days"] = days(filed), days(moved)
        rows.append(row)
    return rows


def oldest(rows: list, k: int = 10) -> list:
    live = [r for r in rows if not r["parked"] and not (r.get("probe") or {}).get("done")]
    return sorted(live, key=lambda r: (-(r["idle_days"] or 0), r["id"]))[:k]


def main():
    today = dt.date.today().isoformat()
    with tempfile.TemporaryDirectory() as tmp:
        calibrate(Path(tmp))
    rows = build(today)
    OUT_JSON.write_text(json.dumps({"generated": today, "rows": rows}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    probed = [r for r in rows if "probe" in r]
    md = [f"# Owed register (generated {today})", "",
          "Generated by `5-machinery/scripts/owed_register.py` from the BoFM ledger's owed classes. **Do not edit by hand.** "
          "`moved` is the latest date in the entry, a proxy for its last movement. A row with a probe closes when its probe "
          "shows the artifact done. Machine-readable copy: `owed-register.json`.", "",
          "## Probed rows", "", "| id | owner | filed | probe | evidence |", "|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['owner']} | {r['filed']} | {'done' if r['probe']['done'] else 'NOT done'} | {r['probe']['evidence']} |" for r in probed]
    md += ["", "## Idle longest (unparked, not probe-done)", "", "| id | owner | filed | last moved | idle days | reach |", "|---|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['owner']} | {r['filed']} | {r['moved']} | {r['idle_days']} | {r['reach_verses'] if r['reach_verses'] is not None else '-'} |" for r in oldest(rows, 25)]
    owners = {}
    for r in rows:
        owners[r["owner"]] = owners.get(r["owner"], 0) + 1
    md += ["", f"## Counts", "", f"{len(rows)} owed rows; owners: " + ", ".join(f"{k} {v}" for k, v in sorted(owners.items())) + ".", ""]
    OUT_MD.write_text("\n".join(md), encoding="utf-8", newline="\n")
    print(f"owed register: {len(rows)} rows, {len(probed)} probed; owners {owners}")
    for r in probed:
        print(f"  probe {r['id']}: {'done' if r['probe']['done'] else 'NOT done'} - {r['probe']['evidence']}")
    print("idle longest:")
    for r in oldest(rows):
        print(f"  {r['id']} ({r['owner']}): filed {r['filed']}, last moved {r['moved']}, idle {r['idle_days']} days")


if __name__ == "__main__":
    main()
