# UD/TF category register (draft)

2026-12-12. Stan, typed to the wiki session (16:16Z): "we should be constantly asking ourselves, as we identify ontological categories, are we creating a place for them in the UD/TF enhanced framework so that we have the epiphany once, reuse often". The wiki drafted the rows below; homes are the wiki's guesses and the TF build has not been read for them. **Status of every row: DRAFT until readers-bofm confirms or corrects against the build.**

**Rule (wiki's proposal, not yet ruled):** every category gets a row at the moment it is identified (name, what it is, home, status). A category with no home is not adopted into a ruling. No action on the build before the clean dataset (folds, lemma release, 334 fold, C5/C6a, TF rebuild).

| # | Category | What it is | Proposed home | Status |
|---|---|---|---|---|
| 1 | Position of an adverbial | fronted / interposed / trailing, by word order against the head | query over UD, no new storage | draft |
| 2 | Form: clause vs phrase | advcl vs obl/advmod | UD already | exists |
| 3 | Supplement kind | parenthetical, appositive, non-restrictive relative, vocative, formula; UD spreads these over parataxis/appos/vocative/discourse/acl:relcl and has no non-restrictive mark | TF feature `supp_kind` plus a non-restrictive flag | draft |
| 4 | Function/relation | reason, circumstance, purpose, attribution, conformity, elaboration | MISC or TF feature; the *according to* sense needs a scored trial like C5/C6 before it counts | draft |
| 5 | Complement vs adjunct (valency) | obligatory PPs, w112; partly in UD for objects and clauses, not for obl | valency feature; C8/w260 is the trial; H10 tests it against H9 | draft |
| 6 | H9 cells | forward need and backward standing-alone, two flags per seam, cell derived | two flags per seam; not built; may be ours (no wiki match) | draft |
| 7 | Containers | formulaic sets, repeated-opener series (w231, w222, w265) | span-level feature | draft |
| 8 | Speech/performative frames, lone *behold* | w57 (d), FORMULA_FRAMES; engine gap open | frame feature | draft |
| 9 | Relative-word tags | lever-2 | C6a trial, in progress | in progress |
| 10 | Candidate-aside flag | from the deletion test | computed, method version recorded | draft |
| 11 | Per-sentence verified flag and correction log | before/after, date, batch, annotator; for Stan's gold-treebank plan; needed from the first hand correction | plain files any annotation tool can import | draft |
| 12 | Rule fired at each line break | rule ID per boundary | unknown whether the engine stores it | to check |

**Asked of readers-bofm (2026-12-12):** which rows already exist in the build or engine, which conflict with it, any category the list misses, and whether row 12 (rule ID per break) is stored. Rows 11 and 12 are the cheapest to start early because later loss cannot be recovered.
