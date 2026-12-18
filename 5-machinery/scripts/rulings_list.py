#!/usr/bin/env python3
"""The master list of rulings (Stan, 2026-12-02: "there should absolutely be a rulings
list or lists (in order) so that we can track implementation, evolution, flawed logic,
and what's obsolete").

WHAT IT READS. The three Decision-Logs that rule on colometry:
    atu-method/Decision-Log.md        m-IDs  (public)
    readers-bofm/Decision-Log.md      a-IDs  (public)
    atu-nlp-wiki/Decision-Log.md      w-IDs  (private repo; only each ruling's short summary is listed)
plus 5-machinery/rulings-status.json, the hand-kept judgments a keyword cannot find
(flawed logic, obsolete, superseded without saying so).
meta-wiki's t-log is out of scope: it rules on other projects as well, and its lane is
sharing lessons (m51). Decisions from before IDs existed are in m54's non-authoritative
index (2-evidence/decision-index-2026-12-01/).

WHAT IT WRITES.
    Rulings.md                  every ruling in date order: summary (<=170 characters),
                                status, implementation, links. Summaries only - never a
                                source quote beyond what the ruling row itself carries.

STATUS. Default "in force". Changed by:
  1. the row's own opening word (Overtaken, Withdrawn, Deferred, Retired);
  2. a later row that names it after "supersedes / replaces / reverses / amends /
     retires / in place of" (the LINK DETECTOR - calibrated below, refuses to run if not);
  3. a passive phrase in its own row ("Reversed the same day by a17");
  4. rulings-status.json, which wins over 1-3.

IMPLEMENTATION is read from the ruling's own row: "pending" if it says not executed / not
yet / waits / gated; "applied" if it says applied / shipped / live / done; else "-".
It is a pointer to read the row, not a verdict.

    python rulings_list.py              # write both files
    python rulings_list.py --check      # exit 1 if Rulings.md is stale
    python rulings_list.py --calibrate  # detector poles only (no repo access)
"""
import argparse
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from decision_paths import decision_file
HUB = Path(__file__).resolve().parents[2]
REPOS = HUB.parent
HOME = REPOS.parent
LOGS = [
    ("m", "atu-method", decision_file(HUB, "method"), True),
    ("a", "readers-bofm", decision_file(REPOS / "readers-bofm", "bofm"), True),
    ("w", "atu-nlp-wiki", decision_file(HOME / "work" / "atu-nlp-wiki", "wiki"), True),
]
STATUS_FILE = HUB / "5-machinery" / "rulings-status.json"
EXEC_FILE = HUB / "5-machinery" / "rulings-execution.json"
EXEC_ROWS = json.loads(EXEC_FILE.read_text(encoding="utf-8"))["rulings"] if EXEC_FILE.exists() else {}
OUT_PUBLIC = HUB / "Rulings.md"

ID = r"\b([maw]\d{1,3})\b"
ACTIVE = [  # verb in a later row -> status of the ID it names
    (r"supersedes", "superseded"), (r"replaces", "superseded"),
    (r"reverses", "reversed"), (r"amends", "amended"),
    (r"retires", "retired"), (r"in place of", "amended"), (r"narrows", "amended"),
]
PASSIVE = re.compile(r"\b(superseded|reversed|retired|amended|replaced)\b[^.;|]{0,40}?\bby\s+(?:atu-method |readers-bofm |atu-nlp-wiki )?" + ID, re.I)
OPENING = re.compile(r"^\W*(overtaken|withdrawn|deferred|retired|rejected|merged)", re.I)
PARTIAL = re.compile(r"\b(half|part|parts|in part|clause|item)\b of|\bin part\b", re.I)
PENDING = re.compile(r"not executed|not carried out|not built|not yet|\bwaits?\b|\bgated\b|still to run|to be run", re.I)
APPLIED = re.compile(r"\bapplied\b|\bshipped\b|\blive\b|\bdone\b|\blanded\b|\bbuilt\b", re.I)


def links_in(text, self_id):
    """[(target_id, status)] named by an active verb in this row. The ID must sit in the
    clause right after the verb (to the next . ; : or |, at most 60 characters)."""
    out = []
    for verb, status in ACTIVE:
        for m in re.finditer(r"\b" + verb + r"\b", text, re.I):
            clause = re.split(r"[.;:|]", text[m.end():m.end() + 60], maxsplit=1)[0]
            partial = bool(PARTIAL.search(clause))
            for t in re.findall(ID, clause):
                # "m34's 'never a stage number'" names a part of the ruling, not the ruling
                st = "amended" if partial or re.search(re.escape(t) + r"['’]s\b", clause) else status
                if t != self_id and (t, st) not in out:
                    out.append((t, st))
    return out


