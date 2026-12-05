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

## framework (cross) (87)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **FW-SEAM** | Grammar licenses where a break *may* fall: at a seam | `atu-method/1-method/framework.md:24` | — |
| **FW-SEAM-SA** | S-a clause-like:** between clauses, main or subordinate, and before a | `atu-method/1-method/framework.md:25` | — |
| **FW-SEAM-SA-SERIES** | A series of three or more co-functional participle clauses, each | `atu-method/1-method/framework.md:29` | — |
| **FW-SEAM-SG-RETIRED** ⚠ | S-g after a heavy subject, retired as a seam of | `atu-method/1-method/framework.md:33` | — |
| **FW-SEAM-SB** | S-b member:** between coordinated members (*either … or*, *both … | `atu-method/1-method/framework.md:34` | — |
| **FW-SEAM-SC** | S-c non-integrated:** around a nonrestrictive apposition (a restrictive one, "my | `atu-method/1-method/framework.md:35` | — |
| **FW-SEAM-SD** | S-d fronted:** after a fronted element: a topic, but never | `atu-method/1-method/framework.md:41` | — |
| **FW-SEAM-SE** | S-e regulatory:** before a stand-alone *yea*, from a closed per-corpus | `atu-method/1-method/framework.md:42` | — |
| **FW-SEAM-SF** | S-f resumption:** where an interrupted clause resumes after an aside. | `atu-method/1-method/framework.md:43` | — |
| **FW-SEAM-SH** | S-h adjunct phrase** (w52; `[ours]`: carrying Marschall's T3(b) over to | `atu-method/1-method/framework.md:44` | — |
| **FW-SEAM-NOPUNCT** | Every seam detector keys on punctuation-invariant structure. The punctuation bar | `atu-method/1-method/framework.md:67` | — |
| **FW-ADDRESS** | The break before an interjection or a form of address | `atu-method/1-method/framework.md:69` | — |
| **FW-GUARD** | The guard: §2.1.** A licensed break may be taken only | `atu-method/1-method/framework.md:70` | — |
| **FW-BARS** | (a) The grammar bars** (m86; seam.md § "Not a seam"; | `atu-method/1-method/framework.md:72` | — |
| **FW-BAR-LINEEND** | end a line right after any of these, when its | `atu-method/1-method/framework.md:73` | — |
| **FW-BAR-AUX** | separate an auxiliary or copula from its verb, even across | `atu-method/1-method/framework.md:74` | — |
| **FW-BAR-COMP** | separate a verb from a complement it requires. That covers | `atu-method/1-method/framework.md:75` | — |
| **FW-BAR-ADJCOMP** | separate an adjective from its complement ("desirous to know"); | `atu-method/1-method/framework.md:76` | — |
| **FW-BAR-CORREL** | separate the first term of a correlative from its second | `atu-method/1-method/framework.md:77` | — |
| **FW-BAR-CLEFT** | cut a cleft; | `atu-method/1-method/framework.md:78` | — |
| **FW-BAR-NP** | cut a noun phrase inside itself, either a prenominal modifier | `atu-method/1-method/framework.md:79` | — |
| **FW-BAR-REL** | separate a noun or pronoun from a relative, participle or | `atu-method/1-method/framework.md:80` | — |
| **FW-BAR-CLOSURE** | The closure tests that are grammar also bar: pro-drop and | `atu-method/1-method/framework.md:82` | — |
| **FW-GUARD-BC** | (b) Backward containment** (`[ours]`) stays a guard (m86, m90). Its | `atu-method/1-method/framework.md:84` | — |
| **FW-RBARS** | (c) Rulings that bar | `atu-method/1-method/framework.md:86` | — |
| **FW-RBAR-SHAREDAUX** | A bare verb never splits from the auxiliary or modal | `atu-method/1-method/framework.md:87` | — |
| **FW-RBAR-SUBJ** | m40's subject bar: no break inside a subject before its | `atu-method/1-method/framework.md:88` | — |
| **FW-RBAR-AICTP** | BoFM's "And it came to pass" never stands as a | `atu-method/1-method/framework.md:89` | — |
| **FW-RBAR-LONE** | A bare function word, an interjection, a hortatory particle or | `atu-method/1-method/framework.md:90` | — |
| **FW-RBAR-FLOOR** | The 3-word floor is `[ours]` (no source sets a word | `atu-method/1-method/framework.md:91` | — |
| **FW-RBAR-OURS** | Every ruling tagged `[ours]` in the status key keeps its | `atu-method/1-method/framework.md:92` | — |
| **FW-GUARD-SENT** | A guard failure never joins two independent sentences: that case | `atu-method/1-method/framework.md:94` | — |
| **FW-ACT** | Activation.** **At a clause seam (S-a)**, a break that is | `atu-method/1-method/framework.md:95` | — |
| **FW-MOT** | Motivations** (seam.md) | `atu-method/1-method/framework.md:104` | — |
| **FW-MOT-D3** | discontinuity of time, place, participant or action (matrix D3). **Every | `atu-method/1-method/framework.md:105` | — |
| **FW-MOT-D4** | a parallel member (D4), on two grounds (w60): (i) a | `atu-method/1-method/framework.md:106` | — |
| **FW-MOT-D5** | an author marker from §2.2's closed registry (D5); | `atu-method/1-method/framework.md:112` | — |
| **FW-MOT-SCSF** | an interruption or its resumption (S-c, S-f); | `atu-method/1-method/framework.md:113` | — |
| **FW-MOT-REF** | a new referent. | `atu-method/1-method/framework.md:114` | — |
| **FW-WT** | Weights**, the rules w46 (a′) grades TENDENCY. Each adds to | `atu-method/1-method/framework.md:115` | — |
| **FW-WT-OURS** | Weights tagged `[ours]` | `atu-method/1-method/framework.md:122` | — |
| **FW-WT-SAMEEVENT** | the bare same-event coordinated verb (m37 (c)'s first sentence and | `atu-method/1-method/framework.md:123` | — |
| **FW-WT-N3** | the N=3+ cliff; | `atu-method/1-method/framework.md:124` | — |
| **FW-WT-SUBJ** | m40's subject bar at the sites m93 and m96 name, | `atu-method/1-method/framework.md:125` | — |
| **FW-WT-SHAREDAUX** | a pair of verbs that share one auxiliary or modal, | `atu-method/1-method/framework.md:126` | — |
| **FW-WT-PAIR** | a pair of members joined by *and* under one governor | `atu-method/1-method/framework.md:140` | — |
| **FW-CF** | Counterforces | `atu-method/1-method/framework.md:141` | — |
| **FW-CF-CONT** | continuity, which joins only when both tail signs hold: the | `atu-method/1-method/framework.md:142` | — |
| **FW-CALIB** | Weights, curve and threshold are per-corpus calibration starting points (m86 | `atu-method/1-method/framework.md:149` | — |
| **FW-WITNESS** | Outside witnesses measure.** Success is judged against witnesses not derived | `atu-method/1-method/framework.md:150` | — |
| **FW-SIZE** | Size sets the pressure. It never creates a seam, never | `atu-method/1-method/framework.md:152` | — |
| **FW-SIZE-FRAMECOUNT** | A frame-marker's words are not counted** in a line's length | `atu-method/1-method/framework.md:159` | — |
| **FW-SIZE-BAND** | Which band governs is an audience question.** The BoFM's initial | `atu-method/1-method/framework.md:160` | — |
| **FW-SIZE-OUTER** | Past the outer bound** (Marschall L2, 35 syllables; about 25 | `atu-method/1-method/framework.md:161` | — |
| **FW-REVIEW** | Scrutiny keeps two tiers | `atu-method/1-method/framework.md:162` | — |
| **FW-GAUGE** | BoFM: Skousen is the gauge for each weight's length curve | `atu-method/1-method/framework.md:169` | — |
| **FW-KEEP** | Length is a cost on keeping a line whole, never | `atu-method/1-method/framework.md:181` | — |
| **FW-KEEP-JD** | A ratified join-default is one, for example a trailing purpose | `atu-method/1-method/framework.md:183` | — |
| **FW-KEEP-CEIL** | Each keep-reason has a word ceiling**, save one: w98's frame | `atu-method/1-method/framework.md:185` | — |
| **FW-KEEP-GOLD** | A keep-reason counts only once its detector is scored on | `atu-method/1-method/framework.md:186` | — |
| **FW-KEEP-R7** | BOFM-R7 folds into one purpose keep-reason:** any main verb, finite | `atu-method/1-method/framework.md:187` | — |
| **FW-SIZE-FORMULAS** | m103's no-count rule extends to a closed, named list of | `atu-method/1-method/framework.md:188` | — |
| **FW-KEEP-SCOPE** | Scope | `atu-method/1-method/framework.md:192` | — |
| **FW-BASIS** | A rule's force may not exceed its basis** (atu-nlp-wiki w65 | `atu-method/1-method/framework.md:196` | — |
| **FW-W66** | Batch w66 (ruled 2026-12-03, "we'll go w/your recs") | `atu-method/1-method/framework.md:204` | — |
| **FW-W71** | w71 (b)** (Stan 2026-12-03: *"w71b"*). The verb–object and verb–complement bars | `atu-method/1-method/framework.md:212` | — |
| **FW-GUARD-STATUS** | Status of each rule below** (Stan's ruling of atu-nlp-wiki w46 | `atu-method/1-method/framework.md:218` | — |
| **FW-REL-W47** | Relatives and participles on a noun (atu-nlp-wiki w47).** Grammar's own | `atu-method/1-method/framework.md:224` | — |
| **FW-SERIES-W48** | Series (w48, `[ours]`).** Once a series of three or more | `atu-method/1-method/framework.md:229` | — |
| **FW-TEST-FWD** | Forward grammatical closure** — the line is grammatically complete on | `atu-method/1-method/framework.md:234` | — |
| **FW-TEST-BWD** | Backward referential self-containment** — the line's referents are established in | `atu-method/1-method/framework.md:236` | — |
| **FW-ASYM** | Asymmetry | `atu-method/1-method/framework.md:240` | — |
| **FW-PERFORMATIVE** | The performative assertion-matrix is settled by this:** a first-person performative | `atu-method/1-method/framework.md:245` | — |
| **FW-QUOTE** | Quote-status is not sufficient by itself; it counts when a | `atu-method/1-method/framework.md:247` | — |
| **FW-REL-BIND** | Restrictive relative clause binding** is a corollary: restrictive relatives bind | `atu-method/1-method/framework.md:249` | — |
| **FW-REASON** | Reason clauses** (m14 Q1, 2026-11-30). A reason clause **inside a | `atu-method/1-method/framework.md:251` | — |
| **FW-ALLOW** | Six allowances worked out on Book of Mormon English** — | `atu-method/1-method/framework.md:253` | — |
| **FW-CLASS** | Named classes** (m46; ruled as m81, 2026-12-01). A line that | `atu-method/1-method/framework.md:263` | — |
| **FW-CLASS-0** | Class 0 — grounds admitted before m46**, named here in | `atu-method/1-method/framework.md:265` | — |
| **FW-CLASS-1** | Class 1 — descriptive participial asides** (m45, ruled as m80 | `atu-method/1-method/framework.md:266` | — |
| **FW-CAND-PERIOD** | Candidate, not admitted — member of a rhetorical period.** The | `atu-method/1-method/framework.md:275` | — |
| **FW-CAND-REITSUBJ** | Candidate, not admitted — a reiterated subject with an apposition | `atu-method/1-method/framework.md:282` | — |
| **FW-PUNCT** | Punctuation has ZERO force — including parser decisions conditioned on | `atu-method/1-method/framework.md:293` | — |
| **FW-MARKER** | A candidate line that is **closure-eligible under (A)** — forward-closed | `atu-method/1-method/framework.md:303` | — |
| **FW-MARKER-REG** | Registry discipline.** Each marker is registered per-corpus with its bidirectional-test | `atu-method/1-method/framework.md:312` | — |
| **FW-DEFAULT** | Default action**: a break that grammar licenses (§2 step 1, | `atu-method/1-method/framework.md:314` | — |
| **FW-MARKER-A1** | BoFM registry exception to condition (ii) — the verbless amplifier | `atu-method/1-method/framework.md:316` | — |

## hebrew (cross) (14)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **HEB-B1** | Vocative binds backward | `atu-method/1-method/binding-rules-hebrew.md:15` | — |
| **HEB-B2** | Appositive (object-marker check) | `atu-method/1-method/binding-rules-hebrew.md:22` | — |
| **HEB-B3** | Restrictive ʾăšer binds backward | `atu-method/1-method/binding-rules-hebrew.md:29` | — |
| **HEB-B4** | REMOVED | `atu-method/1-method/binding-rules-hebrew.md:37` | — |
| **HEB-B5** | Wayhi temporal frame binds forward | `atu-method/1-method/binding-rules-hebrew.md:43` | — |
| **HEB-B6** | Casus pendens resumption | `atu-method/1-method/binding-rules-hebrew.md:54` | — |
| **HEB-B7** | Bare wayyiqtol pair (hendiadys-like) | `atu-method/1-method/binding-rules-hebrew.md:65` | — |
| **HEB-B8** | Hineh-presentative + asyndetic-qatal attribute | `atu-method/1-method/binding-rules-hebrew.md:71` | — |
| **HEB-B9** | Ne'um authenticating formula | `atu-method/1-method/binding-rules-hebrew.md:77` | — |
| **HEB-B10** | Purposive infinitive construct | `atu-method/1-method/binding-rules-hebrew.md:83` | — |
| **HEB-B11** | Verb-of-cognition + ki-complement | `atu-method/1-method/binding-rules-hebrew.md:89` | — |
| **HEB-B12** | Reop forward-binding | `atu-method/1-method/binding-rules-hebrew.md:95` | — |
| **HEB-B13** | Participial attribute (refined) | `atu-method/1-method/binding-rules-hebrew.md:101` | — |
| **HEB-B14** | Asyndetic predicate (yiqtol / qatal without waw) | `atu-method/1-method/binding-rules-hebrew.md:108` | — |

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
| **LXX-B2** | Restrictive ὅς / ὅστις binds backward | `atu-method/1-method/binding-rules-lxx.md:89` | — |
| **LXX-B3** | καὶ ἐγένετο + temporal anchor binds forward — DEFAULT-DISABLED (v2) | `atu-method/1-method/binding-rules-lxx.md:102` | — |
| **LXX-B4** | Purposive τοῦ + infinitive binds backward | `atu-method/1-method/binding-rules-lxx.md:116` | — |
| **LXX-B5** | Bare λέγων / εἶπεν speech-frame complement binds forward | `atu-method/1-method/binding-rules-lxx.md:128` | — |
| **LXX-B6** | Genitive absolute binds backward (Greek-original) | `atu-method/1-method/binding-rules-lxx.md:140` | — |
| **LXX-B7** | ὅτι complement of cognition / perception binds backward | `atu-method/1-method/binding-rules-lxx.md:153` | — |
| **LXX-B8** | Discourse particle δέ / γάρ / μέν / οὖν: NO-OP (clarification rule) | `atu-method/1-method/binding-rules-lxx.md:165` | — |
| **LXX-B9** | Asyndetic predicate (Hebrew HEB-B14 analog): NOT PORTED | `atu-method/1-method/binding-rules-lxx.md:176` | — |
| **LXX-B10** | Hineh-presentative (Hebrew HEB-B8): partially ported via LXX-B0 | `atu-method/1-method/binding-rules-lxx.md:186` | — |
| **LXX-B11** | Casus pendens (Hebrew HEB-B6): NOT PORTED | `atu-method/1-method/binding-rules-lxx.md:196` | — |
| **LXX-B12** | Ne'um authenticating formula (Hebrew HEB-B9): partially ported | `atu-method/1-method/binding-rules-lxx.md:206` | — |
| **LXX-B13** | Participial attribute with εἰμί (Hebrew HEB-B13 analog) | `atu-method/1-method/binding-rules-lxx.md:218` | — |

## bofm (28)

| ID | Title | Defined at | Validators |
|---|---|---|---|
| **BOFM-R1** | AICTP Formula Integrity | `readers-bofm/1-method/colometry-canon.md:415` | — |
| **BOFM-R5** | Equivalence "Or" as Appositive | `readers-bofm/1-method/colometry-canon.md:466` | — |
| **BOFM-R6** | Causal Clauses Break | `readers-bofm/1-method/colometry-canon.md:544` | — |
| **BOFM-R7** | Purpose Clauses Break | `readers-bofm/1-method/colometry-canon.md:610` | — |
| **BOFM-R9** | Never End a Line on a Conjunction | `readers-bofm/1-method/colometry-canon.md:699` | — |
| **BOFM-R10** | Never Split Verb from Direct Object | `readers-bofm/1-method/colometry-canon.md:737` | — |
| **BOFM-R11** | Never End a Line on an Article (Determiner) | `readers-bofm/1-method/colometry-canon.md:811` | — |
| **BOFM-R12** | Never Split Auxiliary from Main Verb | `readers-bofm/1-method/colometry-canon.md:849` | — |
| **BOFM-R13a** | Never End a Line on a Preposition Seeking Its Object | `readers-bofm/1-method/colometry-canon.md:967` | — |
| **BOFM-R15** | Vocative Units Are Indivisible | `readers-bofm/1-method/colometry-canon.md:1007` | — |
| **BOFM-R16** | Dangling "That" After AICTP | `readers-bofm/1-method/colometry-canon.md:1094` | — |
| **BOFM-R17** | Complement Integrity | `readers-bofm/1-method/colometry-canon.md:1160` | — |
| **BOFM-R18** | Fixed Idiom Integrity | `readers-bofm/1-method/colometry-canon.md:1261` | — |
| **BOFM-R18a** | Patriarch-Deity-Triad Fixed Formula | `readers-bofm/1-method/colometry-canon.md:1327` | — |
| **BOFM-R19** | Cataphoric "That"/Relative Clauses Break; Anaphoric Merge | `readers-bofm/1-method/colometry-canon.md:1395` | — |
| **BOFM-R20** | No-Anchor Rule | `readers-bofm/1-method/colometry-canon.md:1504` | — |
| **BOFM-R21** | Participial Absolute Integrity | `readers-bofm/1-method/colometry-canon.md:1619` | — |
| **BOFM-R22** | Divine Title Appositives | `readers-bofm/1-method/colometry-canon.md:1680` | — |
| **BOFM-R23** | Date Colophon Integrity | `readers-bofm/1-method/colometry-canon.md:1813` | — |
| **BOFM-R26** | Adjective (or NOUN-as-Predicate) + "That" Complement Stays Together | `readers-bofm/1-method/colometry-canon.md:1947` | — |
| **BOFM-R28** | Speech-Act Announcement After Frame | `readers-bofm/1-method/colometry-canon.md:2165` | — |
| **BOFM-R29** | Bare Infinitival Orphan Integrity | `readers-bofm/1-method/colometry-canon.md:2250` | — |
| **BOFM-M4-1** | Subject-Orphan Predicate Completion | `readers-bofm/1-method/colometry-canon.md:2737` | `readers-bofm/5-machinery/validators/colometry/validate_m4_bofm_1_subject_orphan.py` |
| **BOFM-R27** | "Insomuch That" Binding | `readers-bofm/1-method/colometry-canon.md:2029` | — |
| **BOFM-EP-1** | "According To" Manner vs. Source | `readers-bofm/1-method/colometry-canon.md:2322` | — |
| **BOFM-EP-3** | Inverted Predicate | `readers-bofm/1-method/colometry-canon.md:2418` | — |
| **BOFM-EP-4** | Title/Role Stays With Its Domain | `readers-bofm/1-method/colometry-canon.md:2516` | — |
| **BOFM-EP-5** | Virtue/Vice Lists | `readers-bofm/1-method/colometry-canon.md:2615` | — |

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
