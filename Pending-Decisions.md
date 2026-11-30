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
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m23**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m21 — [2026-11-30] Run the health checks on GitHub on a schedule, so they reach Stan without a session?

**The ask.** Today every check (`loop_health.py`, the pointer lint, the validators, `verify_pages_site.py`, the reproducibility gate) runs only when a session starts or someone remembers — so during the 108-day dormancy nothing ran, and today three safeguards were found dead **by hand**. Meta-wiki has the same hole (*"Nothing schedules it"*, catalog #55). What changed on 2026-11-30: every reader repo now publishes through GitHub Actions and `gh` is signed in, so a check can run on GitHub's machines on a timer, and **a failed scheduled run emails Stan** — the report reaches him during a dormancy instead of sitting in a file.

**Proposal.** One `health.yml` workflow per repo, weekly + on every push, **report-only** (it never blocks a deploy): run each checker's `--calibrate` first (detector-of-detectors — a checker whose poles fail fails the run), then the checks that need only the repo — pointer lint, hook-wiring (installed-vs-tracked can't run in CI, but *"every path a hook gates exists"* can), validators vs baseline, live-site guest-list check, decision-queue age. Machine-local checks (junctions, global hooks) stay in `loop_health`.

**Recommendation: yes, start with atu-method + readers-bofm.** It is the missing piece of Loop 4 (`4-process/improvement-loops.md`: *"an out-of-session scheduler… that fires into silence"*), and the email answers that document's objection that *"a scheduler firing into genuine dormancy produces reports nobody reads"*. **Cons:** a check that fails every week for a known reason (e.g. the stale baselines, m2) teaches Stan to ignore the emails — so each known failure needs an explicit, dated waiver in the repo, not silence; and it is one more moving part Stan can't diagnose himself (`2-evidence/external-practice.md:99`).

### m22 — [2026-11-30] Make "every ruling becomes a test case" the compounding loop?

**The ask.** The program's loops are **additive, not compounding** (`4-process/improvement-loops.md`, Summary): closing one class does not make the next cheaper, findings never become rules, and 911 BoFM overrides are bare lists with no reasons. In a normative, authored canon the compounding mechanism is not a wiki's cross-links — it is **replay**: each of Stan's rulings recorded as a case (verse, what the rules give, what he wants, why), and every rule change re-run against all of them before it ships, so each ruling makes the next rule change safer and cheaper. The pieces already exist but are unconnected: `readers-bofm` **a13** (pins carry reasons; check all 911 once), the ID'd Decision-Logs (a-, m-), `2-evidence/decision-log.jsonl` (437 unreviewed cases), and `proposal-loop-3.md`'s case ledger (never built).

**Recommendation: yes — adopt a13 as the first instance, then extend the same case format to every corpus.** **Cons:** the ledger *"may make the past authoritative"* (`proposal-loop-3.md:341`) — a ruling made under the old criterion would block a change m14 wants, so cases need a criterion-version stamp and m14 should land first; and it adds a record Stan's rulings must flow into.

> **m17–m20 and m16 come from the 2026-11-30 meta-wiki audit.** Its answer: adopt no new wiki machinery; fix the safeguards that are installed but not firing. Evidence: [[2-evidence/finding-meta-wiki-adoption-2026-11-30.md|finding-meta-wiki-adoption-2026-11-30.md]].

### m17 — [2026-11-30] Fix the three safeguards that look installed but don't run, and the four stale reader CLAUDE.md files?

**The ask.** Approve Claude doing four repairs (all verified 2026-11-30):
1. **GNT's commit gate is blind.** Every corpus trigger in `readers-gnt`'s pre-commit hook matches `data/text-files/v4/…`, which has not existed since 2026-05-24 (`b3e2547c`); 11 commits to the live Greek text since then were never gated. Fix: repoint to `v1.5/`, in the tracked copy and the installed copy.
2. **The four quieter reader CLAUDE.md files** (tanakh, gnt, lxx, vulgate) tell every session to "hand off" to an orchestrator that no longer exists, and cite `~/repos/atu-method/docs/`, which is gone. Fix: rewrite on `readers-bofm`'s "Work here. Do not hand off." pattern, keeping lxx/vulgate's "fabric first" status lines verbatim.
3. **The pointer lint can't see the reader repos** — `check_broken_pointers.py` skips `readers-` / `repos/` / `~` paths. Fix: widen it to reader CLAUDE.md files and indexes, with a calibration pole that must catch a `~/repos/atu-method/docs/` path.
4. **Nothing checks that a hook still fires.** Fix: a hook-wiring check in `loop_health.py` — installed hook == tracked hook; every path a hook gates exists — with both poles.

