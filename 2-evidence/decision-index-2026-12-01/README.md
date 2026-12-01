# Decision index — every decision found in Stan's history, Mar–Dec 2026

> **Not a decision log. Do not cite a row as Stan's ruling.** These rows were extracted by machine and audited three times against their sources; **29–44% of sampled rows were wrong** (43% → 29% → 44%). The errors cluster in rows found only in commits or docs: they often credit Stan with Claude's engineering choices, Claude's deferrals, or questions still waiting on him. A row is a lead to check against its sources. Decisions of record are in `Decision-Log.md` (and readers-bofm's and atu-nlp-wiki's own logs).

**Why it exists.** Stan, 2026-12-01: *"sweep all the repos that are working together and dispatch an agentic horde to go back and identify ALL the decisions that have been made/proposed historically as well; we have probably missed a LOT"*. Filed as a searchable index by **m54 (a)**; the next step is to mine it for what is obsolete and what slipped through the cracks (board).

## Files

| File | Contents |
|---|---|
| `index-atu-method.md` | atu-method, cross-repo rules, and the readers with no log of their own (gnt, gnt-morph, tanakh, lxx, vulgate, rev-reader) |
| `index-readers-bofm.md` | readers-bofm |
| `index-atu-nlp-wiki.md` | atu-nlp-wiki (almost all already w-IDs or pre-ID rulings in its own log) |
| `index.jsonl` | every row, machine-readable, with the full source list — for agents |

Columns: **Key** (stable sweep key, not a decision ID) · **First** date · **Status** (ruled / superseded / overtaken / stale / duplicate / open → filed in a Pending-Decisions, or → work on the board) · **Origin** · **Decision** (with Stan's words where verified) · **Governs** · **Sources** · **Replaced by** · **Logged as** (the m/a/w ID if already in a Decision-Log).

**Origin** — *Stan (transcript)*: one of Stan's own turns is a source (most reliable). *Stan, per commit/doc*: no transcript; a commit or doc credits the decision to Stan (least reliable — the third audit failed 15 of 25). *Claude, recorded*: only commits/docs that do not credit Stan — treat as Claude's engineering, not Stan's decision.

**Quotes** appear only where they are Stan's own words: from his transcript turn, or quoted and attributed to him in the source; quotes of three words or fewer ("do it") were dropped.

## Sources

A source of the form `<chunk>.md#<timestamp>` points into the transcript extracts, which hold Stan's private chat turns and are **not in this public repo**: they are in Stan's Dropbox, folder `03-Biblical_Studies/atu-decision-sweep-2026-12-01/chunks/`, with the full working set (raw records, consolidation, audits, scripts, specs). `<repo>@<sha>` is a commit; `<repo>:<path>:<line>` is a file line.

Decisions about other areas of Stan's work found along the way (coursework, Zotero, vault, machine setup, personal) are excluded here and kept only in that Dropbox folder (`out4/export-other.jsonl`).

## How it was built

1. **Extract** — Stan's own typed turns, each with the assistant text before it, from every atu-family session transcript (including the gzipped archive), chunked (`extract_stan.py`, calibrated).
2. **Sweep** — 34 agents read every chunk and every repo's commit history and decision-bearing docs in full, one record per decision; every quote checked by script against Stan's turn.
3. **Consolidate** — 12 agents merged restatements per group, set status as of today, and checked open items against later rulings and the current canon (every raw record covered exactly once, checked by script); 4 merge passes joined duplicates across groups.
4. **Triage** — every open item checked against the current files, logs and board: real questions were filed (atu-method m55–m75; readers-bofm a45–a51; wiki w31), work went to the board, the rest marked stale or duplicate with evidence.
5. **Audit** — three independent adversarial audits on fresh samples; their point fixes are applied; the remaining error rate is stated above.
