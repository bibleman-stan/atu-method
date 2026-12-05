# Parse audit (Stan 2026-12-05)

**Why.** Stan: two agents hostile-audit all the parses; where both call something wrong, a third adjudicates; vexing cases or ones with large implications go to him. "This is not a theory problem, it's a mechanical one; but it can manifest as if it were because we're using faulty data."

**What is audited.** The live BoFM parse exactly as the engine reads it: readers-bofm's v0-cache, Skousen restorations, parse_repair at load, then the a61 overlay (`5-machinery/scripts/parse_audit/extract.py`, run with readers-bofm's `.venv` Python and atu-method on PYTHONPATH).

**Pipeline.**
1. `extract.py <book> <ch>...` dumps one chapter per file into `input/` (gitignored; derivable).
2. The `bofm-parse-audit` workflow: two line-blind Opus auditors per chapter check every token's UPOS, head and deprel against UD v2, quoting the guideline. A third agent adjudicates every token both flag.
3. `collect.py <run.json> <out.json>` turns confirmed rulings into a61-shaped overlay entries (plus upos and the old values), gated for tree validity per verse.
4. readers-bofm folds through its own gate (line diff to atu-method, two lenses on the lines) — never directly from here.

**Pilot, 2026-12-05** (`runs/pilot-2026-12-05.json`, `-confirmed.json`): 2 Ne 24, 2 Ne 33, Ether 13, 3 Ne 5, 3 Ne 19; 5,553 tokens; 15 agents; about 1.26M subagent tokens.
- Auditors' receipts matched the extraction exactly (verses and tokens) in all ten runs.
- Agreed and confirmed: 380 corrections, all passing the tree gate. One-auditor findings (splits): 61, not adjudicated.
- Must-finds: 2 Ne 33:13 *brethren* (→ vocative) and *ends* (→ NOUN, conj of the address), 3 Ne 19:24 *pray* (→ xcomp of *continue*) confirmed. Ether 13:20 *go* was found by one auditor only (B: acl of *word*), so it was not adjudicated: agreement alone misses real errors.
- Must-nots (tokens both a61 readers had judged correct: 2 Ne 24:26 *that*, *stretched*; 3 Ne 5:10 *plates*): none flagged.
- **The adjudicator is not yet calibrated: it confirmed 380 of 380 and rejected none.** A third judge that never refuses has not shown it can. The next run plants decoys (known-correct tokens presented as agreed findings) that it must reject, and adjudicates splits as well.
- Project-wide conventions the adjudicator flagged, to be set once before the full run: the clause of *it came to pass that* (on *come* or *pass*); causal *For* (mark/SCONJ or cc/CCONJ; the adjudicator chose both in different chapters); *neither* as cc; *insomuch that* as fixed mark; conj on the first conjunct; the extraposed subject of *it must needs be that* (w108).