def passive_in(text, self_id):
    return [(m.group(2), m.group(1).lower().replace("replaced", "superseded"))
            for m in PASSIVE.finditer(text) if m.group(2) != self_id]


def calibrate():
    ok = True

    def expect(name, got, want):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {name}: {got}")

    # known-good: must find
    expect("in place of, two IDs (m84)", links_in("**The loosening, V2** ... in place of m37 (b)'s two-remnant floor and m40: each member", "m84"),
           [("m37", "amended"), ("m40", "amended")])
    expect("Reverses (a17)", links_in("**Reverses a3:** the formula frames", "a17"), [("a3", "reversed")])
    expect("possessive = a part of the ruling", links_in("Supersedes m34's \"never a stage number\"", "m55"), [("m34", "amended")])
    expect("whole ruling superseded", links_in("Supersedes m12 entirely.", "m55"), [("m12", "superseded")])
    expect("partial supersession = amended (w7 on w4)", links_in("Supersedes the parallelism half of **w4**; with w9", "w7"), [("w4", "amended")])
    expect("not carried out = pending (w2)", bool(PENDING.search("**not carried out:** the page was never drafted; applied elsewhere")), True)
    expect("narrows = amended (a63 on m40)", links_in("m40, a ruling, is what bars it, and this narrows m40. Grounding", "a63"), [("m40", "amended")])
    expect("not built = pending (m22)", bool(PENDING.search("design adopted; not built; applied to nothing yet")), True)
    expect("passive by", passive_in("**Approved.** Reversed the same day by a17: the formula", "a2"), [("a17", "reversed")])
    # known-bad: must not find
    expect("bare citation", links_in("follows m40; Unblocks: m27 (now due), m19", "m30"), [])
    expect("ID beyond the clause", links_in("Replaces [framework §2.2](<../x.md#2.2>) with a list. See a5.", "a1"), [])
    expect("self-reference", links_in("supersedes m12 in part", "m12"), [])
    expect("opening status", bool(OPENING.match("**Overtaken — closed.** Answered by m14")), True)
    expect("opening not mid-row", bool(OPENING.match("**Ruled:** overtaken items stay")), False)
    expect("origin stripped", headline("**Origin:** Claude's proposal (Aug 8), ruled by Stan. **Ruled (a):** keep git."), "Ruled (a): keep git.")
    expect("no origin, untouched", headline("**Ruled:** allow restoring a shared subject."), "Ruled: allow restoring a shared subject.")
    print("calibration " + ("passes" if ok else "FAILS"))
    return ok


def cells(line):
    parts = re.split(r"(?<!\\)\|", line.strip())
    return [p.strip() for p in parts[1:-1]]


def headline(text, limit=170):
    t = re.sub(r"\(Stan[^)]*?\*\"[^\"]*\"\*[^)]*\)", "", text)   # (Stan: *"..."*)
    t = re.sub(r"\[([^\]]+)\]\(<[^>]*>\)|\[([^\]]+)\]\([^)]*\)", lambda m: m.group(1) or m.group(2), t)
    t = re.sub(r"[*`]", "", t)
    # the wiki opens each row with its provenance ("Origin: ..."); the summary starts at the ruling
    m = re.match(r"\s*Origin:.*?\b(?=(Ruled|Adopted|Done|Resolved|Merged|Overtaken)\b)", t)
    if m:
        t = t[m.end():]
    t = re.sub(r"\s+", " ", t).strip(" :·-")
    if len(t) > limit:
        cut = t.rfind(" ", 0, limit)
        t = t[:cut if cut > 40 else limit].rstrip(",;:") + " …"
    return t.replace("|", "/")


def read_log(letter, repo, path):
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^\|\s*\*\*(" + letter + r"\d+)\*\*\s*\|", line)
        if not m:
            continue
        c = cells(line)
        if len(c) < 3:   # a row broken across lines: say so, never drop it silently (w42, 2026-12-06)
            print(f"WARNING: {path.name}:{n} {m.group(1)} has {len(c)} cell(s) - the row is broken across lines; "
                  "it is left out of Rulings.md until its log fixes it", file=sys.stderr)
            continue
        rows.append({"id": m.group(1), "repo": repo, "line": n, "date": c[1],
                     "ruling": c[2], "follow": c[3] if len(c) > 3 else ""})
    return rows