**Recommendation: approve all four.** They repair, they add no new process surface, and 3–4 make sure 1–2 can't silently recur.
**Cons.** Fix 1 has a consequence: once the GNT gate can see `v1.5/`, it will run GNT's validators on the next corpus commit — and their baseline is stale (`loop_health`), so it may start **blocking** GNT commits until the baseline question is settled (the same situation as `readers-bofm` a7 / m2).

### m18 — [2026-11-30] Two user-level hook settings — apply them, or let Claude?

**The ask.** Both live in machine-wide settings outside any repo, where Claude's edit was **blocked by the permission system**:
1. **Restore the `loop_health` SessionStart hook** (lost in the 2026-08-16 reinstall): add to `~/.claude/settings.json` → `hooks.SessionStart` an entry with matcher `startup|resume|compact` and command `py -3 C:/Users/bibleman/repos/atu-method/5-machinery/scripts/loop_health.py --brief`. Scoping verified: silent outside the project family, reports inside it.
2. **Repoint `~/.claude/hooks/inject_standing_defaults.py`** — it reads `"## STANDING BEHAVIORAL DEFAULTS"` from `~/.claude/CLAUDE.md`, where that section no longer exists (it is in `atu-method/CLAUDE.md`), so it exits silently on every resume.

**Options.** (a) Stan pastes them in himself. (b) Stan grants Claude permission for these two edits. (c) Move both into git-tracked project settings (`atu-method/.claude/settings.json`) so they survive the next reinstall — but then they fire only in atu-method sessions, not the reader repos.
**Recommendation: (b), with the hook's file path kept as-is.** One approval, and Claude verifies both fire. **Cons:** machine-local state is exactly what the reinstall wiped; (c) survives that and (a)/(b) do not — record it in the fresh-machine setup list either way.

### m19 — [2026-11-30] Plant known over-merges in every over-merge audit? (after m14)

**The ask.** Over-merge is the red line, and *"No validator detects over-merge"* (`readers-bofm/CLAUDE.md`) — only the adversarial audits see it. But today a clean audit cannot be told apart from a blind auditor. Meta-wiki's fault injection (TESTED there, 4/4 and 5/5 plants caught): seed 2–3 known-bad merges, drawn from Stan's own past rulings, into each audit batch; a clean verdict counts only if every plant is caught. This is CLAUDE.md #6 (calibrate every detector) applied to the audits.
**Recommendation: yes, after m14** — the plants must come from rulings that survive the criterion decision. **Cons:** medium build; Stan approves the seed set once; plants that are too obvious teach nothing, so they rotate.

### m20 — [2026-11-30] Pin each measurement to the corpus version it was taken on?

**The ask.** Figures quoted in CLAUDE.md files (e.g. BoFM F1 ≈ 0.67, *"never re-run"*) carry no record of which corpus they measured, so nothing says when they went stale. Record the commit each `2-evidence/` measurement used; report staleness as "N files changed since" (`git diff <sha>..HEAD`) instead of file age. The one practice from the code-repo field reports with no precedent here.
**Recommendation: yes, small.** **Cons:** in an active corpus the number is never zero — it reports how far a figure has drifted, not pass/fail.

### m16 — [2026-11-30] Clear the promotion backlog in one sitting, or retire the loop?

**The ask.** The capture-and-promote loops capture and never promote: **31 retractions, 0 promotions** across the reader repos; **4 lessons** open since 2026-08-09/11, each with a named candidate guard (`4-process/lessons.md`). The detectors work — `loop_health.py` already prints *"promotion has no trigger; run the audit"* — and Claude may not both count and promote (`4-process/collapsed-maturation-loops.md:68`). So the only missing step is Stan's ratification, and nothing puts the backlog in front of him. Surfaced by the meta-wiki audit ([[2-evidence/finding-meta-wiki-adoption-2026-11-30.md|finding]]); both critics named it.

**Options.** (a) **One sitting:** Claude prepares the four lessons and the one due retraction sub-pattern as yes/no items; Stan rules each. (b) **Retire** the retraction→promotion protocol formally — after ~6 months and 0 promotions, deleting a dead loop removes a surface (one field report did exactly this: *"I built that loop and deleted it whole. Not fabrication, dormancy"*). (c) Leave as is.

