# Pending Decisions — atu-method

Open decisions only — each one **Stan's to make**. Each carries the ask, the options,
a recommendation, why, and its cons (per
`memories/operational/feedback_always_recommend_in_options.md`). If this file has no
entries, nothing is waiting on you. Decisions already made are in
[`Decision-Log.md`](Decision-Log.md).

**Every decision has a permanent ID — `m1`, `m2`, `m3` …** (`m` for atu-**m**ethod;
`readers-bofm` uses `a`, so two repos never both have an "a1").
- **To close one, say so by ID:** *"close m11: new core"*.
- **When closed, it leaves this file** and is entered in the log under the same ID.
- **An entry already answered by a decision Stan has made is OVERTAKEN: Claude verifies that against the files, closes it, and logs it as overtaken — it is not left open with a "recommend close".** (Stan, readers-bofm 2026-11-30: *"if entries are overtaken, remove them"*; and here: *"if it is moot, it is moot"*.)
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m35**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open


### m34 — [2026-11-30] Rename the pipeline stages: sequential numbers, and a deployed folder named for what it is?

**Your ask** (via the readers-bofm session): framework §3 labels the stages *v0 → v1 → v1.5 → v2 (optional LLM) → v3 (editorial)*, then says the final rendering is committed to `data/text-files/v2/`. You find that unintuitive — *"should it not be v0 → v5?"* — and there is a real collision: **"v2" names both the LLM-adjudication stage and the deployed folder**, and the folder names differ per repo (BoFM `v2/`, Tanakh `v2/heb/`, GNT, LXX and Vulgate `v1.5/`).

- **(a) Recommended — renumber the stages in the documents now; rename folders later, separately.** Stages become **v0 source · v1 parse / clause atoms · v2 binding rules (was v1.5) · v3 LLM adjudication, optional (was v2) · v4 editorial review (was v3) · v5 published edition**, with a one-line old→new map in framework §3. The deployed folders get a name that says what they are (e.g. `data/text-files/edition/`) — **never a stage number again** — done as one cross-repo move later (builders, validators, Pages guest lists and the vault all name them).
- **(b)** Do both now in one sweep.
- **(c)** Keep the current labels and add only the old→new note.

**Why (a):** the documents are cheap to change and the confusion is in the documents; folder renames touch every builder, validator, Pages guest list and the live sites, so they belong in one planned move (`repoint-paths-safely`), not bundled with a wording change. Naming the folder by role ends the collision for good.
**Cons:** for a while the docs say "v5 published edition" while the folders still say `v2/` and `v1.5/` — the map in §3 has to carry that; and every older commit message and finding keeps using the old numbers.

### m11 — [2026-08-08] Greenfield rebuild, or a new core with the old parts?

> **⚑ Your trigger has fired (2026-11-30, `readers-bofm` `7041a6d`) — this is ready for your ruling.** You deferred it *"after we see how the new rules/loops/etc. handle a bofm-reader regeneration."* What the regeneration showed:
> - **It went through the new machinery end to end:** your a1–a29 rulings ported to code; a per-violation comparison built and calibrated before the commit gate was re-baselined (m2/a7 — no bypass); your hand edits carried as pins; damaged parse trees repaired first by the same evidence-first method; atu-method's health run green.
> - **It measurably improved the edition:** gold-yardstick F1 0.727 → 0.764, over-merges (your red line) 165 → 134; 1,280 of 6,604 verses changed.
> - **What it exposed:** 40 parse trees still malformed (render correctly; no repair found); validators still read an older parse (`llm-direct`, a26); the Rule 7 validator predates a21; sermon and liturgical F1 slightly down; the replayable-case ledger (m22) is not built yet, so "does the old core carry the new criterion?" is answered for one regeneration, not proven.
>
> **Recommendation: close as "keep and repair" — no greenfield.** The core carried a full regeneration under a new rule set with measurement at every step; the defects it exposed are repairable in place, each already on the board. **Reopen only if** the m14 amendment or m22's case replay shows the current core cannot carry them.
> **Cons:** I am not neutral — I built or touched much of what this keeps. The evidence is one regeneration of one corpus. And a full greenfield would force every convention to be re-justified, which "keep and repair" does not.

