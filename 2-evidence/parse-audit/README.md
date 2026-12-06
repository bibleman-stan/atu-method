# Parse audit (Stan 2026-12-05)

**Why.** Stan: two agents hostile-audit all the parses; where both call something wrong, a third adjudicates; vexing cases or ones with large implications go to him. "This is not a theory problem, it's a mechanical one; but it can manifest as if it were because we're using faulty data."

**What is audited.** The live BoFM parse exactly as the engine reads it: readers-bofm's v0-cache, Skousen restorations, parse_repair at load, then the a61 overlay (`5-machinery/scripts/parse_audit/extract.py`, run with readers-bofm's `.venv` Python and atu-method on PYTHONPATH).

**Pipeline.**
1. `extract.py <book> <ch>...` dumps one chapter per file into `input/` (gitignored; derivable).
2. The `bofm-parse-audit` workflow (copy: `5-machinery/scripts/parse_audit/workflow.js`): two line-blind Opus auditors per chapter check every token's UPOS, head and deprel against UD v2, quoting the guideline. A third agent adjudicates every token either auditor flags (one-auditor findings under a stricter bar: confirm only if the guideline clearly requires it), mixed with planted decoys from `adjud_items.py decoys` that it must reject; decoy rulings come back apart and never reach collect.
3. `collect.py <run.json> <out.json>` turns confirmed rulings into a61-shaped overlay entries (plus upos, the old values, and `single` for one-auditor findings), gated for tree validity per verse. A confirmed value that neither the parse nor any auditor proposed, or one against a stated convention, is held in `review` and never applied.
4. readers-bofm folds through its own gate (line diff to atu-method, two lenses on the lines) — never directly from here.

**Pilot, 2026-12-05** (`runs/pilot-2026-12-05.json`, `-confirmed.json`): 2 Ne 24, 2 Ne 33, Ether 13, 3 Ne 5, 3 Ne 19; 5,553 tokens; 15 agents; about 1.26M subagent tokens.
- Auditors' receipts matched the extraction exactly (verses and tokens) in all ten runs.
- Agreed and confirmed: 380 corrections, all passing the tree gate. One-auditor findings (splits): 61, not adjudicated.
- Must-finds: 2 Ne 33:13 *brethren* (→ vocative) and *ends* (→ NOUN, conj of the address), 3 Ne 19:24 *pray* (→ xcomp of *continue*) confirmed. Ether 13:20 *go* was found by one auditor only (B: acl of *word*), so it was not adjudicated: agreement alone misses real errors.
- Must-nots (tokens both a61 readers had judged correct: 2 Ne 24:26 *that*, *stretched*; 3 Ne 5:10 *plates*): none flagged.
- **The adjudicator is not yet calibrated: it confirmed 380 of 380 and rejected none.** A third judge that never refuses has not shown it can. The next run plants decoys (known-correct tokens presented as agreed findings) that it must reject, and adjudicates splits as well.
- Project-wide conventions the adjudicator flagged, to be set once before the full run: the clause of *it came to pass that* (on *come* or *pass*); causal *For* (mark/SCONJ or cc/CCONJ; the adjudicator chose both in different chapters); *neither* as cc; *insomuch that* as fixed mark; conj on the first conjunct; the extraposed subject of *it must needs be that* (w108).

**Conventions set 2026-12-05** (atu-method, from the pilot's flagged classes; UD v2 pages fetched that day; written into both prompts in `workflow.js`):
- Causal *for* opening a clause: SCONJ, mark; inside a sentence the clause is advcl. UD's English SCONJ, CCONJ and mark pages are silent on *for*; Stanza (trained on English UD) parses ", for I was very tired" as SCONJ mark + advcl, probed this day.
- *neither* / *nor*: CCONJ, cc (UD English CCONJ: "nor, as well as neither in neither…nor pairs").
- Coordination: later conjuncts attach to the first (UD conj: "the first conjunction is by convention treated as the parent").
- *insomuch that*: like *so that* (UD English fixed: mark(feel, so), fixed(so, that)). The analogy is ours.
- *it came to pass that*: one class, one rule, not per-token adjudication; excluded from the audit. UD's expl page gives expl for *it* and csubj on the main predicate, but is silent on which verb of *came to pass* heads it; the engine reads the clause as ccomp of *pass*. A class-level relabel, if ever needed, is one decision.
- *it must needs be that*: excluded until w108 is ruled.

**Adjudicator calibration, 2026-12-05** (`runs/calib-2026-12-05.json`): the pilot's agreed findings and splits re-adjudicated (adjudication only, 5 agents, about 0.58M subagent tokens) with 18 planted decoys: 15 mechanical (a personal-pronoun subject offered as expl, a determined object offered as obl, an attributive adjective offered as the verb's advmod) and the pilot's 3 must-not tokens with plausible wrong fixes. Score (`adjud_items.py score`): **all 18 decoys rejected; all 4 must-finds confirmed**, including Ether 13:20 *go* (acl of *word*), found by one auditor only. Real items: agreed 379 of 380 confirmed, one-auditor 52 of 61. Limits: the decoys are clearly wrong, so discrimination on subtle errors is unmeasured; one confirmed ruling (2 Ne 33:1 *mighty*) carried a UPOS its own reason contradicts, which is why collect now holds novel values for review.

**Model-tier trial, 2026-12-05** (Stan asked for a cheaper audit; same pilot chapters, same prompts). Reference: the 394 items both the Opus calibration adjudicator and the Sonnet adjudicator confirmed. The reference grows out of the Opus auditors' findings, so it favours Opus; the gaps below are too large to be that bias alone.
- **Adjudicator** (`runs/bake-adj-{sonnet,haiku}-2026-12-05.json`): both rejected all 18 decoys and found all 4 must-finds, so the clear decoys do not separate the tiers. On real items Sonnet applied the new conventions (the Opus calibration predates them; its prompt carried none), but on items one auditor flagged it rejected about 14 that Opus confirmed, several of them Opus's better reading (2 Ne 33:2 *cast … away* compound:prt; 3 Ne 19:36 *as ye have seen* on *great*). Haiku differed from Opus on 23 analyses and left 24 Opus-confirmed items undecided.
- **Auditors** (`runs/bake-audit-{sonnet,haiku}-2026-12-05.json`, audit only). Recall of the reference: Sonnet 0.58 per auditor, 0.73 the two together, 0.42 flagged by both; Haiku 0.39–0.41, 0.52 and 0.28. Sonnet wrote 265 malformed case keys ("24", "1 neither"), 40 unrecoverable; Haiku 55, 14 unrecoverable. Malformed keys silently break the pairing of the two auditors.
- **Decision:** Opus auditors and an Opus adjudicator for the full run (Stan: "if not, we do the ugly and expensive; it needs fixing").

**Full run launched 2026-12-05** (Stan: "launch the remaining books at opus before 9pm"): every chapter not in the pilot, 234 chapters (22 + 31 + 181) in seven workflows (1 Nephi; 2 Nephi; Jacob–Mosiah; Alma 1–30; Alma 31–63; Helaman, 3 Nephi, 4 Nephi; Mormon, Ether, Moroni), three decoys per chapter (fewer where a kind has no candidate). The workflow takes a compact chapter form (`{key, v, t, d}`) that expands to the same prompts. Two decoys were dropped by hand before launch because the planted fix may be right: 3 Ne 7:22 *show forth signs* (*forth* is the verb's particle) and 3 Ne 29:8 *any longer hiss*.
