# Start here — the atu-method vault map

**This is the front door.** Everything in the repo is reachable from here in one or two clicks. Organised by *what you are trying to do*, not by where the files happen to sit.

> **If you are opening this to see where things stand, go to the [colometry-project board](https://github.com/users/bibleman-stan/projects/1).** That is the in-flight state. This file is the map; the board is the state. ([[Current-Tasks.md]] was retired into it 2026-08-11.)

---

## The two files that answer "what now?"

| | |
|---|---|
| [colometry-project board](https://github.com/users/bibleman-stan/projects/1) | **What is in flight** — every item whose status changes, across all repos. |
| [[Pending-Decisions.md]] | **What needs your ruling** — open decisions only, each with a permanent ID (`m1`, `m2` …), a recommendation, why that one, and its cons. Close one by ID: *"close m11: …"*. |
| [[Decision-Log.md]] | **What you have already decided**, under the same IDs — and what work each ruling still has to follow. |

---

## 1-method — the canon

The normative layer. Everything else is downstream of these.

- [[1-method/framework.md|framework.md]] — **the canonical methodology specification.** The bidirectional test (§2.1), the explicit-marker license (§2.2), mechanical-first architecture, the v0→v5 pipeline, and the §7 change discipline that governs edits to itself. **Read first.**
- [[1-method/cross-corpus-principles.md|cross-corpus-principles.md]] — the universal-principles companion. Candidate-ATU substrate, structural justifications J1/J2/J4/J5, merge-overrides M1/M4, application order, the N=2/N=3+ cliff, and the rhetoric-figures-constrain firewall. *Not* a break-licensor — those live in framework §2.1/§2.2.
- [[1-method/binding-rules-hebrew.md|binding-rules-hebrew.md]] — the 14 validated Hebrew rules (B1–B14, B4 retired). Trigger, justification, example, counter-example, evaluation order.
- [[1-method/binding-rules-lxx.md|binding-rules-lxx.md]] — LXX-Greek catalog. **PARKED** (2026-05-27 smoke-test artifact; not wired live).
- [[1-method/glossary.md|glossary.md]] — universal term definitions. ATU, bidirectional test, binding rule, clause-atom.

*Still to be written: EME English catalog (pending BoFM pilot), Latin catalog.*

## 2-evidence — what we have actually measured

Findings live here, filed in the same turn they are produced (standing default #5(c)).

- [[2-evidence/decision-index-2026-12-01/README.md|decision-index-2026-12-01/]] — every decision found in Stan's history, Mar–Dec 2026 (m54). **Not a decision log**: machine-extracted, audited 29–44% wrong; a row is a lead to check, never a ruling to cite.
- [[2-evidence/rule-index.md|rule-index.md]] — **where every rule lives** (m61): 121 rules across Hebrew, Greek, LXX, BoFM, GNT and Tanakh, with definition `file:line` and validators. Generated; query one rule with `python 5-machinery/scripts/rule_index.py R28` (legacy aliases such as H18.1 resolve). Of the 18 numbers BoFM and GNT share, 16 name different rules; M4-1 and R18a are the same rule ported (m79).
- [[2-evidence/deployment-status.md|deployment-status.md]] — **the single source of truth for what is LIVE per reader edition.** Per-repo CLAUDE.mds and READMEs drift; this file does not. Never assert deployment state from anything else.
- [[2-evidence/framework-claim-inventory.md|framework-claim-inventory.md]] — all 37 framework assertions typed as OURS / SOURCED / CONVERGENT / MEASURED / UNPROVEN / TUNED. The hinge claim — that grammatical closure proxies for thought — is currently unsupported.
- [[2-evidence/finding-m45-class1-mechanical-reading.md|finding-m45-class1-mechanical-reading.md]] — framework class 1 (m45) read by a detector: on BoFM it licenses 2 asides and sends 202 to v3/v4; only a name settles describe-vs-identify, and only the aside's own words settle which noun. Start here before building class 1 in another corpus (Tanakh's guard, m80 step 4).
- [[2-evidence/finding-isaiah-cross-corpus-divergence.md|finding-isaiah-cross-corpus-divergence.md]] — the same Isaiah, two of our editions, 34% apart. Hebrew breaks more often on identical content; 13 of 20 verses differ, and BoFM is coarser in 12 of them.
- [[2-evidence/finding-substrate-loop-diagnosis.md|finding-substrate-loop-diagnosis.md]] — the substrate loop is missing a *filter*, not an instrument. The Isaiah gold oracle exists, produced F1 0.561, and has been idle 73 days behind one unbuilt component.
- [[2-evidence/finding-licensor-share.md|finding-licensor-share.md]] — claim #6 measured. The §2.2 marker license generates **345 of 16,553** BoFM lines (**2.08%**; corrected 2026-11-30 from 1.16%, which counted verse references and blank lines); the quarantine holds and §2.1 is load-bearing. Four of five corpora have no §2.2 registry at all, so §2.1 is currently the only licensor outside BoFM.
- [[2-evidence/finding-requirements-phase-hole.md|finding-requirements-phase-hole.md]] — the data plane has no gold and the SDLC has no requirements phase; these are one hole, not two. Why validators measure conformance while nothing measures correctness. Three axes — plane, audience, phase — and how they stack.
- [[2-evidence/traceability-tanakh.md|traceability-tanakh.md]] — theory → rule → validator, one row per constraint. 26 constraints all carrying a Joüon/Waltke-O'Connor source; 17 with a validator; 14 validators with no constraint at all. Generated; grounding judgments curated in `traceability-grounding.json`.
- [[2-evidence/finding-F-001-marschall-1ne3.md|finding-F-001-marschall-1ne3.md]] — F-001, the first experiment→theory record, received from the wiki (m12) as a pinned pointer to `readers-bofm/2-evidence/research-marschall-1ne3.md`.
- [[2-evidence/finding-meta-wiki-adoption-2026-11-30.md|finding-meta-wiki-adoption-2026-11-30.md]] — what the reader repos should take from meta-wiki / Karpathy's LLM-wiki model. **Answer: no new wiki machinery** — the transferable parts are already canon; the real failures are safeguards installed but not firing (GNT's commit gate blind since May), four stale reader CLAUDE.md files, and an unratified promotion backlog.
- [[2-evidence/finding-bofm-reproducibility-2026-11-30.md|finding-bofm-reproducibility-2026-11-30.md]] — the reproducibility gate's first real run. **437 of 6,604 BoFM verses** are not what the current code produces; Alma and Words of Mormon reproduce exactly, so it is staleness in 13 books, not noise. Rows in `decision-log.jsonl`.
- [[2-evidence/framework-notes-answers-2026-11-30.md|framework-notes-answers-2026-11-30.md]] — **answers to your eight vault notes on framework §1–§2**: what is ours and what is citable, with verified footnotes (m31 step 1).
- [[2-evidence/finding-bofm-parse-state-2026-11-30.md|finding-bofm-parse-state-2026-11-30.md]] — where Stan's hand work sits (line breaks, never parses), which BoFM parse is live, and **106 sentence trees damaged by the June lever-2 corrections**: repair them before the one rebuild; then fix misparse classes one at a time; no broad sweep.
- [[2-evidence/w37-seam-model-framework-map-2026-12-02.md|w37-seam-model-framework-map-2026-12-02.md]] — every ratified framework rule mapped onto atu-nlp-wiki's seam model (w37, open): which survive, which become a seam rank, calibration or counterforce, and five conflicts (backward containment unplaced; default under span; new join grounds; "I say unto you"; punctuation in S-c detection). Decisions m86–m88.
- [[2-evidence/finding-lxx-projection-2026-12-02.md|finding-lxx-projection-2026-12-02.md]] — the m70 spot checks: the live LXX Exodus–Malachi is token-exact but breaks lines mid-phrase (12.7% of lines end on καί/δέ/ὅτι/article/preposition vs 1.6% on gold syntax). Cause observed: CATSS markers counted as words in a by-count projection; the simulated fix helps Exodus, not Psalms or Jeremiah. Decision m85.
- [[2-evidence/finding-gnt-lone-function-words-2026-11-30.md|finding-gnt-lone-function-words-2026-11-30.md]] — **75 deployed GNT lines are a single function word** (mostly a negator cut off a "not X but Y" contrast: Matt 4:4 `Οὐκ`, Matt 5:17, John 1:8). One engine rule fixes the class; calibrated scan in `5-machinery/scripts/`.
- [[2-evidence/cross-corpus-candidates-from-readers.md|cross-corpus-candidates-from-readers.md]] — reader-repo rulings and machinery that may matter to the framework or another corpus, logged with status (loop-closer, m12): BoFM a37 (needs m40), a38 camera-angle cue (off pending review), R-CROSS parse repairs.
- [[2-evidence/reader-observations.md|reader-observations.md]] — Loop 6 capture channel. Your observations against verse references, so n=1 can become n=many.
- [[2-evidence/finding-claim4-is-grounded.md|finding-claim4-is-grounded.md]] — your question whether `[UNPROVEN]` on claim #4 makes the method circular. **Short answer: not circular** — the grounding exists; the claim inventory and the grounding work had never been connected.
- [[2-evidence/external-practice.md|external-practice.md]] — what four audits brought back from the outside literature (130 sources), pulled into one page so it is integrated rather than buried in the audit files.
- [[2-evidence/retraction-log.md|retraction-log.md]] — the hub's retraction log: methodology claims this repo made and withdrew.
- [`2-evidence/scholarship/`](2-evidence/scholarship/) — the external literature, indexed at [`scholarship/_index.md`](2-evidence/scholarship/_index.md), with per-corpus subfolders (`bofm/`, `gnt/`, `methodology/`).

## 3-implementation — how it is actually built

- [[3-implementation/substrate.md|substrate.md]] — **the Textual Fabric Doctrine.** Substrate before superstructure; the framework is a Container, not an Originator; fabric quality bounds the claims. The mechanical ceiling and the three past-ceiling levers, fabric-parity tiers per corpus, the GIGO guardrail, the new-corpus START gate.
- [[3-implementation/toolset-architecture.md|toolset-architecture.md]] — pipeline implementation per stage: parse layers, v2 binding-rule application, optional v3 LLM adjudication, v4 editorial review.
- [[3-implementation/architecture.md|architecture.md]] — the four-plane technical architecture (data / specification / tooling / delivery) and which plane is shared vs per-repo.
- [[3-implementation/apparatus.md|apparatus.md]] — scope statement: what the apparatus is, what it produces, and the KJV-anchored English layer as a concern separate from ATU segmentation.

## 4-process — how the work governs itself

- [[4-process/maturation-loops.md|maturation-loops.md]] — **the six loops and their measured status.** Loop 1 runs; Loop 2 has fired once (m27); Loop 3 captures but nothing yet consumes it; Loop 4 is partial; Loop 5 was redrawn (m12); Loop 6 has a capture point only. Read this before proposing process changes.
- [[4-process/collapsed-maturation-loops.md|collapsed-maturation-loops.md]] — **PROPOSAL.** What the topology looks like with two conversation partners instead of four, drawn loop by loop with what is lost and how to hold it down.
- [[4-process/retraction-log-protocol.md|retraction-log-protocol.md]] — per-repo retraction-log spec: format, the 3-strike promotion threshold, what counts as a retraction.
- [[4-process/proposal-2026-08-06-criterion-reconstruction.md|proposal-2026-08-06-criterion-reconstruction.md]] — the §2.1 reconstruction; six allowances tested for derivability. Governs the non-finite-predication ruling.
- [[4-process/methodology-position.md|methodology-position.md]] — relationship to LDHB and discourse-grammar references. Why the apparatus does not depend on LDHB at runtime.

## Past proposals and audits — history

Dated records in [`4-process/records/`](4-process/records/) (moved there 2026-11-30, m30). **None is current policy**; each carries its own status line. Read them for how a decision was reached, not for what to do.

- **The rebuild proposals (2026-08-08/09):** [[4-process/records/master-proposal-rebuild.md|master-proposal-rebuild.md]] (**WITHDRAWN** — wrong on eight counts), [[4-process/records/master-proposal-v2.md|master-proposal-v2.md]], [[4-process/records/master-proposal-v3.md|master-proposal-v3.md]] — both *proposals, nothing adopted*. The open question they argue is m11, deferred.
- **The four hostile audits of the rebuild proposal:** [[4-process/records/audit-linguistic.md|linguistic]], [[4-process/records/audit-migration-cost.md|migration cost]], [[4-process/records/audit-repo-architecture.md|repo architecture]], [[4-process/records/audit-web-design.md|web design]]. Their outside sources are pulled together in `2-evidence/external-practice.md`.
- **The loop-design round:** [[4-process/records/proposal-loop-1.md|proposal-loop-1.md]], its hostile critique [[4-process/records/proposal-loop-2.md|proposal-loop-2.md]], an independent alternative [[4-process/records/proposal-loop-3.md|proposal-loop-3.md]], and [[4-process/records/compounding-vs-additive.md|compounding-vs-additive.md]].
- [[4-process/records/draft-promotions-2026-08-07.md|draft-promotions-2026-08-07.md]] — the retraction loop's first drafted promotions: both denied (m3); the protocol fix became m10; a narrowed form became m27.

## For Claude — you can skip these

Machine-facing material. It is kept in the repo for Claude and for the scripts; you do not need to read it, and it is **not mirrored into your vault** (m29).

- [[CLAUDE.md]] and [`.claude/`](.claude/) — Claude's operating instructions and skills.
- [`memories/`](memories/) — 34 cross-corpus methodology memories ([`_index.md`](memories/_index.md)); [`memories/operational/`](memories/operational/) — 72 operational memories. **Recovered 2026-08-06** from a deleted namespace; possibly stale until re-verified.
- [[canon-index.md]] and [[canon-index-receipts.md]] — one row per §-anchor with every consumer, and the raw grep output behind it.
- [[4-process/records/PROJECT-BRIEF-2026-08-08.md|PROJECT-BRIEF-2026-08-08.md]] — a dense system brief written for another LLM.
- [[4-process/log.md|log.md]] — derived from git; regenerated every session. `2-evidence/decision-log.jsonl` — machine rows from the reproducibility check (not your rulings — those are [[Decision-Log.md]]).
- [`_old/`](_old/) and [`.archive/`](.archive/) — prior versions and receipts (including the 2026-11-30 review reports).

## Navigation

- [`README.md`](README.md) · [[CHANGELOG.md]] — repo overview and change history. (`README.md` is a markdown link, not a wikilink: three files share that basename, so a wikilink cannot resolve it.)

## Tooling

Scripts live in [`5-machinery/scripts/`](5-machinery/scripts/). The ones that matter to you:

| Script | What it does |
|---|---|
| `loop_health.py` | Mechanical staleness check across every loop; warns, never blocks. Runs at every session start through a user-level `SessionStart` hook (restored 2026-11-30, m18), and rewrites `4-process/log.md` as it does. Machine-local, so the weekly GitHub run does not run it. |
| `health_ci.py` | The weekly GitHub health run (m21): checker calibration and guard self-tests, pointers, the five reader sites, readers-bofm's validators. Fails only on something not already listed in `5-machinery/health-waivers.json`, and emails Stan when it does. |
| `check_broken_pointers.py` | Pointer integrity — broken doc paths, broken anchors, broken wikilinks. |
| `add_wikilinks.py` | Turns unlinked `doc.md §N` mentions into clickable wikilinks. Idempotent; dry-run by default. |

Skills live in [`.claude/skills/`](.claude/skills/) — `atu-audit-tier`, `atu-compaction-resume`, `colometry-board`, `jsonl`, `repoint-paths-safely`. **Project skills belong in this folder**, never the global bucket, so they travel with the repo.

---

## Retired — kept as receipts, not authoritative

[`_old/`](_old/) holds prior versions of every doc, including the 2026-05-18 mechanical-first rewrite under `_old/2026-05-18-mechanical-first-rewrite/`.

Retired in that rewrite, and **deliberately not linked** because they are no longer in the vault: `change-protocol.md` (replaced by framework §7), `canon-validator-alignment-protocol.md` (binding rules *are* the canon), `editorial-review-protocol.md`, `rule-template.md`, `rule-equivalence-map.md`, and the Stage-1 `prompts/`. If you see one of these cited in prose, it is a historical reference, not a live pointer.
