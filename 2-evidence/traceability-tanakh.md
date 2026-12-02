# Traceability — Tanakh: theory → rule → validator

**Generated** by `5-machinery/scripts/build_traceability_index.py`. Regenerate rather than hand-edit the table; the Grounding column is the exception and is curated by hand.

- Constraints in catalog: **26**
- With a scholarly `Source`: **26/26**
- With a name-matched validator: **17/26**
- Validators with no matching constraint: **14**

> The catalog is `readers-tanakh/1-method/canon/constraint_catalog_v1.md` (live canon; restored from `_archive/` by `a69b3a236`, 2026-08-11).
> Every entry is still `Status: DRAFT`, pending corpus-fixture validation.
> *Source count:* a constraint counts as sourced when it carries a `Source` line; `TNK-JM-cross-verse-continuity` cites only project canon, so 25 rest on outside scholarship.

## Grounding vocabulary

| Value | Means |
|---|---|
| `GROUNDED` | Source asserts the unit coheres **and** that this bears on segmentation |
| `DESCRIBED` | Source establishes the phenomenon; the segmentation inference is ours |
| `PROJECT` | No external source — a deliberate engineering decision |
| `UNGROUNDED` | Neither source nor rationale — candidate for retirement |
| `MISCITED` | The section named does not cover the claim. A defect in the **citation**, not a verdict on the rule. |
| `UNVERIFIED` | Not yet judged by a human. The generator never guesses. |

## Constraints

*Grounding judged: **7/26** (9 examined; 2 of those deliberately left `UNVERIFIED`). Curated in `2-evidence/traceability-grounding.json`, merged at build time so regenerating never discards it.*

