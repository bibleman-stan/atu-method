# Rule index — where every rule lives

> **Generated** by `5-machinery/scripts/rule_index.py --write` (decision m61). Do not edit by hand; rerun it.
> Query one rule: `python 5-machinery/scripts/rule_index.py R28`.
> Rows from readers-gnt and readers-tanakh point into their gitignored `private/` canon: this public file carries only the ID, title and path.
> Not covered: legacy IDs with no heading (Tanakh's H-series survives only as aliases in the JM catalog); the query mode greps for those.

## Collisions (0)

None.

## Same number, different corpora (31)

These rule numbers exist in more than one corpus; the titles show whether it is the same rule. Since m76/m77 each carries its corpus prefix (BOFM-R11, GNT-R11) wherever it is written.

- **B1**: hebrew (cross): *Vocative binds backward* · lxx: *Vocative nominative-of-address binds backward*
- **B2**: hebrew (cross): *Appositive (object-marker check)* · lxx: *Restrictive ὅς / ὅστις binds backward*
- **B3**: hebrew (cross): *Restrictive ʾăšer binds backward* · lxx: *καὶ ἐγένετο + temporal anchor binds forward — DEFAULT-D*
- **B4**: hebrew (cross): *REMOVED* · lxx: *Purposive τοῦ + infinitive binds backward*
- **B5**: hebrew (cross): *Wayhi temporal frame binds forward* · lxx: *Bare λέγων / εἶπεν speech-frame complement binds forwar*
- **B6**: hebrew (cross): *Casus pendens resumption* · lxx: *Genitive absolute binds backward (Greek-original)*
- **B7**: hebrew (cross): *Bare wayyiqtol pair (hendiadys-like)* · lxx: *ὅτι complement of cognition / perception binds backward*
- **B8**: hebrew (cross): *Hineh-presentative + asyndetic-qatal attribute* · lxx: *Discourse particle δέ / γάρ / μέν / οὖν: NO-OP (clarifi*
- **B9**: hebrew (cross): *Ne'um authenticating formula* · lxx: *Asyndetic predicate (Hebrew HEB-B14 analog): NOT PORTED*
- **R1**: bofm: *AICTP Formula Integrity* · gnt: *No-Anchor Rule*
- **R5**: bofm: *Equivalence "Or" as Appositive* · gnt: *Never split periphrastic construction*
- **R6**: bofm: *Causal Clauses Break* · gnt: *Fixed phrases stay together*
- **R7**: bofm: *Purpose Clauses Break* · gnt: *Vocative units indivisible*
- **R9**: bofm: *Never End a Line on a Conjunction* · gnt: *Subordinate Clause Binds to Its Matrix*
- **B10**: hebrew (cross): *Purposive infinitive construct* · lxx: *Hineh-presentative (Hebrew HEB-B8): partially ported vi*
- **B11**: hebrew (cross): *Verb-of-cognition + ki-complement* · lxx: *Casus pendens (Hebrew HEB-B6): NOT PORTED*
- **B12**: hebrew (cross): *Reop forward-binding* · lxx: *Ne'um authenticating formula (Hebrew HEB-B9): partially*
- **B13**: hebrew (cross): *Participial attribute (refined)* · lxx: *Participial attribute with εἰμί (Hebrew HEB-B13 analog)*
- **R10**: bofm: *Never Split Verb from Direct Object* · gnt: *Complementizer hoti — cognition vs. speech*
- **R11**: bofm: *Never End a Line on an Article (Determiner)* · gnt: *Direct Speech Introduction*
- **R12**: bofm: *Never Split Auxiliary from Main Verb* · gnt: *Parallel Stacking*
- **R17**: bofm: *Complement Integrity* · gnt: *De-contrast overbreak*
- **R18**: bofm: *Fixed Idiom Integrity* · gnt: *Vocative Rule (Refined Three-Way Treatment)*
- **R19**: bofm: *Cataphoric "That"/Relative Clauses Break; Anaphoric Mer* · gnt: *Genitive Absolute Binds to the Clause It Frames*
- **R20**: bofm: *No-Anchor Rule* · gnt: *Participial Phrase (Refined)*
- **R22**: bofm: *Divine Title Appositives* · gnt: *Orphaned Adverbial Completion *(SUBSUMED into R9-revise*
- **R23**: bofm: *Date Colophon Integrity* · gnt: *Dative Indirect Object as Semantic Subject of Infinitiv*
- **R27**: bofm: *"Insomuch That" Binding* · gnt: *Authorial Style Principle (Principle entry)*
- **R28**: bofm: *Speech-Act Announcement After Frame* · gnt: *Textual Asymmetry Overrides Editorial Symmetry (Princip*
- **M4-1**: bofm: *Subject-Orphan Predicate Completion* · gnt: *Subject-Orphan Predicate Completion (Greek Instantiatio*
- **R18a**: bofm: *Patriarch-Deity-Triad Fixed Formula* · gnt: *Patriarch-Deity-Triad Indivisibility*

## hebrew (cross) (14)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **HEB-B1** | Vocative binds backward | `atu-method/1-method/binding-rules-hebrew.md:15` | — |
| **HEB-B2** | Appositive (object-marker check) | `atu-method/1-method/binding-rules-hebrew.md:21` | — |
| **HEB-B3** | Restrictive ʾăšer binds backward | `atu-method/1-method/binding-rules-hebrew.md:28` | — |
| **HEB-B4** | REMOVED | `atu-method/1-method/binding-rules-hebrew.md:36` | — |
| **HEB-B5** | Wayhi temporal frame binds forward | `atu-method/1-method/binding-rules-hebrew.md:42` | — |
| **HEB-B6** | Casus pendens resumption | `atu-method/1-method/binding-rules-hebrew.md:48` | — |
| **HEB-B7** | Bare wayyiqtol pair (hendiadys-like) | `atu-method/1-method/binding-rules-hebrew.md:54` | — |
| **HEB-B8** | Hineh-presentative + asyndetic-qatal attribute | `atu-method/1-method/binding-rules-hebrew.md:60` | — |
| **HEB-B9** | Ne'um authenticating formula | `atu-method/1-method/binding-rules-hebrew.md:66` | — |
| **HEB-B10** | Purposive infinitive construct | `atu-method/1-method/binding-rules-hebrew.md:72` | — |
| **HEB-B11** | Verb-of-cognition + ki-complement | `atu-method/1-method/binding-rules-hebrew.md:78` | — |
| **HEB-B12** | Reop forward-binding | `atu-method/1-method/binding-rules-hebrew.md:84` | — |
| **HEB-B13** | Participial attribute (refined) | `atu-method/1-method/binding-rules-hebrew.md:90` | — |
| **HEB-B14** | Asyndetic predicate (yiqtol / qatal without waw) | `atu-method/1-method/binding-rules-hebrew.md:97` | — |

## greek (cross) (3)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **GRK-G1** | Object-slot test[^1] | `atu-method/1-method/binding-rules-greek.md:11` | — |
| **GRK-G2** | Deixis test | `atu-method/1-method/binding-rules-greek.md:15` | — |
| **GRK-G3** | Status of the bind/stand rates | `atu-method/1-method/binding-rules-greek.md:19` | — |

## lxx (14)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **LXX-B0** | Same-Hebrew-source-atom collapse (the projection shortcut) | `atu-method/1-method/binding-rules-lxx.md:64` | — |
| **LXX-B1** | Vocative nominative-of-address binds backward | `atu-method/1-method/binding-rules-lxx.md:76` | — |
| **LXX-B2** | Restrictive ὅς / ὅστις binds backward | `atu-method/1-method/binding-rules-lxx.md:88` | — |
| **LXX-B3** | καὶ ἐγένετο + temporal anchor binds forward — DEFAULT-DISABLED (v2) | `atu-method/1-method/binding-rules-lxx.md:101` | — |
| **LXX-B4** | Purposive τοῦ + infinitive binds backward | `atu-method/1-method/binding-rules-lxx.md:115` | — |
| **LXX-B5** | Bare λέγων / εἶπεν speech-frame complement binds forward | `atu-method/1-method/binding-rules-lxx.md:127` | — |
| **LXX-B6** | Genitive absolute binds backward (Greek-original) | `atu-method/1-method/binding-rules-lxx.md:139` | — |
| **LXX-B7** | ὅτι complement of cognition / perception binds backward | `atu-method/1-method/binding-rules-lxx.md:152` | — |
| **LXX-B8** | Discourse particle δέ / γάρ / μέν / οὖν: NO-OP (clarification rule) | `atu-method/1-method/binding-rules-lxx.md:164` | — |
| **LXX-B9** | Asyndetic predicate (Hebrew HEB-B14 analog): NOT PORTED | `atu-method/1-method/binding-rules-lxx.md:175` | — |
| **LXX-B10** | Hineh-presentative (Hebrew HEB-B8): partially ported via LXX-B0 | `atu-method/1-method/binding-rules-lxx.md:185` | — |
| **LXX-B11** | Casus pendens (Hebrew HEB-B6): NOT PORTED | `atu-method/1-method/binding-rules-lxx.md:195` | — |
| **LXX-B12** | Ne'um authenticating formula (Hebrew HEB-B9): partially ported | `atu-method/1-method/binding-rules-lxx.md:205` | — |
| **LXX-B13** | Participial attribute with εἰμί (Hebrew HEB-B13 analog) | `atu-method/1-method/binding-rules-lxx.md:217` | — |

## bofm (28)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **BOFM-R1** | AICTP Formula Integrity | `readers-bofm/1-method/colometry-canon.md:391` | — |
| **BOFM-R5** | Equivalence "Or" as Appositive | `readers-bofm/1-method/colometry-canon.md:442` | — |
| **BOFM-R6** | Causal Clauses Break | `readers-bofm/1-method/colometry-canon.md:519` | — |
| **BOFM-R7** | Purpose Clauses Break | `readers-bofm/1-method/colometry-canon.md:584` | — |
| **BOFM-R9** | Never End a Line on a Conjunction | `readers-bofm/1-method/colometry-canon.md:667` | — |
| **BOFM-R10** | Never Split Verb from Direct Object | `readers-bofm/1-method/colometry-canon.md:704` | — |
| **BOFM-R11** | Never End a Line on an Article (Determiner) | `readers-bofm/1-method/colometry-canon.md:776` | — |
| **BOFM-R12** | Never Split Auxiliary from Main Verb | `readers-bofm/1-method/colometry-canon.md:813` | — |
| **BOFM-R13a** | Never End a Line on a Preposition Seeking Its Object | `readers-bofm/1-method/colometry-canon.md:930` | — |
| **BOFM-R15** | Vocative Units Are Indivisible | `readers-bofm/1-method/colometry-canon.md:969` | — |
| **BOFM-R16** | Dangling "That" After AICTP | `readers-bofm/1-method/colometry-canon.md:1054` | — |
| **BOFM-R17** | Complement Integrity | `readers-bofm/1-method/colometry-canon.md:1109` | — |
| **BOFM-R18** | Fixed Idiom Integrity | `readers-bofm/1-method/colometry-canon.md:1208` | — |
| **BOFM-R18a** | Patriarch-Deity-Triad Fixed Formula | `readers-bofm/1-method/colometry-canon.md:1272` | — |
| **BOFM-R19** | Cataphoric "That"/Relative Clauses Break; Anaphoric Merge | `readers-bofm/1-method/colometry-canon.md:1338` | — |
| **BOFM-R20** | No-Anchor Rule | `readers-bofm/1-method/colometry-canon.md:1444` | — |
| **BOFM-R21** | Participial Absolute Integrity | `readers-bofm/1-method/colometry-canon.md:1557` | — |
| **BOFM-R22** | Divine Title Appositives | `readers-bofm/1-method/colometry-canon.md:1616` | — |
| **BOFM-R23** | Date Colophon Integrity | `readers-bofm/1-method/colometry-canon.md:1749` | — |
| **BOFM-R26** | Adjective (or NOUN-as-Predicate) + "That" Complement Stays Together | `readers-bofm/1-method/colometry-canon.md:1881` | — |
| **BOFM-R28** | Speech-Act Announcement After Frame | `readers-bofm/1-method/colometry-canon.md:2096` | — |
| **BOFM-R29** | Bare Infinitival Orphan Integrity | `readers-bofm/1-method/colometry-canon.md:2179` | — |
| **BOFM-M4-1** | Subject-Orphan Predicate Completion | `readers-bofm/1-method/colometry-canon.md:2656` | `readers-bofm/5-machinery/validators/colometry/validate_m4_bofm_1_subject_orphan.py` |
| **BOFM-R27** | "Insomuch That" Binding | `readers-bofm/1-method/colometry-canon.md:1961` | — |
| **BOFM-EP-1** | "According To" Manner vs. Source | `readers-bofm/1-method/colometry-canon.md:2249` | — |
| **BOFM-EP-3** | Inverted Predicate | `readers-bofm/1-method/colometry-canon.md:2343` | — |
| **BOFM-EP-4** | Title/Role Stays With Its Domain | `readers-bofm/1-method/colometry-canon.md:2439` | — |
| **BOFM-EP-5** | Virtue/Vice Lists | `readers-bofm/1-method/colometry-canon.md:2536` | — |

## gnt (36)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **J1** | Formally-Marked Parallel Series: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:192` | — |
| **J2** | Portrait-Building Attribute Accumulation: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:203` | — |
| **J3** | Speech-Act Announcement: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:212` | — |
| **J4** | Classical Comma: GNT Case | `readers-gnt/private/01-method/colometry-canon.md:219` | — |
| **J5** | Substantive Adjunct as Own Focus: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:223` | — |
| **M1** | Gorgianic Bonded Pair: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:232` | — |
| **M2** | Verb-Object Clause-Nucleus Bond: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:244` | — |
| **M3** | Bare-Governor Indivisibility: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:250` | — |
| **M4** | Fragmented Atomic Thought-Unit: GNT Cases | `readers-gnt/private/01-method/colometry-canon.md:256` | — |
| **GNT-R1** | No-Anchor Rule | `readers-gnt/private/01-method/colometry-canon.md:400` | — |
| **GNT-R2** | Never dangle a conjunction | `readers-gnt/private/01-method/colometry-canon.md:302` | `readers-gnt/5-machinery/validators/syntax/check_r2_no_dangle_conjunction.py` |
| **GNT-R3** | Never end on article | `readers-gnt/private/01-method/colometry-canon.md:303` | `readers-gnt/5-machinery/validators/syntax/check_r3_no_line_end_article.py` |
| **GNT-R4** | Never split negation from negated | `readers-gnt/private/01-method/colometry-canon.md:304` | `readers-gnt/5-machinery/validators/syntax/check_r4_no_split_negation.py` |
| **GNT-R5** | Never split periphrastic construction | `readers-gnt/private/01-method/colometry-canon.md:305` | `readers-gnt/5-machinery/validators/syntax/check_r5_periphrastic.py` |
| **GNT-R6** | Fixed phrases stay together | `readers-gnt/private/01-method/colometry-canon.md:306` | `readers-gnt/5-machinery/validators/syntax/check_r6_fixed_phrases.py` |
| **GNT-R7** | Vocative units indivisible | `readers-gnt/private/01-method/colometry-canon.md:307` | `readers-gnt/5-machinery/validators/syntax/check_r7_vocative_units.py` |
| **GNT-R8** | Framing Devices Attach | `readers-gnt/private/01-method/colometry-canon.md:459` | `readers-gnt/5-machinery/validators/syntax/check_r8_framing_devices.py` |
| **GNT-R9** | Subordinate Clause Binds to Its Matrix | `readers-gnt/private/01-method/colometry-canon.md:515` | `readers-gnt/5-machinery/validators/syntax/check_r9_subordinate_clause.py` |
| **GNT-R10** | Complementizer hoti — cognition vs. speech | `readers-gnt/private/01-method/colometry-canon.md:310` | `readers-gnt/5-machinery/validators/colometry/check_r10_hoti_complementizer.py` |
| **GNT-R11** | Direct Speech Introduction | `readers-gnt/private/01-method/colometry-canon.md:616` | `readers-gnt/5-machinery/validators/colometry/check_r11_speech_intro.py` |
| **GNT-R12** | Parallel Stacking | `readers-gnt/private/01-method/colometry-canon.md:762` | — |
| **GNT-R13** | Correlative Pair Treatment | `readers-gnt/private/01-method/colometry-canon.md:781` | — |
| **GNT-R14** | Men/De Contrast Stacking | `readers-gnt/private/01-method/colometry-canon.md:791` | — |
| **GNT-R17** | De-contrast overbreak | `readers-gnt/private/01-method/colometry-canon.md:316` | `readers-gnt/5-machinery/validators/colometry/check_r17_de_contrast_overbreak.py` |
| **GNT-R18** | Vocative Rule (Refined Three-Way Treatment) | `readers-gnt/private/01-method/colometry-canon.md:849` | `readers-gnt/5-machinery/validators/colometry/check_r18_vocative.py` |
| **GNT-R18a** | Patriarch-Deity-Triad Indivisibility | `readers-gnt/private/01-method/colometry-canon.md:914` | `readers-gnt/5-machinery/validators/colometry/check_r18a_patriarch_triad.py` |
| **GNT-R19** | Genitive Absolute Binds to the Clause It Frames | `readers-gnt/private/01-method/colometry-canon.md:973` | `readers-gnt/5-machinery/validators/colometry/check_r19_genabs.py` |
| **GNT-R20** | Participial Phrase (Refined) | `readers-gnt/private/01-method/colometry-canon.md:1036` | — |
| **GNT-R22** ⚠ | Orphaned Adverbial Completion *(SUBSUMED into R9-revised, 2026-05-24) | `readers-gnt/private/01-method/colometry-canon.md:1095` | — |
| **GNT-R23** | Dative Indirect Object as Semantic Subject of Infinitive | `readers-gnt/private/01-method/colometry-canon.md:1101` | — |
| **GNT-R24** | Qualifying phrases: escalation vs. restriction | `readers-gnt/private/01-method/colometry-canon.md:323` | — |
| **GNT-R27** | Authorial Style Principle (Principle entry) | `readers-gnt/private/01-method/colometry-canon.md:1255` | — |
| **GNT-R28** | Textual Asymmetry Overrides Editorial Symmetry (Principle entry) | `readers-gnt/private/01-method/colometry-canon.md:746` | `readers-gnt/5-machinery/validators/colometry/check_r28_speech_act_frame.py` |
| **GNT-M4-1** | Subject-Orphan Predicate Completion (Greek Instantiation) | `readers-gnt/private/01-method/colometry-canon.md:1323` | `readers-gnt/5-machinery/validators/colometry/check_m4_gnt_1_subject_orphan.py` |
| **GNT-R28-ext** | Speech-Act Announcement After Frame | `readers-gnt/private/01-method/colometry-canon.md:680` | `readers-gnt/5-machinery/validators/colometry/check_r28_speech_act_frame.py` |
| **GNT-R25** | ὥστε Short-Consecutive-Result Binding | `readers-gnt/private/01-method/colometry-canon.md:1164` | `readers-gnt/5-machinery/validators/colometry/check_r25_hoste_consecutive_result.py` |

## tanakh (26)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **TNK-JM13-maqqef-group** | Maqqef-group indivisibility (Prec 1, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:140` | `readers-tanakh/5-machinery/validators/syntax/validate_maqqef_integrity.py` |
| **TNK-JM103-proclitic-stranding** | Proclitic line-final stranding (Prec 1, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:161` | `readers-tanakh/5-machinery/validators/syntax/validate_line_final_tokens.py` |
| **TNK-JM103e-compound-prep-object** | Compound-preposition object stranding (Prec 1, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:182` | `readers-tanakh/5-machinery/validators/syntax/validate_compound_preposition_object.py` |
| **TNK-JM129-construct-chain** | Construct-chain integrity (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:204` | `readers-tanakh/5-machinery/validators/colometry/validate_construct_chain.py`<br>`readers-tanakh/5-machinery/validators/colometry/validate_bare_construct_head.py` |
| **TNK-JM125-verb-object-bond** | Verb–direct-object nucleus bond (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:225` | `readers-tanakh/5-machinery/validators/syntax/validate_verb_object_bond.py` |
| **TNK-JM125-coordinated-objects** | Coordinated direct-object integrity (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:246` | `readers-tanakh/5-machinery/validators/colometry/validate_coordinated_object.py` |
| **TNK-JM157-complement-integrity** | Obligatory-complement integrity (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:267` | `readers-tanakh/5-machinery/validators/colometry/validate_complement_integrity.py` |
| **TNK-JM177-bonded-pair** | Bonded pair hendiadys/merism (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:288` | `readers-tanakh/5-machinery/validators/colometry/validate_bonded_pair.py` |
| **TNK-JM154-verbless-clause-nucleus** (alias H18.1) | Verbless-clause nucleus integrity (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:309` | `readers-tanakh/5-machinery/validators/colometry/validate_clause_nucleus_split.py` |
| **TNK-JM121-participial-predicate** (alias H18.2) | Participial-predicate nucleus integrity (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:330` | `readers-tanakh/5-machinery/validators/colometry/validate_clause_nucleus_split.py` |
| **TNK-JM133-verb-pp-complement** (alias H18.3) | Verb–PP complement bond (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:351` | `readers-tanakh/5-machinery/validators/colometry/validate_clause_nucleus_split.py` |
| **TNK-JM155-discourse-particle** | Bare discourse-particle indivisibility (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:372` | `readers-tanakh/5-machinery/validators/colometry/validate_bare_discourse_particle.py` |
| **TNK-JM161-interrogative-particle** | Bare interrogative-particle indivisibility (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:393` | `readers-tanakh/5-machinery/validators/colometry/validate_interrogative_clause.py` |
| **TNK-JM156-casus-pendens** | Casus pendens own-line (Prec 3, HARD, SPLIT) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:414` | `readers-tanakh/5-machinery/validators/colometry/validate_clause_nucleus_split.py` |
| **TNK-JM-oath-formula** | Oath-formula integrity (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:435` | — |
| **TNK-JM-cross-verse-continuity** | Cross-verse grammatical-unit continuity (Prec 4, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:456` | — |
| **TNK-JM-wayehi-fef-protasis** | Wayehi-FEF protasis integrity (Prec 4, HARD, BIND/SPLIT) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:481` | — |
| **TNK-JM158-restrictive-relative** | Restrictive relative-clause binding (Prec 5, ADVISORY, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:502` | `validate_restrictive_relative_binding.py (not on disk) (PROPOSED)` |
| **TNK-JM158-nonrestrictive-relative** | Non-restrictive relative-clause licensing (Prec 7, ADVISORY, INFORM) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:523` | — |
| **TNK-JM168-purpose-clause** | Purpose-clause infinitive binding (Prec 5, ADVISORY, JUDGMENT-REQUIRED) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:544` | `validate_purpose_clause_binding.py (not on disk) (PROPOSED)` |
| **TNK-JM159e-conditional-protasis** | Conditional protasis–apodosis integrity (Prec 5, ADVISORY, JUDGMENT-REQUIRED) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:565` | `validate_conditional_protasis_apodosis.py (not on disk) (PROPOSED)` |
| **TNK-JM174-gapped-verb** | Gapped finite verb in parallel bicolon (Prec 6, ADVISORY, INFORM) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:586` | `validate_gapped_verb_parallel.py (not on disk) (PROPOSED)` |
| **TNK-JM157-ki-recitativum** | כִּי recitativum vs. causal disambiguation (Prec 5, ADVISORY, JUDGMENT-REQUIRED) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:607` | `readers-tanakh/5-machinery/validators/colometry/validate_causal_ki.py` |
| **TNK-JM123-inf-abs-predicate** | Infinitive absolute as predicate binding (Prec 3, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:628` | — |
| **TNK-JM147-vocative-extraclausal** (alias H4) | Vocative and extra-clausal element placement (Prec 6, ADVISORY, INFORM) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:652` | — |
| **TNK-JM160-negation-scope** | Negation-particle scope binding (Prec 2, HARD, BIND) | `readers-tanakh/1-method/canon/constraint_catalog_v1.md:673` | `readers-tanakh/5-machinery/validators/syntax/validate_line_final_tokens.py` |

## Validators naming a rule with no definition heading (0)

None.
