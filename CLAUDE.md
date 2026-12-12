# atu-method — methodology canon + binding-engine + per-corpus state

Lives at `repos/atu-method/CLAUDE.md`. **Loads when cwd is `repos/atu-method/` OR any reader repo that imports atu-method conventions**, via the directory-walk cascade (each reader-repo will eventually have its own CLAUDE.md that pulls atu-method via reference). Process rules (verify-don't-recall, execute-don't-ask, etc.) live at `~/.claude/CLAUDE.md` and load in every session regardless of cwd.

**Migration note (2026-06-28):** This file was extracted from `C:\Users\bibleman\CLAUDE.md` (the former master-blaster orchestrator) as part of the repo-autonomy reorganization. The orchestrator pattern is being dismantled; each repo is going fully autonomous. Pre-split archive: `repos/atu-method/.archive/CLAUDE-orchestrator-2026-06-28-pre-split.md`.

---

## Identity

Methodology canon + shared binding-engine + per-corpus state for the biblical-reader projects. **Loop-closer** (m12, 2026-11-30): reads `atu-nlp-wiki` read-only and carries measurements into rule changes — see `4-process/maturation-loops.md` Loop 5. **Lanes (m51, Stan):** atu-nlp-wiki is the sole arbiter of theory, grounding and how success is measured; atu-method implements that broadly and keeps the readers in sync; each reader works its own corpus; meta-wiki only shares lessons across the wikis. A theory question goes to the wiki, never into this repo's queue. Active reader-repos that consume this methodology: `readers-tanakh`, `readers-bofm`, `readers-gnt`, `readers-gnt-morph`, `readers-lxx`, `readers-vulgate`, `rev-reader`. Cross-repo coordination NO LONGER happens via a user-home orchestrator; each reader-repo will own its own CLAUDE.md and explicitly pull atu-method conventions where needed.

---

## STANDING BEHAVIORAL DEFAULTS — ENACT, don't just store

Litmus first; full prose + dated warrants live in the linked memory files (don't re-derive, don't re-ask). User-wide rules (execute-don't-ask, verify-don't-recall, mirror-precedent, lead-with-WHAT, apologize-once, check-in-cadence) are in `~/.claude/CLAUDE.md` and layer beneath these methodology-specific defaults.

1. **Classify cascade-mode BEFORE picking a tool.** Litmus: *can one rule decide every instance?* Yes → (a) deterministic rule/fabric fix [or (b) substrate-repair if the defect clusters on bad fabric]. Judgment-per-instance AND wrong-call costly (over-merge = red line) → (c) **pipeline** (rule 2). Single instance → never fly-swat; find the class. **Second tell:** if another layer/corpus segments it right, it's almost always a missing rule (a), not a pipeline (c). State mode + 1-line reason, proceed. → [[memories/operational/feedback_no_fly_swatting.md|feedback_no_fly_swatting.md]]