| Constraint | Source (scholarship) | Validator | Grounding |
|---|---|---|---|
| `TNK-JM13-maqqef-group` | Joüon §13; Layer 1 hebrew-break-legality.md row H1 | `validate_maqqef_integrity` | `UNVERIFIED` |
| `TNK-JM103-proclitic-stranding` | Joüon §103 (prepositions), §137 (conjunction waw), §125 (object marker), §160 (negation) | **— none —** | `UNVERIFIED` ✓2026-11-30 — Partly miscited: of the four sections cited (§103, §137, §125, §160), §137 is 'Determination and indetermination: the article' (printed p. 473), not the conjunction waw — that is §104 'Conjunction' (p. 319). The other three are not yet read, so the row stays UNVERIFIED. |
| `TNK-JM103e-compound-prep-object` | Joüon §103e | `validate_compound_preposition_object` | `UNVERIFIED` |
| `TNK-JM129-construct-chain` | Joüon §129; WO §9.3, §9.5; canon H2 | `validate_construct_chain`<br>`validate_bare_construct_head` | `DESCRIBED` ✓2026-08-11 — strongest DESCRIBED in the catalog — Joüon asserts the construct chain is indissoluble in the language's own terms, but never addresses line boundaries; converting syntactic inseparability into a segmentation rule is our step |
| `TNK-JM125-verb-object-bond` | Joüon §125; WO §10.2.1; canon M2 | `validate_verb_object_bond` | `UNVERIFIED` ✓2026-08-11 — PARTIAL — adjacent evidence found that CAUTIONS against a strong bond; §125 itself not yet read in full |
| `TNK-JM125-coordinated-objects` | Joüon §125; WO §10.2.1; canon M2 + SJ1 | `validate_coordinated_object` | `UNVERIFIED` |
| `TNK-JM157-complement-integrity` | Joüon §157; WO §38.3; canon H7 | `validate_complement_integrity` | `UNVERIFIED` |
| `TNK-JM177-bonded-pair` | Joüon §177; WO §4.6.5; canon M1 | `validate_bonded_pair` | `UNVERIFIED` |
| `TNK-JM154-verbless-clause-nucleus` | Joüon §154; WO §8.4; canon H18.1 | `validate_clause_nucleus_split` | `UNVERIFIED` |
| `TNK-JM121-participial-predicate` | Joüon §121; WO §37.6; canon H18.2 | `validate_participial_speech_frame` | `UNVERIFIED` |
| `TNK-JM133-verb-pp-complement` | Joüon §133; WO §11.4.1; canon H18.3 / M2 | `validate_verb_object_bond`<br>`validate_complement_integrity` | `UNVERIFIED` |
| `TNK-JM155-discourse-particle` | Joüon §155; AC §4.5; canon H14 + M3 | `validate_bare_discourse_particle` | `UNVERIFIED` |
| `TNK-JM161-interrogative-particle` | Joüon §161; canon M3 | `validate_interrogative_clause`<br>`validate_bare_discourse_particle` | `UNVERIFIED` |
| `TNK-JM156-casus-pendens` | Joüon §156; WO §4.7; canon H15 | **— none —** | `DESCRIBED` ✓2026-08-11 — best-warranted DESCRIBED so far — Joüon asserts DETACHMENT ('stand aloof', 'suspended'), which is the direction a SPLIT rule needs, but still says nothing about line boundaries |
| `TNK-JM-oath-formula` | Joüon §147 (oaths and adjurations); canon M4 + §1 formula integrity | `validate_oath_formula` | `MISCITED` ✓2026-11-30 — Cites Joüon §147 for oaths and adjurations; §147 is 'Pronominal substitutions'. The oath section is §165 ('Clause of curse and oath', printed p. 582), which the catalog already cites correctly elsewhere — a transcription slip. |
| `TNK-JM-cross-verse-continuity` | Canon H10; §1 versification-is-not-a-break-signal | `validate_cross_verse_continuity` | `PROJECT` — cites only Canon H10 and our own §1; the JM prefix implies Joüon but no section is given |
| `TNK-JM-wayehi-fef-protasis` | Joüon §155 / WO §33.1.1c; canon H16 | `validate_wayehi_protasis` | `UNVERIFIED` |
| `TNK-JM158-restrictive-relative` | Joüon §158; WO §19.1 | **— none —** | `UNVERIFIED` |
| `TNK-JM158-nonrestrictive-relative` | Joüon §158; WO §19.3 | **— none —** | `UNVERIFIED` |
| `TNK-JM168-purpose-clause` | Joüon §168; WO §36.2.2; canon H7 extension | **— none —** | `UNVERIFIED` |
| `TNK-JM159e-conditional-protasis` | Joüon §159e; WO §38.1 | `validate_wayehi_protasis` | `MISCITED` ✓2026-08-11 — §159 is 'Circumstantial clause'; conditional clauses are §167. Verified against the 2006 text, not just the TOC. |
| `TNK-JM174-gapped-verb` | Joüon §174 (gapping); WO §8.3.2 | `validate_verb_object_bond` | `MISCITED` ✓2026-11-30 — Cites Joüon §174 for gapping; §174 is 'Comparative clause'. finding-claim4-is-grounded.md proposes §125x (omission of the object from a second verb) — not yet read. |
| `TNK-JM157-ki-recitativum` | Joüon §157.3; WO §39.3.4; canon H7 complement integrity | **— none —** | `UNVERIFIED` |
| `TNK-JM123-inf-abs-predicate` | Joüon §123; WO §35.3 | **— none —** | `UNVERIFIED` |
| `TNK-JM147-vocative-extraclausal` | Joüon §147 (vocative and extra-clausal elements); WO §4.7; canon H4 | **— none —** | `MISCITED` ✓2026-11-30 — Cites Joüon §147 for the vocative and extra-clausal elements; §147 is 'Pronominal substitutions'. The vocative is treated under the article, §137 (§137g per finding-claim4-is-grounded.md — that sub-section not yet read). |
| `TNK-JM160-negation-scope` | Joüon §160 (לֹא / אַל / אֵין); WO §39.3.3 | **— none —** | `UNVERIFIED` |

## Verified against the source

Each entry below was judged only after opening the receipt. Quote is verbatim; page is as printed in the source, not the PDF page.

### TNK-JM125-verb-object-bond — `UNVERIFIED`

> The cohesion between the verb and its internal or cognate object as in (1) שְׁמוּעָה שָׁמַעְתִּי or שמעתי שמועה appears to be much less than that between the finite verb and the infinitive absolute, as in (2) שָׁמוֹעַ שָׁמַעְתִּי or שמעתי שמוע. This is shown by the fact that in (1) the two constituents are often separated by various elements, whereas in (2) such a separation occurs extremely rarely …

