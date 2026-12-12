# Clause tags for the Book of Mormon: one plan

2026-12-10. Merges the label design (atu-nlp-wiki `admin/clause-tagging-2026-12-10/`, draft, unaudited) with the trial design (readers-bofm, its lever-2 C5 / C6 / C7 design of the same day, approved by atu-method). Asked by Stan: better, finer parsing of clause kinds, perhaps as Text-Fabric.

## What gets tagged, and from where

Tag only what a break rule reads. UD stays; tags sit in a file beside it, keyed by verse and token. No label rests on punctuation. Position against the main clause is computed from the tree.

| Tag | Source | State |
|---|---|---|
| Clause kind (relative, complement, free, cleft) and what a relative attaches to | trial C6, scored on PPCEME gold (m128) | design approved |
| *-ing* clause: describes a noun, or adds a circumstance | trial C7 (m129) | design approved |
| Purpose or complement | trial C5 (m112) | design approved |
| Adverbial type (time, condition, reason, purpose, result, exception …) | subordinator plus a paraphrase test | not built |
| Relative: identifying or describing | stated grammatical tests, then a hand-made answer key; no gold treebank labels it | first classifier decides about 47% on stated grounds |
| Phrase on a verb: required by the verb (goal, recipient …) or not | asked by atu-nlp-wiki from Stan's 100-verse marking, where the parse labels both `obl`; its analysis is unaudited | not designed; no source chosen |

## Order

0. **Provisional tags, already made** (atu-nlp-wiki `admin/clause-tagging-2026-12-10/tags-provisional.tsv`, 18,941 clauses from a punctuation-free parse): by its own columns about 62% on a stated test, 19% guessed, 17% open. No accuracy is measured; it is for counting only and no rule reads it. Each trial that passes overwrites its class. A Text-Fabric rebuild can load it now, reliability column included.

Steps 1 and 2 run in parallel; neither waits on the other.

1. **Trials C5, C6, C7.** Punctuation-stripped, two independent readers, examples from Old Testament gold, test on New Testament gold and non-biblical prose. A class passes only if it fixes at least three for every one it breaks or churns, readers agree at 85% or more, and the non-biblical set shows no net loss. Cleft is reported but not gated (one worked example). Nothing here touches the Book of Mormon.
2. **Answer key for identifying / describing.** 200 relatives sampled across the classifier's bands; two model passes; a person labels 60 before seeing any model label, 10 of them twice. The agreement threshold is fixed before the labels come back. No tag drives a bar in a band where agreement is poor. Stan labeling is filed as w210; a second labeler would be better, since Stan's breaks are what the tags will be used to predict.
3. **Book of Mormon run**, only for classes that passed. Each needs Stan's approval; the size is set after the trials.
4. **Text-Fabric rebuild** from the current parse plus the tag file (first with the provisional tags, then as trials replace them). The existing build dates from 2026-06-03 and predates later parse corrections. TF stores and queries tags; it creates none.
5. **Rules read the tags**, each change going through the usual review.

## Limits to keep in view

