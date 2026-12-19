# Glossary — Universal Defined Terms

This document defines terms used universally across all atu-method reader editions. Project-specific terms (te'amim for Tanakh, periphrastic for GNT, EME swap-list for BoFM, etc.) are defined in each per-repo canon (only `readers-bofm` keeps a separate glossary, `readers-bofm/3-project/07-glossary.md`).

> **Amendment applied (m35, 2026-11-30; m37, m38).** The criterion is framework §2: grammar licenses, the bidirectional test guards, activation decides (a licensed, guarded break is taken unless a ratified join-default affirmatively joins it), outside witnesses measure.

Reference convention: term names are bolded in source documents; first use in any document SHOULD link to this glossary.

---

## A

- **Anaphoric failure** — a line whose referents depend on prior context not present on the line (pronouns without antecedent, anaphoric demonstratives like "these things" / "that day" — pointing to the speech situation does not fail — and anaphoric pro-forms like "therefore" / `לָכֵן` whose antecedent is not the line just before); fails backward referential self-containment. A causal connective (`כִּי`, γάρ, "for", "because") is not an anaphor. See [framework.md](framework.md) §2.1 ("Asymmetry").
- **Arc** — a reading unit above the line: a few ATUs that combine into a larger thought, bounded by working memory and breath (atu-nlp-wiki w9). The arc places no break and removes none, and its bound is never a count that joins or splits lines (framework §2, m46).
- **ATU** (atomic thought unit) — the smallest complete part of a thought: whole within its own proper limits, whether a complete thought or a complete part of one, and it may run across several foci (atu-nlp-wiki w9, w311, w312; framework §2, m46) — a span the reader can take in as a single complete unit without needing the next line to resolve it. The definition describes the unit and is never a test: whether a line is a complete part is decided by §2.1, by its grammatical tests or a **named class**. A line is usually one ATU and sometimes only part of one (w199 (d)). **What is claimed for it** (w362 (a), Stan 2026-12-19): The ATU is an operational unit: a complete part of a thought, marked in written text by declared, testable rules and stored as a data layer separate from the printed line. Its definition comes from the ancient colon, and its nearest computational relative is the EDU (elementary discourse unit). We claim the procedure, not the discovery of a unit of mind. A line qualifies only if it passes the **bidirectional test** (the guard); the **explicit-marker licence** can license a break between lines but never excuses a line from the test (single exception: the BoFM a1 verbless amplifier, under §2.2's own conditions). Note: the unit is the atomic *thought*, not the atomic predication — grammatical closure is a proxy for thought, completed by the marker license where the proxy under-captures. See `[framework.md §2](<framework.md#§2 The criterion — what licenses a standalone ATU>)`.
- **Audit-then-apply discipline** — the workflow rule that distinguishes proposing a change (audit gate) from applying it (commit). See [framework.md](framework.md) §7 (the retired `change-protocol.md` was folded into it).

## B

- **Bidirectional test** — the guard every line must pass (§2 step 2): BOTH forward grammatical closure AND backward referential self-containment must hold. See `[framework.md §2.1](<framework.md#§2.1 The bidirectional test (the guard)>)`.

## C

- **Canon** — the project-specific operational specification of editorial rules; per-repo `private/01-method/colometry-canon.md`.
- **Cataphoric introduction** — forward-pointing reference (presentative `הִנֵּה` + indefinite NP, a **quotative** "thus says X:" / "and he said:" frame announcing distinct direct discourse) — does NOT fail the bidirectional test because the forward content is introduced, not depended on. **Narrow carve-out:** it covers a quotative *announcement* (the quote is its own ATU), NOT a performative **assertion-matrix** (a speech/assertion verb taking a `ccomp` proposition — "I say [that] X"), which binds its complement. Discriminator: a deictic shift (the quote has its own speaker) → frame stands; a complement without one (`ccomp` or comma-conditioned `parataxis` alike) → matrix binds. See `[framework.md §2.1](<framework.md#§2.1 The bidirectional test (the guard)>)`.
- **Explicit-marker license** — a grammatical **break-licence**, never a waiver and not an ATU-from-fragment rule. A candidate line that is already closure-eligible under the bidirectional test but which no clause boundary licenses (a gapped clause is not one: it is an elliptical clause, licensed by framework §2 step 1 — m37 (a)) may be broken onto its own line when it opens with an author-placed token from the closed **Marker Registry** (sub-clausal asseveratives like `yea`/`or rather`; parallel subordinator-stacks like "that … that … that"). Firewall-safe by the conjunction of (a) the candidate line independently satisfying the test and (b) a closed discrete-lexeme list — NOT by "the token is on the page" (te'amim are on the page too, and stay banned). Does NOT cover clause-level connectives (δέ/γάρ/"for"), which already pass the bidirectional test. See `[framework.md §2.2](<framework.md#§2.2 The explicit-marker license (a grammatical licence, never a waiver)>)`.
- **Char-offset** — the column position within a rendered line where an applier inserts a break or merges to the previous line.
- **Coarse anchor** — the coarsest reliable signal used as the primary candidate-break source (typically versification). Finer signals (te'amim, punctuation, parse boundaries) are informational, not adjudicative. See [`toolset-architecture.md`](../3-implementation/toolset-architecture.md).
- **Cognitive identification first; constraints second** — *(RETIRED 2026-05-18)* the short-lived 2026-05-17 principle that ATU identification was a cognitive task done by the LLM (minimal rubric), with syntactic constraints auditing the result. Superseded by **mechanical-first**: binding rules are the primary segmenter; LLM adjudication is optional and narrow-task on residuals. See [`framework.md` §3](<framework.md#§3 Architecture — mechanical-first>).
- **Binding-rule catalog** — per-language inventory of binding rules; each fires on a parse-derived feature condition to merge clause units into ATU candidate groups (stage v2; was v1.5). The validated Hebrew set is B1–B14; see [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md). *(Replaces the retired "constraint catalog" / Stage-2 audit concept.)*

## E

- **EME English** — Early Modern English register (KJV / Skousen-edition BoFM); has its own binding-rule catalog distinct from modern English.
- **Editorial review** — v3 of the mechanical-first pipeline; the human adjudicates between the binding-rule output and any optional v3 LLM verdicts, and inspects flagged-uncertain cases, to produce the final rendering.

## F

- **Forward grammatical closure** — the line is grammatically complete on its own terms in the target language (pro-drop OK for languages that license it; verbless predication OK for Hebrew / Greek; EME English needs an overt copula by working default, not grammar fact — framework §2.1 n. 5). A bare coordinated verb is a tail, not a line, and a gapped clause closes only with two remnants (framework §2.1, m37 (b)(c)). A line that is not grammatically complete is forward-closed only through a **named class** (m46). One half of the bidirectional test.

## L

- **Line (ATU line)** — the method's unit: a chunk a reader can grasp as it stands. It is usually one atomic thought unit, and sometimes only part of one (atu-nlp-wiki w199 (d), which ended "one line, one ATU"). The method adopts none of the senses of "colon"; the word always carries its owner (Marschall's côlon, the Hebrew verse colon, the punctuation mark), as evidence and comparison only (atu-nlp-wiki w22). See [framework.md §1](<framework.md#§1 Purpose>).
- **LLM adjudication (v2, optional)** — narrow-task per-group LLM calls on the residual cases the binding rules cannot decide (one yes/no question per group, 3 passes, agreement-scored). The LLM does NOT do chapter-level rendering. *(Supersedes the retired "LLM identification stage", which made the LLM the primary identifier.)*

## M

- **Marker Registry** — the closed, per-corpus, audited list of explicit author-placed boundary tokens that trigger the **explicit-marker license** (§2.2). A token enters only if (i) it is an explicit source lexeme, (ii) the clause it heads is propositionally complete minus the marker (or a shared element), and (iii) it is not already covered by the bidirectional test. Adding a marker is a §7.3 closed-list-extension audit trigger. See `[framework.md §2.2](<framework.md#§2.2 The explicit-marker license (a grammatical licence, never a waiver)>)`.
- **Minimal rubric** — *(RETIRED 2026-05-18)* the LLM-primary identification prompt from the 2026-05-17 design (bidirectional test + restrictive-relative binding + small constraint set + default KEEP-AS-IS). Retired with that architecture; the optional v3 adjudication uses narrow per-group yes/no prompts instead.

## N

- **Named class** — a kind of line admitted to forward closure by ruling although it is not grammatically complete (framework §2.1, m46). Each is admitted only after its own §7.3 audit and states its conditions, its break licence (limited to the class, or none), the break after it, its scope per corpus, its precedence, its in-doubt routing and its grounding; none is keyed to rhetoric, register or genre (m27). In force: class 0 (the grounds admitted before m46 — the six BoFM §F allowances, m40's parallel heavy members, the cataphoric carve-out — each owing a re-audit) and class 1 (descriptive participial asides, m45). Forward closure is not a licence.

## P

- **Producer-style rule** — FORBIDDEN framing. A rule that GENERATES ATU rendering (e.g., "split parallel clauses," "merge synonymous members"). Constraints AUDIT a proposed rendering; they do not generate it.
- **Pro-drop** — null-subject licensing in languages where finite-verb morphology supplies the subject (Hebrew, Greek, Latin). Hebrew finite verbs license forward closure without overt subject NP. EME English does NOT license pro-drop except in imperatives.

## R

- **Restrictive relative clause binding** — restrictive (defining) relative clauses bind to their head noun and cannot stand as separate ATUs. Universal across Hebrew `אֲשֶׁר`, Greek `ὅς` / `ὅστις` / `ὅπου`, EME English "which" / "who" / "that." See [framework.md](framework.md) §2.1 ("Restrictive relative clause binding").

## S

- **Pipeline stages (v0–v5; renumbered 2026-11-30, m34)** — the mechanical-first pipeline: v0 source → v1 parse-derived clauses → v2 binding rules (primary segmenter) → optional v3 narrow-task LLM adjudication on residuals → v4 editorial review. See [`framework.md` §3](<framework.md#§3 Architecture — mechanical-first>) and [`toolset-architecture.md`](../3-implementation/toolset-architecture.md). *(Supersedes the retired Stage 1/2/3 LLM-primary scheme.)*

## T

- **Mechanical-first pipeline** — the architecture of the apparatus: v0 source → v1 parse-derived clauses → v2 binding rules (the primary segmenter, producing a publishable draft) → optional v3 narrow-task LLM adjudication on residuals → v4 editorial review. *(Replaced the retired three-stage LLM-primary pipeline on 2026-05-18.)*
- **TxLog** — transaction log for corpus mutations supporting rollback.

## U

- **UD** — Universal Dependencies; the parsed-corpus annotation system feeding v1 parse extraction (EME English via CoNLL-U).

## V

- **Rendered-corpus layers** — the per-repo directories holding the live colometric edition: Tanakh `v2/heb/`, BoFM `v2/`, GNT `v1.5/grk/`, LXX `v1.5/`, Vulgate `v1.5/` (see `2-evidence/deployment-status.md`). The older names `v2-mine` / `v2-he` / `v2-greek` are retired.
- **Violation report** — *(RETIRED 2026-05-18)* output of the retired Stage-2 constraint audit. In mechanical-first, the per-repo validator baseline-check plays the analogous audit-gate role: it flags deviations for editorial review and does NOT auto-correct.