- **Page**: 549 (§155o) — NOT §125, which is the cited section
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `~/Desktop/jouon.pdf (complete export) PDF pp.2185-2186, read as rendered page images 2026-11-30 (Hebrew stress marks omitted); also atu-nlp-wiki/raw/Jouon-2006.pdf PDF p.202. Corrected 2026-11-30: the earlier 'verbatim' quote put example (2)'s infinitive-absolute form into example (1) and dropped both unpointed alternants.`
- **Checked**: 2026-08-11

LEFT UNVERIFIED DELIBERATELY. The quote above is from §155o, not the cited §125, and it concerns the INTERNAL or COGNATE object (שְׁמוּעָה שָׁמַעְתִּי — which Joüon contrasts with the infinitive-absolute construction שָׁמוֹעַ שָׁמַעְתִּי), while the constraint targets the direct object resolved from Macula frame-arg A1. So it is adjacent evidence, not decisive — and typing the row off it would be exactly the sloppiness this column exists to prevent. It is recorded because it cuts AGAINST the rule: Joüon observes that verb and internal object are 'often separated by various elements', which is a poor foundation for a bind. Two things make that less alarming than it looks: the constraint is already demoted to ADVISORY (v1.1, per a §7.3 retroactive audit), and §125a — read at p.411 — does state that the accusative 'is subordinated to the verb', a genuine dependency claim. Resolving this needs §125 read through its object-order subsections (§125p-t) and the WO §10.2.1 half, for which there is no receipt.

### TNK-JM159e-conditional-protasis — `MISCITED`

> e — Verbal clause: Gn 18.13 הַאַף אָמְנָם אֵלֵד וַאֲנִי זָקַנְתִּי is it that I shall truly give birth, being old as I am?

- **Page**: 566 (§159e, shortly before the §160 heading) — corrected 2026-11-30 from 567, by the export's [p. N] markers
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `atu-nlp-wiki/raw/Jouon-2006.pdf (PDF p.85). Re-pinned 2026-11-30 to Stan's complete export (~/Desktop/jouon.pdf) PDF p.2259; the old receipt page in atu-nlp-wiki/raw/Jouon-2006.pdf (a concatenation of Logos page-range exports) no longer resolves to this text.`
- **Checked**: 2026-08-11

The constraint cites 'Joüon §159e' for a conditional protasis. §159 is Circumstantial clause, and §159e is a circumstantial VERBAL clause — the Gn 18.13 example above is a rhetorical question with a concessive circumstantial, not a protasis. Conditional clauses are §167 ('Conditional clause. [a Use of juxtaposition; b Expressed by Waw; c אִם, לוּ and כִּי; g Tenses; k Unreal condition ...]'). The §167 route also has the WO cross-reference the constraint pairs with. This says nothing about whether the constraint itself is right — only that its warrant points at the wrong section. Suspected from the TOC earlier the same day; now confirmed by reading the page, which matters because the TOC alone cannot show what §159e actually contains.

### TNK-JM156-casus-pendens — `DESCRIBED`

> A noun or a pronoun is often placed at the head of a clause in such a way as to stand aloof from what follows, and then resumed by means of a retrospective pronoun. The noun is thus suspended, so to speak, hence it is termed casus pendens.

- **Page**: 551 (§156a) — corrected 2026-11-30 from 552; poetic parallelism at 552-553 (§156aa)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `atu-nlp-wiki/raw/Jouon-2006.pdf (PDF pp. 205-206). Re-pinned 2026-11-30 to Stan's complete export (~/Desktop/jouon.pdf) PDF p.2203; the old receipt page in atu-nlp-wiki/raw/Jouon-2006.pdf (a concatenation of Logos page-range exports) no longer resolves to this text.`
- **Checked**: 2026-08-11

Citation is correct: §156 is 'APPENDIX: Casus pendens before a nominal or verbal clause', exactly as named. The support is the strongest yet found. The constraint is a SPLIT — the casus pendens should occupy its own line — and Joüon supplies detachment language rather than cohesion language: the noun 'stands aloof from what follows' and is 'suspended'. That is the inverse of the construct-chain case, where Joüon asserts cohesion and we infer do-not-break; here he asserts detachment and we infer do-break. The direction matches the rule. Footnote 1 adds an information-structure warrant: 'the topic would correspond to what is, in traditional Hebrew grammars, called casus pendens, and the comment to what follows it' — two units, not one. §156aa is a bonus for this program specifically: 'in many cases poetic parallelism appears to lead to the use of the casus pendens', which places the construction where colometry matters most. WHY STILL NOT GROUNDED: Joüon is describing syntax and information structure, not text layout. He nowhere says the suspended noun should be written on a separate line. The step from 'syntactically aloof' to 'typographically separate' remains ours — better motivated than any other row so far, but ours.