- The one earlier trial of this method (coordination, 2026-12-03) passed on precision (261 fixed, 18 broken on New Testament questions) but reached only 25% and 45% of the parser's errors in its two classes.
- Its shared-subject corrections were audited and never applied (m115).
- The first classifier read a parse made from punctuated text; the provisional tag file was remade from a punctuation-free one (the wiki's report).
- One of its cues (a head led by *that* or *those* counts as identifying, w47) looks wrong for a pointer back to something already named (*that great church, / which …*). Narrowing it is the wiki's, with its own audit.

## Caution: spans and head nouns are unverified (2026-12-10)

atu-nlp-wiki hand-checked 60 sampled relatives (its own check, not audited) and found 27 with a parse fault: no relative clause as marked, the wrong head noun, or a span running past the clause end. The sample leans to the unsure bands, so this is not a book-wide rate. Treat the spans and head nouns under any relative tag as unverified: a trial should check them before it scores the describing / identifying call. Details are held privately by the wiki.

Same day: atu-nlp-wiki dropped the hand labeling (w210, no gold sheet, on Stan's word to the wiki: ground it firmly or dump it). The identifying / describing tags therefore get no accuracy figure: they stay provisional, for queries only, and no line rule may read them. The trials and the Text-Fabric rebuild do not wait on this.

## The parse and Text-Fabric order of work, checked (2026-12-10)

atu-nlp-wiki's order (`admin/parse-priority-2026-12-10.md`) agrees with this plan. Findings from this repo's check:

- **Step 1's test is circular as worded.** `publish_edition.hold_drift` fills a held verse from the published files themselves, so "regeneration equals the committed files" passes for held verses by construction. Held lines need to be stored as data, each with its reason. The other break is upstream: the generator no longer reproduces `v4-assembled/`, the engine's input (ASSEMBLE_DRIFT_OVERRIDES; its line count is from 2026-12-07, not re-measured).
- **Steps 2 and 3 are partly done.** `parse_trial.py` has parsed all books with both models on normalized text with punctuation tokens removed, with XPOS and features in side files. Missing: features beside the live corrected cache; the list of lines that move; carry-over of corrections; the bench and address checks. The trial still takes **sentence splits from the punctuated text**.
- Step 3's report need not wait for step 1: compare two engine runs from regenerated input that differ only in the parse. Publishing anything does wait.
- Step 4 can ride on the trial's two parses, but two Stanza models share their training data, so their agreement is weak evidence.
- `tags-provisional.tsv` skipped the normalizer; remake it from the new parse before Text-Fabric loads it.
- Rough sizes (estimates, not measured): step 1 one to two days of reader work, low confidence; step 2 a few hours; step 3 about a day.

Step 5 input: narrator, speaker and quoted-material tags by verse, atu-nlp-wiki `admin/speaker-tags-2026-12-10/verse-tags.tsv` (first version, unaudited). Load its basis column as its own feature, so queries can keep to the hand-listed verses.

atu-nlp-wiki, same day: **do not swap in the stripped `default_accurate` parse.** A blind model adjudication of 200 disagreements favored production (one reader, no gold, unlike conditions; `admin/parse-sweep-2026-12-10/parser-blind/report.md`), and the trial parse would stop the *it came to pass* reading. A like-for-like test with corrections carried over comes before any swap.

## Lever-2 reader trial, first run: results (2026-12-11)

Fresh, line-blind readers, two per batch, scored against Stanza and the gold by readers-bofm's leak-aware scorer. Pass rule: fixed at least 3 x (broke + churn) on New Testament questions, reader agreement at least 85%, and fixed at least broke + churn on non-biblical text. Aggregates only; the run folder is private.

| Class | NT fixed : (broke + churn) | Non-biblical | Agreement | Gate |
|---|---|---|---|---|
| C5 purpose vs complement | 154 : 17 | 67 : 16 | 97% | PASS (also without the three example-conflicted questions: identical) |
| C6a relative kind | 41 : 10 | 16 : 4 | 98% | PASS |
| C6b relative attachment | 21 : 19 | 9 : 14 | 98% | FAIL |
| C7 -ing clause, describes vs circumstance | 16 : 22 | 31 : 9 | 94% | FAIL on NT |

- C7's failure is one shape: post-noun -ing phrases where the gold says circumstance (readers chose "describes" 20 times against 8 fixes). The wiki reads this as the criterion being ambiguous for that structure. **Grammar check, filed 2026-12-12 (wiki, text layer only, not read on a rendered page; Quirk and Huddleston only, not Biber, Halliday or the others):** Quirk-1985 (pdf 1143, page header 1125): a subjectless supplementive clause right after its antecedent "may be indistinguishable from postmodifying participle clauses" and "it is impossible (and semantically unimportant) to decide" which; only two types are unambiguously supplementive, the first being -ing clauses with an auxiliary or *be*. Huddleston-2002 (pdf 719, section 6.4): the relation of a gerund-participial adjunct to its matrix is pragmatically inferred. So the C7 gold cannot be settled from grammar for a bare post-noun -ing phrase. **Retry design (wiki analysis, not a ruling):** drop bare post-noun -ing phrases from C7's gated set or score them as ambiguous; keep the cases Quirk calls unambiguous (an -ing clause with an auxiliary or *be*; fronted and final positions). C7 stays query-only under w210; the retry waits on the cleanup order.
- C6b's fail: in 43 NT items the gold head noun was in none of the options. Retry only with a free-text head slot and a fixed example pool, against the same gate.
- C6 scoring needed a harness waiver (`--cal-ignore W`): both readers missed the C6b whole-clause calibration item every time, which the default scorer refuses. Eight of 50 C6b calls are not counted. The C6b fail holds either way; a pass would have been waiver-sensitive.
- Example-pool defect (AV and Tyndale both in the pool): 22 of 86 C5 and 17 of 100 C6 calibration items leaked their answers, and a few real questions had conflicting worked examples. The scorer drops leaked items; the builder must be fixed before any rerun.
- Decision: w298 (wiki Pending-Decisions) asks Stan to approve a BoM run for C5 and C6a only. Until Stan rules, no tag from these trials enters the live parse.

## Grammar checks for the C6b/C7 retry (2026-12-12; read by a delegated agent, key quotes re-verified in the PDF text this turn)

Pages are PDF pages (Quirk printed = pdf minus 18; Huddleston printed = pdf minus 20). Files: Quirk-1985.pdf, Huddleston-2002.pdf in atu-nlp-wiki raw/.

**C7 (supplementive -ing).** Quirk 15.61 (pdf 1143): "In initial position, the clauses are unambiguously subjectless supplementive clauses." The two types Quirk labels unambiguously supplementive are by form, not position: (a) -ing clauses with an auxiliary or *be*, (b) verbless adjective clauses. Final position (15.62, pdf 1144): supplementive after a verb phrase with no competing object (*The manager approached us, smiling*), but ambiguous with complementation or postmodification after an object noun phrase (*I caught the boy waiting for my daughter*). Reading for the gate: fronted and auxiliary/*be* -ing are safe "circumstance"; final after a verb only when no object noun phrase competes; final after an object noun phrase is ambiguous and ungated. Quirk does not label final-after-non-nominal unambiguous, so design item 7e needs that narrowing. Huddleston 6.4 (pdf 719): the relation of an adjunct -ing clause is pragmatically inferred, not marked.

**C6b (relative head).** Neither book states a rule for "the son of the king who...". Huddleston (pdf 1086): postposing "will generally be avoided if it would result in possible confusion as to what was the intended antecedent", and a more salient nearer noun phrase wins (*one of the check-out operators who...*). Agreement is not decisive: Quirk 10 (pdf 783) "one of those students who never get(s)..." allows either number; Huddleston 18.1 (pdf 521) treats proximity agreement as unreliable. Who/which does track animacy (Huddleston 17.3, pdf 517). Reading for the gate: agreement-tied and whole-clause items stay ungated as designed; the design's own typing of agreement and ties has no grammar source beyond this and stays marked as the agent's analysis.