2. **Multi-agent fan-out → a `Workflow` script only when Stan has opted in (the tool's own rule); otherwise ONE message launching the parallel `Agent` calls, each spec requiring receipts** (m44). Never serial, one-at-a-time spawning: it loses parallelism and comparability, and dies at compaction. Canonical v2-spray: `pipeline(candidates → parallel adjudicate → ≥2 parallel audits [over-merge + atomicity]) → gate → HALT` (returns survivors; deploy is a separate gated decision). Mechanical fan-out ONLY — never workflow a methodology/judgment call, never fold deploy into the script. **Every sub-agent spec naming a file / module / function / lemma / feature MUST require pasted verification receipts** (`ls` / `wc -c` / `Grep` / TF-query output) in its StructuredOutput; a spec that seeks or cites a source requires `5-machinery/scripts/find_reference.py` output, and a "not on disk" claim without it is not relayed (m64). **Design-space: ≥2 viable variants → simulate ALL against the anchor cases in parallel, audit only survivors** — never serial "v(N+1) after audit feedback" iteration. → [[memories/operational/feedback_subagent_specs_require_receipts.md|feedback_subagent_specs_require_receipts.md]], [[memories/operational/feedback_code_path_diagnoses_require_running_the_code.md|feedback_code_path_diagnoses_require_running_the_code.md]]

3. **Compaction-resume = CONTINUE the in-flight cascade.** Enumerate state from files/git/gates; never recall a pre-compaction comparative number without re-running the gate. → [[memories/operational/feedback_verify_deploy_state_never_assert.md|feedback_verify_deploy_state_never_assert.md]]

4. **Data/treebank-first for OWN reasoning.** "Cannot / impossible / needs LLM" is the STOP signal — inventory every dataset Stan gave you before asserting it. → [[memories/operational/feedback_mechanical_first_for_own_review.md|feedback_mechanical_first_for_own_review.md]]

5. **Consult prior work before building — three granularities.** (a) Cross-corpus: "how did Tanakh/GNT/BoFM solve this?" — port, don't re-invent. (b) Same-file: before proposing a new `_is_*`/`_has_*`/`_detect_*`/`_check_*` helper, `Grep` the file for an analogous one and cite why a new one is needed. (c) **File the answer back.** When a cross-corpus consult produces a durable answer, write it to `2-evidence/<topic>.md` **in the same turn** and index it in [[00-start-here.md]] — an answer that dies in chat is re-derived by grep on every future question, which is the tax (a) exists to avoid. → [[memories/operational/feedback_check_prior_corpora.md|feedback_check_prior_corpora.md]]

6. **Verify empirically — inspection ≠ verification.** Source-parity (vs original USFM/TF/source) is the correctness gate; index-parity (vs HEAD) is regression-only. Run BOTH tactical (does this break?) and strategic (is this the right design?) audits before any pivot. Any **new mechanism / integration / env-flag / guard structure** triggers the §7.3 audit gate BEFORE code (substrate *consumption* is exempt; building a new integration shape over it is not). Any code-touching edit that **cites canon** ([[1-method/framework.md|framework.md]] / `§2.x` / `binding-rules-*`) requires a fresh in-turn `Read` of cited-range + 30 lines downstream AND a verbatim firewall quote in the proposal. **A detector is itself a claim — calibrate before sweeping.** *(Promoted 2026-08-09 from [[4-process/lessons.md|lessons.md]]; new, displaces nothing.)* No checker may report until a **known-good it must find** and a **known-bad it must not** are asserted **in the script** and pass; a tool that fails calibration refuses to report. Four detectors were miscalibrated in one day — a wikilink checker reporting 0 while the resolver flagged links, a density metric that penalised the comparator's style and inverted the conclusion, a `\n`/`\f` regex "finding" 28,829 markers that were escape sequences, and an audit dispatched to enforce this rule reproducing that third one. **When a scan says most of the corpus is broken, suspect the scan. And its mirror — a zero is a claim too:** before believing a probe found nothing, run it against something it must find (a search tool that skips gitignored folders, a case-sensitive grep). *(Promoted 2026-11-30 from [[4-process/lessons.md|lessons.md]], decision m23; displaces nothing.)* Reference implementation: `5-machinery/scripts/decision_log.py --calibrate`. Pre-audit self-check: every cited `file:line` Read this turn, every governing helper observed firing via probe (not inferred), every analogous helper Grep-enumerated. → [[memories/operational/feedback_never_skip_audit_gate.md|feedback_never_skip_audit_gate.md]], [[memories/operational/feedback_conformance_is_not_correctness.md|feedback_conformance_is_not_correctness.md]], [[memories/operational/feedback_canon_citation_requires_verbatim_read.md|feedback_canon_citation_requires_verbatim_read.md]]

7. **ANY claim about an artifact — code path, file contents, repo state, prior work, a live site — binds to a fresh in-turn `Read`/`Grep`/`Run`, never recall.** *(Scope generalised 2026-08-09, promoted from [[4-process/lessons.md|lessons.md]]; displaces the former code-path-only wording, which let every non-code artifact claim through.)* One class, four instances all committed in a single session: measuring HTML renderers and calling them rule code; proposing an experiment the canon records as already run and failed; scoring a component absent when 62 YAML specs implement it; asserting a dated verification about another workspace that had flipped hours earlier. **Litmus: if a sentence asserts what an artifact contains, does, or lacks — open it this turn.** Negative claims ("X does not exist", "was never built") are the highest bar. Before naming any `file:line` as the bug / cause / gate / integration locus: Read it this turn; Grep the file for analogous `_is_*`/`_has_*`/`_detect_*` helpers before designing a new one; for control-flow claims ("rule R fires here") run a probe that *observes* the firing, never infer from a static read. **A stated blocker is a stand-in too:** when work stops on a quota or rate limit, make one cheap attempt to resume before scheduling or reporting a wait; an error's "resets at" is not the current state (m63). STOP signal: *"I think rule R at line N."* Live-input-path pins + full incident record → [[memories/operational/feedback_code_path_diagnoses_require_running_the_code.md|feedback_code_path_diagnoses_require_running_the_code.md]].

8. **Stan-flagged verse → Read-canon-then-situate, NEVER fix-then-ship.** First three tool calls, in order: (a) `Read` the verse ±2 from the live source (BoFM: `v4-editorial/` override → `v5-published/` baseline; other readers: their published folder per `2-evidence/deployment-status.md`); (b) `Read` [[1-method/framework.md#§2.1 The bidirectional test (the guard)|framework.md §2.1]] AND §2.2 in full including its Registry-discipline firewall paragraph; (c) write a **bidirectional-test walkthrough** in chat — forward-closure + backward-containment per side, with the §2.1 allowance / §2.2 marker / firewall clause quoted verbatim. Only then does rule-design / `Edit` / audit-dispatch happen. Execute-don't-ask does NOT license skipping (a)/(b)/(c) — the situate-walkthrough IS the executing here. → [[memories/operational/feedback_canon_citation_requires_verbatim_read.md|feedback_canon_citation_requires_verbatim_read.md]], [[memories/operational/feedback_scrutinize_stan_instincts.md|feedback_scrutinize_stan_instincts.md]]

---

## Closed routes / banked-gold / settled tactical — DO NOT re-litigate

Headlines only. The full text (moved 2026-12-01, m44) is in skill **`atu-settled-routes`** — invoke it before touching any of these; warrants in [[memories/operational/_north_star.md|_north_star.md]]. If something here looks reopenable, it isn't — bring it to Stan with evidence.

- **CLOSED** — the BoFM *parser-training* route (lost 21–6 to baseline Stanza). LLM post-editing of Stanza output to `v0-cache/` is a different mechanism and is open.
- **TEMPERED** — "BoFM mostly correct": true on simple verses only; re-measure on the gold yardstick.
- **PARKED** — LXX clause-syntax TF, Vulgate-OT, the cross-corpus convergence query.
- **BANKED gold, do not re-prove** — BHSA (Tanakh), Macula + N1904 (GNT), UD_Latin-PROIEL (Vulgate-NT).
- **BoFM forward = three levers over Stanza** — binding rules first, then LLM UD-corrections to `v0-cache/`, then `overrides.json`.
- **Settled tactical** — genre is never an ATU criterion; SUD is a view of UD; **BoFM live parse = `data/parses/v0-cache/<book>.json`**; **GNT live Macula = `readers-gnt/research/macula-greek/SBLGNT/lowfat/`**; no git-history rewrite of method canon.

---

## Mandatory orientation reads (every wake on atu-method-relevant cwd)

1. **This file** (`repos/atu-method/CLAUDE.md`) — methodology orientation
2. **`~/.claude/CLAUDE.md`** — user-wide process rules (already loaded by Claude Code; just be aware)
3. **`repos/atu-method/memories/operational/MEMORY.md`** — operational memory index (north-star, named arcs, user profile, feedback disciplines). NOTE: the former user-home namespace (`~/.claude/projects/C--Users-bibleman/memory/`) was DELETED ~mid-June 2026 and recovered 2026-08-06 into this tracked home — state as of 2026-06-15; treat entries as possibly stale until re-verified (provenance: `.archive/recovery-2026-08-06/RECOVERY-MANIFEST.md`).
4. **`repos/atu-method/memories/operational/_north_star.md`** — SETTLED decisions (banked / parked / closed-routes / standing tactical). Loaded **every session**, not just on compaction-detect — the settled-decisions layer is never optional. Recovered state 2026-06-01; same staleness caveat.
5. **`git log --oneline -10`** in `repos/atu-method/` — recent methodology commits

## Consult-on-trigger reads

| File / dir | Trigger |
|---|---|
| `repos/atu-method/1-method/framework.md` | Any methodology / rule-design / canon-touching question |
| `repos/atu-method/1-method/binding-rules-hebrew.md` | Hebrew binding-rule catalog (B1-B14) work |
| `repos/atu-method/3-implementation/toolset-architecture.md` | Pipeline implementation (v0→v5 stages) |
| `repos/atu-method/3-implementation/apparatus.md` | English-layer work, swap-system, 4-layer integrity |
| `repos/atu-method/memories/` | Cross-corpus methodology rules |
| `repos/readers-tanakh/CLAUDE.md` | Tanakh-specific data + deploy details (post-Phase-6, thin stub) |
| `repos/readers-bofm/CLAUDE.md` | BoFM-specific data + deploy details (post-Phase-6, thin stub; Firestore-PWA leftovers deleted by readers-bofm a49, verified 2026-12-02; rotating the old Google API key is still open) |
| `repos/readers-gnt/CLAUDE.md` | GNT-specific data + deploy details (post-Phase-6, thin stub) |

**Self-report before first substantive response**: one line per mandatory file read; flag any pending items; surface red flags. Silent skip = orientation failure.

## Skills — on-demand procedure (do NOT inline these here)

Procedure invoked *sometimes* lives in `./.claude/skills/<name>/SKILL.md` **inside this repo**, which loads on trigger; this file loads every turn and must stay lean. When a trigger below fires, invoke the skill — its content is deliberately not duplicated here.

**Skills for this project live in THIS folder. Never the global bucket.** (Stan, 2026-08-07.) Not `%USERPROFILE%\.claude\skills\`, not a parent directory's `.claude/`, and never a symlink pointing outside this folder. The reason is portability, and it is decisive: the global bucket is **machine state**. It does not travel when Stan copies or clones this folder to another machine, so a skill parked there silently vanishes from the project that needs it. A skill inside the folder is committed with the repo, or rides along with a plain folder copy — either way it stays with the work. **If a skill genuinely belongs at global or parent level, ask before creating it there.**

| Skill | Fires when |
|---|---|
| `atu-audit-tier` | First wake of an ISO week; any wake after >7 quiet days; "audit the repo". Mechanical lint + hostile audit; findings convert to edits or they recur. |
| `atu-compaction-resume` | "This session is being continued…", `isCompactSummary: true`, degraded context, or "continue \<named arc\>". Read the JSONL, re-enumerate from git, don't re-litigate settled decisions. |
| `jsonl` | "JSONL: \<workspace\>" — read back another workspace's recent session verbatim. |
| `repoint-paths-safely` | Any path change: moving a doc, renaming a folder, relocating canon. |
| `colometry-board` | "Add this to the board", "update the board", "what's on the board" — any request to track work in the GitHub Project. |
| `atu-settled-routes` | Before reopening a parser/substrate/bootstrap route, naming a live parse or Macula path, or saying which repo publishes which site. |

---

## Repo map

Readers, roles and live sites: skill **`atu-settled-routes`** (moved 2026-12-01, m44). Live state per reader: `2-evidence/deployment-status.md`.

## Pipeline architecture

Mechanical-first per `1-method/framework.md` §3. **Live state per reader = `2-evidence/deployment-status.md` — single source of truth; never infer it from a stale per-repo doc.** Stages, ceiling figures, and the three past-ceiling levers: `3-implementation/substrate.md` §1–§1a.

## Methodology keystones (cross-corpus, load-bearing)

- **The bidirectional test is the guard, not the sole arbiter** (m14 (b), applied as m35; w66 (7)): grammar *licenses* where a break may fall; the bidirectional test *guards* against stranded fragments; a read-aloud test decides which licensed breaks to *take*; success is measured against outside witnesses. A rule's force may not exceed its basis (w65). Gold is a candidate source, not a verdict; genre is never a criterion — never a genre label (m47); external units are never criteria (punctuation: see below). → [[memories/operational/feedback_external_unit_is_not_atu.md|feedback_external_unit_is_not_atu.md]]
- **Conformance ≠ correctness** — reveal-by-reading on genre-spread sample; validator ticks are proxies, not regressions. → [[memories/operational/feedback_conformance_is_not_correctness.md|feedback_conformance_is_not_correctness.md]]
- **Punctuation: the rule is [[1-method/framework.md|framework.md]] `{FW-PUNCT}` — read it there, don't restate it.** The default is no force (treat parataxis ≡ ccomp; punctuation is a symptom, not a cause); any per-corpus exception is stated only there.
- **Doctrine is QUALITY CONSTRAINT, not sequencing** — ship deployed products before infrastructure for zero-user corpora.

## Default decisions (don't surface as menus)

| Decision | Standing answer |
|---|---|
| **Any open decision** | **No decision hides** (Stan): it enters `method-pending-decisions.md` with a permanent, family-unique ID the moment it exists — never only in a proposal, board card or chat — and leaves for `method-decision-log.md` when ruled. `health_ci.py` checks proposals and IDs. |
| Writing to Stan | Clear and concise: cite the artifact, give the decision; no recaps, no hedges on verified claims (`memories/operational/feedback_concise_cite_and_decide.md`). |
| New binding rule | `1-method/binding-rules-hebrew.md` §"Adding a rule"; retest validated set; no regression = ship. |
| Adversarial audit on non-trivial work | **Two lenses in parallel — over-merge + atomicity** (a `Workflow` only on Stan's opt-in; else both `Agent` calls in one message, receipts required). Override with `# audit-skippable: <reason>` only. |
| Applying a BIND / merge | Over-merge = Stan's RED LINE; validators are BLIND to it. ≥2 parallel adversarial audits (over-merge + atomicity lenses) BEFORE applying — launched together per default #2; ship only survivors of BOTH; when in doubt KEEP separate. |
| Apply causes regression | Revert → root-cause → fix → re-apply with integrity gate. NEVER build recovery tools first. |
| Commit/push | Commit substantive work proactively; status claims AFTER commit + push. Failure: `git log -3` + `git status --short` BEFORE retry; HEREDOC commit messages. |
| **Deploy claim** | **After push + GitHub Pages window (~1-2 min), FETCH the live site (curl/WebFetch) and verify the user-visible change matches the commit's intent. "Commit succeeded ≠ user-visible change shipped." Required before claiming "live."** |
| Per-item corpus-scale judgment | **Parallel per cluster** (per default #2). Cluster set: Torah / Former Prophets / Latter Prophets / Writings prose / Sifrei Emet / Embedded Poetry. |
| Agent model | Haiku=mechanical; Sonnet=per-instance-judgment-within-rule; Opus=structure-generation/adversarial-audit/novel-rule. |

---

## Identifying named multi-session arcs

To resume a named conversation arc ("continue master-blaster", "continue X"), read `memories/operational/_named_arcs.md` (recovered state 2026-06-06) — it has JSONL pointers for the relevant archived conversation under `~/.claude/jsonl-archive/`. Sessions between mid-June and the 2026-08-06 recovery are not registered there.

---

Detail in `memories/` (operational/project/feedback) + `docs/` (methodology canon).