> **Current status — DEFERRED by Stan 2026-11-30, with a trigger:** *"let's revisit after we see how the new rules/loops/etc. handle a bofm-reader regeneration."* Revisit when the `readers-bofm` regeneration under the ported a1–a23 rules (m15) has run through the new machinery — health run, pins, case ledger, guards. Until then no one argues it either way, and there is no pending recommendation.
>
> *Background for the revisit, oldest first:* (1) 2026-08-09 — the master proposal built on this entry was [[4-process/records/master-proposal-rebuild.md|WITHDRAWN]] (its inventory was wrong on eight counts, including missing the 62-spec YAML rule system in `readers-tanakh/validators/specs/`); the *question* stands, that framing does not. (2) 2026-11-30 — the reproducibility gate it waited on has run (m7); m14 (b) answered its arbiter question (outside witnesses measure); and part of the decision record it diagnosed now exists (the ID'd Decision-Logs, `2-evidence/decision-log.jsonl`, and m22, rulings as replayable cases). Before the deferral, Claude's view was "keep and repair"; it stays on record here, not as an open ask. The text below is the 2026-08-08 original.

Stan: *"I fear we need to blow up the current system and build a greenfield… the current system seems too complex and dysfunctional to maintain; there was not enough forethought given to the engineering design workflow; there are a lot of good pieces, but they might not be from the right LEGO sets, or at least not assembled correctly."*

**The forethought criticism is correct and I concede it without qualification.** The loops were written up on 2026-08-06 — *after* three years of accreted machinery. Nothing was designed against a workflow spec; it was assembled and then described.

**But "too complex" is not what the measurement says.** Counted 2026-08-08, excluding `.venv/`, `private/`, `_old/`, and generated `data/` (the first count returned 9,441 scripts for `readers-bofm` — all but 153 were a vendored virtualenv, a miscalibrated scan of exactly the kind this repo keeps catching):

| repo | authored .py | validators | prose .md | commits |
|---|---|---|---|---|
| atu-method | 42 | 0 | 183 | 143 |
| readers-tanakh | 101 | 27 | 66 | 447 |
| readers-bofm | 153 | 43 | 67 | 1,149 |
| readers-gnt | 118 | 3 | 47 | 607 |
| readers-lxx | 22 | 1 | 6 | 17 |
| readers-vulgate | 34 | 1 | 5 | 19 |

~470 authored scripts and ~374 prose files is a **medium** system, not a sprawling one. What is disproportionate is the **coordination surface** — 75 validators, 3 cascading [[CLAUDE.md]] files, 106 memories, 6 repos — relative to the product, which is 4 live sites.

#### The actual defect: one architectural omission with six symptoms

Every dysfunction found today traces to a single missing thing — **there is no decision record**:

| symptom | how it traces back |
|---|---|
| `overrides.json`: 911 keys, **all 911 values bare lists** (verified) | no verdict, rule, adjudicator, or date — so a rule change cannot be tested against past calls |
| retraction→promotion has **never fired** in the program's history | no unit that counts as a distinct event; the protocol pools log entries instead |
| findings don't integrate (5.80 vs 12.84 links/page) | no anchor for a finding to attach to |
| validator baselines dead as controls | drift is a bare count, not a per-violation list |
| **no external arbiter** — the Isaiah oracle turned out rule-derived | never designed in; discovered by audit, not by construction |
| §7.5 declared on 24% of canon commits | the audit record is prose, not data |

That is not six problems. It is one omission, and it is exactly what a "design the workflow first" pass would have produced.

#### The fact that decides greenfield-vs-rebuild

**The past decisions are already lost.** Those 911 adjudications have no verdicts to recover; the reasoning is gone. So a greenfield does not *cost* us them — and equally, **we do not need a greenfield to start recording them properly.** The clean decision layer is available either way, because it does not exist yet in either world.

Meanwhile the assets that look expensive are mostly **portable, not re-earned**: BHSA, Macula/N1904, and PROIEL→TF are external imports that re-import mechanically; the closed routes, the 14-rule Hebrew catalog, and the negative knowledge (parser training lost 21–6; genre is never a criterion; punctuation has zero force) are prose that copies. What genuinely does not port is the generators — `bofm_generate.py`, `build_books.py` — which encode instance-by-instance correctness earned over 1,149 commits, with **no live regression control**, since every baseline is stale.

**Recommendation: greenfield the CORE, not the repo — and answer the arbiter question first.**

1. **Settle the arbiter question before building anything.** Both sub-agents converged that we have no external arbiter. Candidates that are genuinely not rule-derived: Masoretic *te'amim*, Skousen's manuscript lineation, Marschall's syllable bands. **If none is adequate, no architecture fixes this** — the system would be additive by nature and should be run that way. This is cheap to answer and it gates everything.
2. **Design the decision record from scratch**, with a real contract, as the new spine. Not retrofitted onto `overrides.json`'s shape — that shape is the defect.
3. **Demote everything existing to inputs.** Substrates, corpora, rule catalogs, deployed editions become sources feeding the spine; nothing is authoritative until re-expressed as cases.
4. **The live sites keep serving off the old path** while the spine is built.

**Why this over a full greenfield:** the broken layer does not exist yet, so building it fresh costs the same either way — while a full rebuild also re-does substrate wiring, generators, and deploys that are *working*, and does it without regression control.

**Why this over "just refactor":** refactoring in place has a specific known failure — you keep the dysfunction because it is load-bearing. The record has to be designed against a contract, not grown out of what is there.

**Cons, stated plainly.**
- **I am not neutral.** I built or touched much of what I am recommending we keep, and "rebuild the core, keep my parts" is exactly what a sunk-cost defence sounds like. Weigh this accordingly.
- **Strangler-fig rebuilds stall.** The characteristic failure is two systems running forever, which is worse than either. If this is chosen it needs a date at which the old path is retired, decided in advance.
- **It does not address the coordination surface** — 3 [[CLAUDE.md]]s, 106 memories, 75 validators — which is a real part of what feels unmaintainable and would survive untouched.
- **If the arbiter question fails, step 1 is the whole answer** and steps 2–4 are wasted motion. That is a feature (it fails cheap) but it means this plan may terminate at step 1.
- **A full greenfield has one advantage this forfeits**: it forces every convention to be re-justified, and some of ours — the five-tier scheme, per-repo naming drift, the memory namespace — have never been justified at all.
