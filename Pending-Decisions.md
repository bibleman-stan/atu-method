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
  (next: **m34**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

*m29–m33 come from the seven 2026-11-30 reviews (raw reports: `.archive/reviews-2026-11-30/`). Everything those reviews found that does **not** need a ruling (wrong counts, dead paths, stale status lines, miscitations) is Claude's to fix and is being fixed, not queued here.*

### m29 — [2026-11-30] Make the docs easier to navigate without moving folders (the IA review's "Option A")?

**The ask.** You asked whether there is a smarter way to organise things. The review's answer: the folders are fine; what loses you is the *content* — pending work spread over about seven places, Claude's working files mixed into your reading, and stale lines on the front pages. Option A fixes those surfaces and moves no folders:
1. **One rule for "what's waiting":** the board holds work, Pending-Decisions holds your rulings, and nothing else does. The live items in `memories/operational/_deferred_queue.md` and the decided-but-not-built rulings (m1, m2, m15, m19, m22) go onto the board; `readers-bofm/4-process/05-pending-tasks.md` becomes a pointer.
2. **The start page gets two new sections:** *"For Claude — you can skip these"* (`memories/`, `canon-index*`, `PROJECT-BRIEF`, `log.md`, `CLAUDE.md`, `.claude/`, `_old/`, `.archive/`) and *"Past proposals and audits (history)"*.
3. **Your vault stops mirroring Claude's folders:** `.archive/`, `.claude/`, `_old/`, `memories/`. Nothing changes in the repos. None of those vault copies carries notes today (`sync_vault.py`: the only annotated file is `framework.md`).
4. Remove the two memory files that exist twice (after comparing them), and give `readers-bofm` a root start page pointing to its index.

**Recommendation: yes.** About a dozen edits, no moves, low risk.
**Why:** the review measured the cost of moving folders — `framework.md` alone is cited by about 121 files, and section links by about 886 mentions — and found the payoff is in the surfaces, not the folder names.
**Cons:** (a) you would no longer see `memories/` in the vault; if you read those, say so and that part is dropped. (b) The board becomes load-bearing; if it lapses, work goes invisible again. (c) It leaves `4-process/` cluttered with dated records — that is m30.

### m30 — [2026-11-30] Move the dated proposals and audits out of `4-process/` into `4-process/records/`?

**The ask.** `4-process/` holds 20 files; about 6 are live process documents. The rest are dated records: four audits, three master proposals, three proposal-loop files, the draft promotions, compounding-vs-additive — plus `2-evidence/PROJECT-BRIEF-2026-08-08.md`, which is written for an LLM. Moving those 13 files to `4-process/records/` shrinks the live folder to what is current.
**Recommendation: yes, after m29.** **Why:** it is the one folder move whose payoff is clear, and its cost is bounded — about 25 citing files, repointed in one run of the `repoint-paths-safely` procedure, with the vault copies moved in the same step. `proposal-2026-08-06-criterion-reconstruction.md` stays put (it governs m1 until m14 lands).
**Cons:** link churn in about 25 files; any outside bookmark to those files breaks; and records are "never rewritten", so their own internal links are repointed but their text is not.

### m31 — [2026-11-30] Restructure framework.md together with the m14 amendment, in two commits?

**The ask.** Three reviews agree, and so does your vault note at line 46 (*"THIS IS SPECIFIC TO THE GNT, RIGHT?"*): §2 is meant to apply to every corpus but carries Greek-only tests (the ὅτι / deixis machinery, lines 46–52, built on Macula features) and about 45 lines of Book of Mormon English patterns (lines 56–99). The proposal:
1. **First, answer your eight vault notes on §1–§2** (the citation sweep has drafted answers; they are in m33 and the check-in).
2. **Commit 1 — relocation only, meaning unchanged:** the Greek tests move to a Greek rules page (`1-method/binding-rules-greek.md`); the English patterns move to `readers-bofm/1-method/colometry-canon.md`, which already says it holds BoFM rule detail. §2 keeps one short example per language and links out.
3. **Commit 2 — the m14 amendment itself**, through its §7.3 audit, small enough for the over-merge and atomicity audits to read closely.
4. §2, §2.1, §2.2 and the §7 numbers **and their exact heading wording** stay as they are — hundreds of links point at the full heading text.

**Recommendation: yes.** **Why:** the amendment is due anyway (m14, m9's §1 rewording, the re-adjudication obligation), and folding a relocation into it would make the audit unreadable; splitting it keeps each change checkable.
**Cons:** the rule set ends up spread across more files, and each per-language page then needs the same §7 change discipline as the framework.

### m32 — [2026-11-30] Get the reference grammars the citation work needs?

> **Corrected 2026-11-30, same day.** The first version of this entry said no Greek grammar was on disk. That was false: the review agents searched only `atu-nlp-wiki/raw/`, and Claude relayed the negative without checking. **BDF** (`work/koine-greek/raw/Blass-1961.pdf`), **Wallace 1996**, **Robertson 1914** and **Porter 1999** (same folder) and **Runge's *Discourse Grammar*** (Dropbox) were there all along. Whether a source is on disk is now answered only by `5-machinery/scripts/find_reference.py`, which searches all 19 shelves and is calibrated to find BDF and Quirk.

**The ask, corrected** — searched across every shelf with `find_reference.py`; only these are genuinely absent:
- **Joüon, the sections the current export skips:** §105 (הִנֵּה) and §§138–152 (§146, the subject pronoun). *(A `jouon.pdf` was being written to your Desktop at 9:45; Claude will check what it covers before asking again.)*
- **Early Modern English:** Barber, *Early Modern English*, or Görlach — none on disk; the framework's English claims currently rest on Present-Day English (Quirk).
- **Langacker,** *Foundations of Cognitive Grammar* (1987). Zotero holds only a 94-page excerpt of his 2013 *Essentials*; check whether that suffices before buying.
- **Smyth** (classical Greek) — not on disk; optional, since BDF/Wallace cover Koine.
- **Latin:** Allen & Greenough is public domain (1903); Claude fetches it — not part of this ask.

**Recommendation: yes, but small** — the Joüon sections and one EME grammar. The Greek work proceeds now on BDF and Wallace. **Cons:** your time in Logos; until then the affected footnotes read *[source needed]*.

### m33 — [2026-11-30] Your note at framework line 46: how should quote-status count?

Your note: *"IT SEEMS WISER TO SAY THAT IT SHOULD NOT BE THE ONLY REASON, BUT IT SHOULD BE TAKEN INTO ACCOUNT?"*
- **(a) Recommended:** *"Quote-status is not sufficient by itself; it counts only when shown by a deictic shift"* — i.e., the quoted words have their own speaker, "I", "you", "here", "now".
- **(b)** Your wording: quote-status is one factor among others, weighed but not decisive.

**Why (a):** it is what the rule already does mechanically, and it is the one defensible ground. Both grammars on your shelf treat direct speech as the speech verb's *object* (Quirk §14.29, p. 1022: *"the structure is defective without the direct speech"*; Joüon §157b, p. 555), so "the frame stands, the quote is its own line" is not a grammar rule. It is ours, and its warrant is the deictic shift (Quirk §14.28–32). **(b)** gives quote-status weight with no stated mechanism, which the bidirectional test cannot apply consistently.
**Cons of (a):** quote-status gets no independent weight. If what you were pushing against is exactly that, (b) is the honest choice, and the rule would then need a stated way to weigh it.

### m11 — [2026-08-08] Greenfield rebuild, or a new core with the old parts?

> **Current status — DEFERRED by Stan 2026-11-30, with a trigger:** *"let's revisit after we see how the new rules/loops/etc. handle a bofm-reader regeneration."* Revisit when the `readers-bofm` regeneration under the ported a1–a23 rules (m15) has run through the new machinery — health run, pins, case ledger, guards. Until then no one argues it either way, and there is no pending recommendation.
>
> *Background for the revisit, oldest first:* (1) 2026-08-09 — the master proposal built on this entry was [[4-process/master-proposal-rebuild.md|WITHDRAWN]] (its inventory was wrong on eight counts, including missing the 62-spec YAML rule system in `readers-tanakh/validators/specs/`); the *question* stands, that framing does not. (2) 2026-11-30 — the reproducibility gate it waited on has run (m7); m14 (b) answered its arbiter question (outside witnesses measure); and part of the decision record it diagnosed now exists (the ID'd Decision-Logs, `2-evidence/decision-log.jsonl`, and m22, rulings as replayable cases). Before the deferral, Claude's view was "keep and repair"; it stays on record here, not as an open ask. The text below is the 2026-08-08 original.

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