### TNK-JM129-construct-chain — `DESCRIBED`

> for the construct state בְּנֵי would be separated from its resting point: it would be constructed, as it were, in cantilever and would not lean on a resting point

- **Page**: 435 (§129a); chain length at 436 (§129c)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `atu-nlp-wiki/raw/Jouon-2006.pdf (PDF pp. 20-21). Re-pinned 2026-11-30 to Stan's complete export (~/Desktop/jouon.pdf) PDF p.1747; the old receipt page in atu-nlp-wiki/raw/Jouon-2006.pdf (a concatenation of Logos page-range exports) no longer resolves to this text.`
- **Checked**: 2026-08-11

The citation is CORRECT and the support is strong. §129 is 'Genitive and construct state' as cited, and §129a states that a nomen regens separated from its nomen rectum would stand 'in cantilever' with no resting point — an assertion of impossibility, not merely of cohesion. §129c independently confirms the edge case the constraint handles: chains run to 4 nouns (Gn 41.10) and 6 (Is 21.17), and all levels hold together. §129d calls them 'two mutually dependent nouns'. WHY NOT GROUNDED: Joüon describes SYNTACTIC inseparability — you cannot construct the phrase otherwise, you cannot insert material between the terms. He nowhere discusses where a line ends in a written edition. Our rule converts 'cannot stand alone syntactically' into 'must not be divided by a line break', and that inference is ours. Note also that Joüon himself uses 'break' for a syntactic alternative — 'sometimes a ל can break the chain of genitives' (§129c, §130c) — which is a different operation from a typographic break and should not be read as licence for one.

### TNK-JM-oath-formula — `MISCITED`

> § 147. Pronominal substitutions

- **Page**: 511 (§147 heading)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `~/Desktop/jouon.pdf (Stan's complete export, 2026-11-30) PDF p.2046; English text layer`
- **Checked**: 2026-11-30

Defect in the citation, not a verdict on the rule. Correct target: §165 Clause of curse and oath (p. 582).

### TNK-JM147-vocative-extraclausal — `MISCITED`

> § 147. Pronominal substitutions

- **Page**: 511 (§147 heading)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `~/Desktop/jouon.pdf (Stan's complete export, 2026-11-30) PDF p.2046; English text layer`
- **Checked**: 2026-11-30

Defect in the citation, not a verdict on the rule. Candidate target §137g is unverified until read.

### TNK-JM174-gapped-verb — `MISCITED`

> § 174. Comparative clause

- **Page**: 604 (§174 heading)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `~/Desktop/jouon.pdf (Stan's complete export, 2026-11-30) PDF p.2406; English text layer`
- **Checked**: 2026-11-30

Defect in the citation, not a verdict on the rule.

### TNK-JM103-proclitic-stranding — `UNVERIFIED`

> § 137. Determination and indetermination: the article

- **Page**: 473 (§137 heading)
- **Edition**: Joüon–Muraoka, A Grammar of Biblical Hebrew, revised English edition, Roma: Pontificio Istituto Biblico, 2006
- **Receipt**: `~/Desktop/jouon.pdf (Stan's complete export, 2026-11-30) PDF p.1899; English text layer`
- **Checked**: 2026-11-30

Repoint the waw citation to §104; then read §103/§125/§160 before judging the row.


## Validators with no matching constraint

Each is either implementing a rule absent from the catalog, or implementing nothing the catalog knows about. Both are defects.

- `check_canon_alignment`
- `check_canon_extensions`
- `validate_blessed_cursed_chain`
- `validate_canon_retirement_residue`
- `validate_causal_ki`
- `validate_doc_pointers`
- `validate_genealogy_uniformity`
- `validate_line_final_tokens`
- `validate_list_formula_uniformity`
- `validate_parallel_clause_split`
- `validate_parallel_series_uniformity`
- `validate_short_orphan_line`
- `validate_short_verse_fronting`
- `validate_speech_intro_framing`