**Recommendation: (a), then decide (b) on what the sitting shows.** If the sitting produces rules, the loop is worth a cadence; if not, retire it. **Cons:** a sitting costs Stan an hour; and the one due retraction item collides with m14 (it counts *breath-tests retired* as a strike), so it should wait for m14 — see m10.

### m14 — [2026-11-30] The method's criterion: is the bidirectional test the sole judge of a break?

**The ask.** Four threads from August and today are one decision. (1) The board was named
`colometry-project` because good line breaks are the deliverable and the ATU claim is
unproven. (2) Gate 0 disqualified every outside yardstick (Skousen, te'amim, Marschall) for
measuring line breaks rather than thought — which stops being a disqualification if line
breaks are the product. (3) atu-nlp-wiki's AICTP ruling says a boundary is set by
*"convergence of cues, never a single arbiter"*, while [[CLAUDE.md]] says the bidirectional
test is the **sole arbiter**. (4) Stan's 2026-11-30 proposal: natural breath as a reason a
break may be taken (not must be). `readers-bofm` is already ruling BoFM-level instances of
this shape (a1–a5, a11, a12: "grammar says where a break is allowed, the reading decides
whether to take it").

**Options.**
- (a) **Keep the test as sole arbiter** — breaks are licensed only by §2.1/§2.2.
- (b) **Grammar decides where a break is allowed; the bidirectional test guards against
  stranded fragments; a read-aloud test decides which allowed breaks to take**, and
  success is measured against outside witnesses (Skousen lines, te'amim, the gold yardstick).
- (c) Convergence of several cues with no fixed precedence.

**Recommendation: (b).** It reconciles all four threads, turns "what is good colometry?"
into something measurable, and matches what `readers-bofm` is already doing case by case.

**Cons.** It reopens the method's central rule — a framework change under §7. Breath was
retired 2026-04-19, and no program can check a breath judgment. *Rhetorical-figure
smuggling* has been withdrawn three times (see m10), and *breath-tests retired* is one of
those strikes. And the non-finite predication ruling (m1) becomes decisive, but is
unexecuted. The `readers-bofm` Mosiah trial (a1–a4, a11, a12) is the evidence for this
decision; deciding before it reports would be deciding blind.

### m15 — [2026-11-30] Regenerate the 13 BoFM books that lag the code?

**The ask.** The reproducibility gate's first run
([[2-evidence/finding-bofm-reproducibility-2026-11-30.md|finding]]) found **437 of 6,604**
deployed verses are not what the current code produces. Alma and Words of Mormon match
exactly; the other 13 books were never regenerated after later rule changes. Regenerating
would split 280 verses further and merge 152.

**Options.** (a) Regenerate now, after the over-merge + atomicity audit of the 152 merges.
(b) **Wait for m14 and the Mosiah trial**, then regenerate once under whatever rules
survive. (c) Adjudicate the 437 individually first.

**Recommendation: (b).** If the criterion changes, regenerating now is done twice, and the
152 merge-direction verses sit on the over-merge red line either way.

**Cons.** The live reader keeps lagging its own code in 13 books meanwhile, so any reader
observation in those books is about stale output.

### m11 — [2026-08-08] Greenfield rebuild, or a new core with the old parts?

> **⚠ 2026-08-09 — the master proposal built on this entry is [[4-process/master-proposal-rebuild.md|WITHDRAWN]].** Its inventory was wrong on eight counts, including that a 62-spec YAML rule system already exists in `readers-tanakh/validators/specs/`. This entry's *question* stands; its framing of what exists does not. **Decide the reproducibility gate above first.**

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

> **2026-11-30:** gated on m14 — the criterion decides what a rebuilt core would implement.

### m13 — [2026-08-09] Rewrite git history to purge `private/` canon from the public repos?

> **2026-11-30 — only step 3 is still open.** Steps 1–2 are done: only `private/README.md` stubs are tracked, and all five sites now publish only their guest list via Actions (`CLAUDE.md` / `Pending-Decisions.md` → 404 on every domain; verified with `5-machinery/scripts/verify_pages_site.py`). The repos stay public, so history still holds `colometry-canon.md` and the GNT audit-trail files.

**Stan asked whether `.gitignore` actually hid the `private/` folders. Verified this turn: the ignore rules are correct in all five reader repos, but `.gitignore` never untracks a file that was already committed — and files were.**

**Currently tracked under `private/`, and serving HTTP 200 right now:**

| File | Site |
|---|---|
| `private/01-method/scholarship/README.md` | tanakh-reader.com |
| `private/03-sessions/2026-04-29-audit-waves/wave2-latter-prophets.md` | tanakh-reader.com |
| `private/03-sessions/2026-04-29-audit-waves/wave4-former-prophets.md` | tanakh-reader.com |
| `private/README.md` | lxx-reader.com |
| `private/README.md` | vulgate-reader.com |

**And the repos are public** — `github.com/bibleman-stan/readers-tanakh` and `readers-bofm` both return 200 unauthenticated. So **everything ever committed under `private/` is retrievable from git history**, including `private/01-method/colometry-canon.md` in the tanakh, bofm and gnt histories, plus eight GNT `private/01-method/audit-trail/*.md` files. Those return 404 on the sites — removed from HEAD — but they live in public history permanently.

**The irony worth noting:** `lxx-reader.com/private/README.md` is itself publicly served and reads *"This repo is public. Everything in `private/` is gitignored (except this README) and is never published."* The document asserting the folder is never published is proof that it is.

**Severity, stated accurately rather than alarmingly.** No credentials and no personal data are involved — the exposed material is methodology working notes and per-corpus method canon. But keeping the private method canon off public remotes is a standing project decision, and it has not held. This sits alongside the broader finding that [[CLAUDE.md]] and `Pending-Decisions.md` are served on every live domain.

**Recommendation, three parts in order:**

1. **Stop the live serving now** — `git rm --cached` the five tracked `private/` files, commit, push. Removes them from HEAD and from the sites within a Pages cycle. Cheap, reversible, no history rewrite.
2. **Fix the root cause** — move Pages off the repo root to an orphan `gh-pages` branch or Pages-from-Actions, per [[4-process/audit-repo-architecture.md|audit-repo-architecture.md]]. This is the only change that stops the *whole source tree* being published, and it fixes the [[CLAUDE.md]] exposure at the same time.
3. **Decide on history** — rewriting with `git-filter-repo` or BFG plus force-push is the only way to remove `colometry-canon.md` from public history. **This is your call, not mine.**

**Why history rewrite is genuinely optional.** GitHub's own guidance is to treat anything committed to a public repo as already compromised: clones, forks, and caches may retain it, so a rewrite reduces but does not eliminate exposure. Weigh that against the cost — force-pushing rewritten history across three repos breaks every existing clone and every commit SHA cited in the canon, and this repo's documents cite reader-repo SHAs extensively.

**Cons of acting.** Step 1 is safe. Step 2 changes the deploy path for five live sites and needs the reproducibility gate in place first, or a broken deploy will be indistinguishable from a broken build. Step 3 is destructive, invalidates cited SHAs across the documentation, and buys less protection than it appears to.

**Note on execution:** I cannot push — `readers-bofm/4-process/04-deployment-infra.md` records *"sandbox can't push — gets 403 proxy error."* I can stage steps 1 and 2 locally for you to push.

### m12 — [2026-08-08] Retire the wiki's `findings/`; make atu-method the loop-closer?

Worked out in the atu-nlp-wiki session 2026-08-08 and originally **recorded here because it existed only in that session's transcript**.

> **⚠ RE-VERIFIED 2026-08-08, later the same day — the paragraph below this one is now false and is kept only as a record of what changed.** The earlier text read: *"`findings/F-001-marschall-1ne3.md` is still present, `admin/maturation-loops.md` was never created."* Both clauses have since flipped. Re-checked in this turn: `ls -d findings` → **GONE**; `ls -la admin/maturation-loops.md` → **exists, 6,493 bytes, Aug 8 11:25**. The wiki session **executed D1 while this entry sat here claiming it hadn't.** Flagged independently by two sub-agents.
>
> **What this means for the decision:** D1 is no longer a proposal awaiting ratification on the wiki side — it is already done there, and this repo has not caught up. What remains open is *our* half: receiving F-001 into `2-evidence/`, redrawing Loop 5, the improvement→maturation rename, recording the loop-closer role, and the re-adjudication obligation. **It also demonstrates the exact failure it describes**: a dated verification claim about another workspace went stale within hours, and nothing here would have noticed.

**Stan's alternative, which that session judged better than its own proposal:** the wiki keeps improving from `raw/` alone and is **write-protected from the field entirely**; atu-method gets **read access** to the theory and becomes "the end of the loop on the measuring/modifying side." Two inputs to the wiki, no others: `raw/` (Stan curates) and synthesis grounded in `raw/`.

**Why it beats the `findings/` exception:** self-containment is the wiki's trust anchor; `findings/` was a hole in it and ratifying it would have legalized the hole. This removes the hole instead. It also gives the orphaned **findings→canon** edge an owner — that session's words: atu-method "is the one layer with read access to both the theory and the measurements," so carrying a measurement into a rule change "is atu-method's job."

**Third path, layered rather than competing:** a measurement that matures to publication rigor is admitted to `raw/` as an immutable source, needing no exception. Bar = the circularity guard: measured against an external standard, provenance-pinned and reproducible, scope-adequate, and **disconfirming findings admissible on equal footing**. F-001 fails it today (`status: pilot`, one chapter). Their framing: "a high bar with an empty shelf beats a low bar with a leak."

**If ratified, what changes here:**
1. Receive F-001 into `2-evidence/` (explicitly left for cross-repo coordination, i.e. this repo).
2. Redraw Loop 5: the findings→theory edge **disappears** — field measurements never reach the wiki directly. Replaced by atu-method reading the wiki read-only and adjudicating locally, plus a `raw/`-graduation edge gated by Stan.
3. Rename `4-process/improvement-loops.md` → maturation. *Improvement* implies monotonic accretion; the thesis matures by narrowing, retracting, and letting go, and the wiki's Purpose forbids the accretion reading ("adjudicate, **not** accrete support"). Four of six loops in that document are reported broken — that is maturation, not improvement.
4. Record atu-method's assigned role as loop-closer.
5. Add the **re-adjudication obligation**: a thesis-lens shift stales every adjudication made under the old lens. The wiki's version sweeps its Confirms/Collides; **ours is the rule-set audit** — rules derived under "syntactic closure is sole arbiter" go stale wholesale if the criterion moves to breath-bounded chunks. Same obligation, two sides.

**Recommendation: ratify, then execute 1–5 in that order.** *Why:* it dissolves a constitutional problem rather than patching it, assigns the one edge that had no owner, and keeps the wiki's trust anchor intact. *Cons:* the wiki and atu-method will diverge on purpose — the wiki's thesis page will keep saying the grain is right while this repo knows the deployed grain runs coarse — and someone must keep straight which layer is which. It also leaves the wiki showing **no** field evidence until something graduates, which is honest but looks empty.

**Also:** that session cites `atu-method/docs/04-process/improvement-loops.md`; there is no `docs/` since the 2026-08-07 reorg. Tell them.

### m9 — [2026-08-07] Framework §1's NOT-list — do the aural and rhetorical lenses stay excluded?

`1-method/framework.md` §1 says the apparatus does NOT "produce typography or oral-delivery markup" and does NOT "reveal rhetorical parallelism." Stan's 2026-08-06 correction — *"the whole point of colometry is to SHOW how the different types of cola (rhetorical, aural, cognitive) reveal the meaning and sense"* — names both of those as in scope.

**Recommendation:** amend the NOT-list to distinguish *what the apparatus reveals* from *what licenses a break*.

**Why:** the two lists are currently conflated. Rhetoric and prosody can be things the edition surfaces without being things that determine ATU boundaries — that is exactly the licensor / constraint / witness / candidate-generator distinction already in use for te'amim. Keeping the exclusion as written contradicts what Stan says the edition is for; deleting it wholesale would let rhetoric back in as a determinant, which the §2.2:116 firewall forbids for good reason.

**Cons:** any edit to §1 is a scope claim, Category B by §7.0's own diagnostic, and §1 is cited from every reader repo's canon. It also risks reopening the "rhetoric bandwagon" failure the canon has fought repeatedly — a NOT-list is a cheap defence and a nuanced replacement is a more expensive one to maintain.

### m10 — [2026-08-07] Count retraction strikes by distinct events, not log entries?

**The ask.** Surfaced while drafting the first promotions (closed as m3). The protocol
([[4-process/retraction-log-protocol.md|retraction-log-protocol.md]]) says *"the 3 strikes
need not all come from one repo"* — but a cascaded canon change is logged in every repo by
design, so pooling counts log entries and can triple one mistake. **Proposed amendment:**
strikes count distinct retraction events (date + retracted claim).

**Why it is still live.** The 2026-08-12 recount, applying exactly that rule, found one
sub-pattern at threshold — `rhetorical-figure smuggling` (breath-tests retired 2026-04-19,
stab-commata withdrawn 2026-04-23, three §3.7 subsections 2026-04-25). It was not re-queued.
It now collides with m14: promoting it would harden the rejection of breath at the moment
breath is being reconsidered.

**Recommendation:** adopt the distinct-events amendment; **hold** the promotion until m14 is
decided. **Cons:** holding a due promotion is the stall this loop already suffers from — it
needs a date, not an indefinite wait.