def build():
    if not calibrate():
        sys.exit("refusing to write: link detector failed calibration")
    rows, missing = [], []
    for letter, repo, path, public in LOGS:
        if not path.exists():
            missing.append(str(path))
            continue
        for r in read_log(letter, repo, path):
            r["public"] = public
            rows.append(r)
    if missing:
        sys.exit("missing logs (run on Stan's machine): " + ", ".join(missing))
    by = {r["id"]: r for r in rows}
    for r in rows:
        r["status"], r["by"], r["affects"], r["note"] = "in force", [], [], ""
        m = OPENING.match(r["ruling"])
        if m:
            r["status"] = m.group(1).lower()
    for r in rows:   # later rows act on earlier ones
        for t, st in links_in(r["ruling"] + " " + r["follow"], r["id"]):
            r["affects"].append(f"{st} {t}")
            if t in by:
                by[t]["by"].append(f"{st} by {r['id']}")
        for t, st in passive_in(r["ruling"], r["id"]):
            r["by"].append(f"{st} by {t}")
    manual = json.loads(STATUS_FILE.read_text(encoding="utf-8")) if STATUS_FILE.exists() else {}
    for rid, v in manual.items():
        if rid.startswith("_") or rid not in by:
            continue
        by[rid]["status"] = v.get("status", by[rid]["status"])
        by[rid]["note"] = v.get("note", "")
        if v.get("drop_by"):          # a link the keyword pass misread (w286, 2026-12-18)
            assert v["drop_by"] in by[rid]["by"], f"{rid}: drop_by {v['drop_by']!r} matches no link - remove it"
            by[rid]["by"].remove(v["drop_by"])
        if v.get("by"):
            by[rid]["by"].append(v["by"])
    for r in rows:
        r["by"] = list(dict.fromkeys(r["by"]))
        if r["status"] == "in force" and r["by"]:
            kinds = {b.split()[0] for b in r["by"]}
            r["status"] = next((k for k in ("reversed", "superseded", "retired") if k in kinds), "amended")
        both = r["ruling"] + " " + r["follow"]
        # Implementation status comes only from the execution record (atu-nlp-wiki dropped-work audit fix 1, 2026-12-18:
        # the keyword pass read w300 "applied" from the word "live" while nothing was on disk). No row = untracked.
        ex = EXEC_ROWS.get(r["id"])
        if ex:
            r["impl"] = {"done": "applied", "owed": "pending", "none": "-", "dropped": "DROPPED"}.get(ex.get("status"), ex.get("status") or "?")
        elif manual.get(r["id"], {}).get("impl"):
            r["impl"] = manual[r["id"]]["impl"]
        else:
            r["impl"] = "untracked"
    fam = {"m": 0, "a": 1, "w": 2}
    rows.sort(key=lambda r: (r["date"], fam[r["id"][0]], int(r["id"][1:])))
    return rows


def render(rows, full):
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    head = [
        "# Rulings — the master list (m, a, w)",
        "",
        "**Generated** by `5-machinery/scripts/rulings_list.py` from the three Decision-Logs; do not edit by hand. "
        "Hand-kept judgments (flawed logic, obsolete, superseded without saying so) go in `5-machinery/rulings-status.json`. "
        "Decisions from before IDs existed: m54's non-authoritative index, `2-evidence/decision-index-2026-12-01/`. "
        "meta-wiki's t-log is out of scope (other projects; lane m51).",
        "",
        "- **Status:** *in force* unless a later ruling or the status file says otherwise. *amended* = still stands, in part changed; "
        "*superseded / reversed / retired* = no longer stands; *overtaken / withdrawn / deferred / merged* = closed without a standing rule of its own.",
        "- **Implementation** is read from the ruling's own row (pending / applied / –): a pointer to read the row, not a verdict.",
        "- **Links** are found by keyword (supersedes, replaces, reverses, amends, retires, in place of); a link the row does not state in those words is missing until the status file adds it.",
        "- Each ruling is a **summary** cut from its own row (≤ 170 characters); the full ruling, with Stan's words, is in the repo's Decision-Log.",
        "",
        "Counts: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])) + f"; total {len(rows)}.",
        "",
        "| # | date | ID | ruling | status | impl. | changed by · changes |",
        "|---|---|---|---|---|---|---|",
    ]
    body = []
    for i, r in enumerate(rows, 1):
        text = headline(r["ruling"])
        if r["note"]:
            text += f" — **note:** {r['note']}"
        rel = "; ".join(r["by"] + r["affects"]) or ""
        body.append(f"| {i} | {r['date']} | **{r['id']}** ({r['repo']}) | {text} | {r['status']} | {r['impl']} | {rel} |")
    return "\n".join(head + body) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.calibrate:
        sys.exit(0 if calibrate() else 1)
    rows = build()
    pub = render(rows, full=False)
    if a.check:
        cur = OUT_PUBLIC.read_text(encoding="utf-8") if OUT_PUBLIC.exists() else ""
        if cur.replace("\r\n", "\n") != pub:
            print("Rulings.md is stale: run rulings_list.py")
            sys.exit(1)
        print("Rulings.md is current")
        return
    OUT_PUBLIC.write_text(pub, encoding="utf-8", newline="\n")
    print(f"wrote {OUT_PUBLIC.name}: {len(rows)} rulings")


if __name__ == "__main__":
    main()
