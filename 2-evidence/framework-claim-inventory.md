# Framework claim inventory — what carries weight, and what backs it

**Summary**: A read-only pass over [`framework.md`](../1-method/framework.md) enumerating its load-bearing assertions and typing each by epistemic status, so the citation project can be scoped before any source-hunting begins. Headline: the framework is **overwhelmingly `[OURS]`** — original normative construction, not compiled scholarship — which is what a specification *is*, and the honest output of the citation project is therefore mostly **labeling**, not a bibliography. The claims that most need external grounding are not the ones that look uncited; they are the theoretical load-bearers stated in a single clause and passed over. Two structural weaknesses surfaced: the framework's deepest assumption (grammatical closure as a *proxy* for thought) is asserted without support, and its headline empirical claim generalizes from four chapters.

**Method**: full read of [[1-method/framework.md#§1 Purpose|framework.md §1]]–§7 on 2026-08-06; assertions extracted by hand (a judgment task, deliberately not delegated). No citations were added and no claim was altered — this is an inventory, not an edit.

**Last updated**: 2026-11-30 — #2, #4, #6, #19, #32, #37 retyped from the 2026-11-30 citation sweep (`.archive/reviews-2026-11-30/R7-citation-sweep.md`, every page rendered and read) and the corrected licensor measurement; the headline share corrected. Original typing 2026-08-06.

---

## The type system

| Type | Meaning |
|---|---|
| `[OURS]` | Original normative claim. No external support, and none needed — the framework asserts it. |
| `[SOURCED]` | Rests on external scholarship; a receipt into `atu-nlp-wiki/raw/` should exist. |
| `[CONVERGENT]` | We derived it independently; an external parallel exists. Cite as **comparison**, never as warrant. |
| `[MEASURED]` | We tested it. Must carry the number and the sample. |
| `[UNPROVEN]` | Asserted, untested, or predictive. Honest to say so. |
| `[TUNED]` | A numeric threshold presented as a criterion. Its value is a parameter, not a finding. |

The `[CONVERGENT]` / `[SOURCED]` distinction is the safety-critical one. `feedback_rhetoric_bandwagon.md` names "misframes convergence as authorization" as a listed danger: a citation attached to a claim we reached independently implies the authority runs from the literature to us, which inverts the actual epistemics and weakens the method it decorates.

## The inventory

### §1 Purpose

| # | Assertion | Type |
|---|---|---|
| 1 | Each line renders one ATU — a span a reader takes in as one complete unit before needing the next | `[OURS]` definitional |
| 2 | NOT-list: no variant adjudication, no typography/oral-delivery markup, no rhetorical parallelism, no word changes | `[OURS]` scope claim — contested by Stan 2026-08-06; **closed 2026-11-30 as overtaken (m9)** by m14 (b) and m27: rhetorical and read-aloud cues may *activate* a break grammar licenses, never license one. The §1 rewording ships with the m14 amendment. |

### §2 The criterion

| # | Assertion | Type |
|---|---|---|
| 3 | The unit is the atomic *thought* unit, not the atomic predication | `[OURS]` core commitment |
| 4 | **Grammatical closure is a *proxy* for thought** | `[CONVERGENT]` *(retyped 2026-11-30 from `[UNPROVEN]`)* — Givón 1983 p. 7: *"The clause ('sentence') is the basic information processing unit in human discourse"*; Givón 1995 p. 379 (stated as a working assumption: *"I will take it for granted that the clause is the minimal unit…"*); Chafe 1994 pp. 65–66 (about 60% of substantive intonation units are single clauses). **Dissent:** Scheppers 2011 p. 38 (the clause as *"a post hoc phenomenon"*). Still the most load-bearing claim in the document; see `finding-claim4-is-grounded.md`. Under m14 (b) closure *licenses* and the test *guards*, so the claim now carries the licence, not the whole criterion. |
| 5 | A line is an ATU when the breaks at its edges are licensed, guarded and not joined *(reworded 2026-12-01: the old "EITHER (A) OR (B)" was superseded by m14 (b); (B) licenses a break and never excuses a line from (A))* | `[OURS]` |
| 38 | The unit aimed at is the smallest complete part of a thought — one focus, whole within its own limits; the definition is never a test (m46, m81) | `[OURS]` + `[CONVERGENT]` *(2026-12-01)* — the definition is atu-nlp-wiki w9; Demetrius's "a part of it, yet a complete part" (*Eloc.* 2–3; Marschall 2024 p. 65) is a comparison for the period's members, and "one focus" borrows Chafe 1994 pp. 65–69 for a spoken unit (framework fn 14, 15). |
| 39 | Lines combine into arcs of a few units, bounded by working memory and breath; the arc places no break and removes none | `[OURS]` + `[CONVERGENT]` *(2026-12-01)* — Demetrius's four côla (Marschall p. 68), Cicero's "strength and breath" (p. 101), Quintilian's "memory capacity" (p. 113); Kintsch & van Dijk 1978's buffer of four is "an arbitrarily chosen value" (p. 389) and counts propositions (framework fn 16). |
| 6 | "(A) does the overwhelming majority of the work" | `[MEASURED]` *(2026-08-11; corrected 2026-11-30)* — §2.2 produces **345 of 16,553** BoFM ATU lines (**2.08%**) at `readers-bofm@6014b49`; 0% by construction in the four corpora with no §2.2 registry. `finding-licensor-share.md`. |

### §2.1 Bidirectional test

| # | Assertion | Type |
|---|---|---|
| 7 | Pro-drop licensed for morphologically-encoded-subject languages | `[SOURCED]` — standard reference grammars |
| 8 | Verbless/nominal predicates count as closed (Heb, Grk); EME English requires overt copula | `[SOURCED]` for Hebrew and Greek; `[UNPROVEN]` for EME English *(retyped 2026-12-01)* — its one candidate source contradicts it for Shakespeare — mostly verse, one prose example (Abbott 1884 §403, p. 290, "Ellipsis of It is, There is, Is"; Hen. V iv.1.197); KJV/BoM prose untested. Since w34 (a) the framework states it as a working default, not a grammar fact (`[OURS]`). Framework footnote 5. |
| 9 | Ellipsis-restoration is permitted | `[OURS]` methodological choice |
| 10 | Valency: a transitive verb missing its obligatory complement is not forward-closed | `[SOURCED]` valency theory |
| 11 | Antecedents more than **one ATU** back without chain-continuity fail backward containment | `[TUNED]` — the distance is a parameter with no stated derivation |
| 12 | Anaphoric/cataphoric asymmetry | `[CONVERGENT]` — information-structure literature |
| 13 | The discriminator is **complement-vs-quote, not verb class** | `[OURS]` — hard-won; replaced an earlier wrong framing |
| 14 | Object-slot test via Macula `that-VP`/`role=o` vs `sub-CL`/`role=adv` | `[MEASURED]` + `[SOURCED]` — treebank features; Rev 10:6, Matt 5:36, John 2:18, 1Cor 3:13 |
| 15 | Deixis test: shared deictic center binds, own deictic center stands | `[OURS]` + `[CONVERGENT]` (deixis/participant-tracking literature); Rom 8:16, Rom 9:17, Gal 3:8, Mark 5:23 |
| 16 | Person morphology alone cannot carry the bind/stand call | `[MEASURED]` — minimal-pair counterexample (Rom 9:17 vs 2Thess 2:5) |
| 17 | Restrictive relatives bind to head noun — **universal** across Hebrew/Greek/EME | `[SOURCED]` for restrictiveness; `[UNPROVEN]` for the universality quantifier |
| 18 | Serial circumstantial participial chains: **≥2** coordinated participials each with own complement | `[OURS]` + `[TUNED]` — 1 exemplar (Mosiah 27:35) |
| 19 | Discrete cognitive-state circumstance chain | `[OURS]` — *(corrected 2026-11-30)* the "Langacker" mention at framework line 68 is an internal cross-reference with no work or page, not a citation. Langacker, *Foundations* Vol. II (1991), is now on the shelf if a real one is wanted. |
| 20–23 | Relative-clause-embedded speech-frame; discourse-particle attribution; particle amplification; cognition-frame participial allowance | `[OURS]` — each on 1–2 exemplars; #22 self-flags "highest false-positive risk" |
| 24 | Cross-corpus expectation: rare in BoFM, likelier in Greek/Hebrew/Latin | `[UNPROVEN]` — explicitly predictive, correctly hedged |
| 40 | A line not grammatically complete is forward-closed only through a named class, admitted by ruling after its own §7.3 audit; each states its own limited licence; none keyed to rhetoric, register or genre (m46, m81) | `[OURS]` *(2026-12-01)* — class 0 (the six §F allowances, m40, the cataphoric carve-out) is recorded as owing re-audits; class 1 (m45) rests on Quirk §17.34/§15.61 and Görlach §6.8.5 for the grammar, its line break `[OURS]` (framework fn 17). |
| 25 | **Punctuation has ZERO force, including parser labels conditioned on it** | `[OURS]` firewall + `[MEASURED]`-able — the `ccomp`/`parataxis` comma-flip is a testable empirical claim about parser behaviour |

### §2.2 Explicit-marker license

| # | Assertion | Type |
|---|---|---|
| 26 | (B) is the framework's only productive *marker* licensor, quarantined by two preconditions; a named class may carry a licence limited to itself *(reworded 2026-12-01, m46/m81)* | `[OURS]` |
| 27 | Registry conditions (i) discrete author lexeme, (ii) closure-eligible under (A), (iii) not already licensed | `[OURS]` |
| 28 | Default KEEP-AS-IS; cognitive-unity gates, parallelism-class adjudication, te'amim hierarchy, genre anchors are NOT licensors | `[OURS]` firewall |

### §3–§4 Architecture

| # | Assertion | Type |
|---|---|---|
| 29–30 | v0→v3 staging; all bindings fire within a single verse | `[OURS]` design |
| 31 | Cross-verse continuity (an editorial rule at v4): sense-line stays in the earlier verse's block | `[OURS]` |
| 32 | Petucha/setuma and per-language paragraph markers take precedence — never merge across an author-placed break | `[OURS]` policy *(retyped 2026-11-30 from `[SOURCED]`)* — the source contradicts "author-placed": Tov 2000 p. 323, *"All systems of dividing and subdividing the text are necessarily subjective and impressionistic"*; p. 336, *"very subjective, whether inserted by the first or subsequent scribes"*. Both petuchot and te'amim are scribal; the defensible difference is age (Qumran-era spacing vs. medieval accent codification), so honouring one and barring the other is a policy choice the framework must state. Rewording goes into the m14 amendment. |
| 33 | "The framework is corpus-agnostic" | `[UNPROVEN]` — cross-corpus convergence is recorded elsewhere as *thesis, not result* |

### §5 Validation

| # | Assertion | Type |
|---|---|---|
| 34 | Hebrew validated across 4 genres — Gen 22 F1 91.2%, Ps 1 88.9%, Isa 53 88.3%, Lev 11 85.2% | `[MEASURED]` **n=4 chapters**, one of them 12 verses |
| 35 | "Boundary F1 is genre-stable (85–91%)" | `[MEASURED]` + `[UNPROVEN]` — *stability* is a generalization from four points |
| 36 | The 14-rule layer needs 5–25% editorial absorption depending on genre | `[MEASURED]` |
| 37 | LDHB consulted as calibration, not a runtime dependency | `[OURS]` *(retyped 2026-11-30 from `[SOURCED]`)* — it describes our own process (`4-process/methodology-position.md`). |

## What the inventory shows

**About half of the load-bearing assertions are `[OURS]`** — 16 of 37 purely, 20 with an `[OURS]` component *(corrected 2026-11-30; this line said "roughly three quarters"; counted over #1–#37 — #38–#40, added 2026-12-01 for m46, all carry an `[OURS]` component, #40 purely)*. That is the correct shape for a normative specification and should be stated as a feature, not repaired. The deliverable of the citation project is therefore *labeling* — and an honest `[OURS]` is worth more than a found citation, because it makes the framework's actual claim to originality visible and defensible.

**The four highest-value targets, ranked — none of which look uncited at a glance:**

1. **#4, the proxy claim.** "Grammatical closure is a proxy for thought" is the hinge the entire method turns on: it is what licenses a *syntactic* test to answer a *cognitive* question. It has no support, no hedge, and no cross-reference. This is where Chafe's idea units, Cresti's information units, and Langacker actually bear — and where [[memories/feedback_atu_and_rhetorical_lenses_distinct.md|feedback_atu_and_rhetorical_lenses_distinct.md]] has already done much of the comparative thinking, unlinked from the framework itself.
2. **#34–35, the empirical base.** The headline "85–91%, genre-stable" generalizes from four chapters and is quoted downstream as though settled. It needs either a larger sample or an explicit `[MEASURED, n=4]` qualifier. The BoFM gold yardstick (F1 ≈ 0.67 on its first 33-verse cut, 2026-05-28; now **177 verses**, last changed 2026-05-31, not re-scored since) already shows what happens when the sample gets harder.
3. **#6, the (A)-vs-(B) ratio.** Trivial to compute from deployed output and never computed, yet "the overwhelming majority" is doing real rhetorical work in justifying (B)'s quarantine.
4. **#11 / #18, the unmarked parameters.** "More than one ATU back" and "≥2 coordinated participials" read as criteria but are tuned values. Marking them `[TUNED]` is honest and costs nothing.

**One tension worth a ruling** (#32 vs #25): petucha/setuma are honoured as author-placed breaks while te'amim are barred as editorial overlay. Both are Masoretic. The distinction is defensible — paragraphing may encode a different transmission layer than accentuation — but the framework does not currently make the argument, and an external reader will notice.

## Next step

Typing is cheap and already done. Citation-hunting should start with target #1 only, sourcing from `atu-nlp-wiki` pages rather than `raw/` directly so the synthesis is written once and reused. Targets #2–#4 need measurement, not sources — they are re-runs of gates we already own.

## Related

- [`framework.md`](../1-method/framework.md) — the document inventoried
- [`../memories/feedback_atu_and_rhetorical_lenses_distinct.md`](../memories/feedback_atu_and_rhetorical_lenses_distinct.md) — existing comparative work on Chafe / Cresti / Korpel, currently unlinked from the framework
- [`maturation-loops.md`](../4-process/maturation-loops.md) — loop 5 is the theory↔experiment cycle this project feeds
