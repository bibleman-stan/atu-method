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

## Build-side reading (readers-bofm, 2026-12-12; nothing built; only seam_sim.py signatures were grepped first-hand, the rest is its session's knowledge, TF build not re-read)

**Exists, and where:** row 2 (UD advcl/obl/advmod in v0-cache and conllu). Row 3 partly: describe/identify relative calls are kept as v3-adjudication data, not a token feature. Row 5 lives in the engine as hand lists keyed on lemma (w112, w142, w164 bar lists in seam_sim.py): a home, but word lists, not a feature. Row 7: w231 set expressions and w222 repeated openers exist as code, not stored span features. Row 8: speech-frame logic in the engine, open as FORMULA_FRAMES_COUNTED_IN_CEILING. Row 9: lever-2, pool fix done, C5/C6a queued. Row 10: the w208 aside shape exists in the engine, withdrawn from the edition flags, nothing stored per token.

**Conflicts with the build:** none seen. Rows 5 and 7 would replace word and set lists with features: a real migration, not a label.

**Rows added (missing from the wiki's list):**

| # | Category | What it is | Proposed home | Status |
|---|---|---|---|---|
| 13 | Lemma-dependency registry | the engine's lexicons and sets (participant nouns, time nouns, speech verbs) are keyed on lemma, and a lemma correction can silently drop a word out of one; each set should name the lemmas it relies on | a registry file next to each lexicon, checked by a calibration | draft (the lemma audit found two: `commencement`, `people`) |
| 14 | Why a verse is at its published lines | pin, named hold or override, with reason and exit; today scattered across held-lines.json, fold-held.txt, undo-held.txt and the like | one table keyed by verse | draft |
| 15 | Provenance of a token correction | which source fixed a token's parse or lemma (the 354 fold, the lemma table, lever 2, a repair rule); row 11's correction log applied to tokens, not only sentences | plain file keyed by sentence id and token id | draft |
| 16 | Animacy (morphological feats) | the live parse cache holds no feats (Tok has eight fields, the conllu FEATS column is `_`); the relative-word tagger needs animacy for who/which and head nouns. Produced by a parse-layer step, never derived from lemma, deprel or upos; two line-blind readers on different model tiers, disagreement stored as `unk`; audited by planted checks plus a blind sample; attribution LLM (delegated, 2026-12-12) | per-token side file keyed like the lemma-token table; `feats@hash` joins the parse-version tuple; TF 1.0 feature | draft, from the TF design (readers-bofm) |

**Row 12 (rule ID per break): not stored.** `seam_sim.score()` returns (score, rank, why) per candidate seam, and the why list (e.g. JD_PURPOSE) is discarded after the decision. The v5 text carries no per-break data. Moderate to add for engine-chosen breaks (keep the why list through simulate(), write an optional sidecar: verse, offset, rule ID, source layer); post-step breaks (w212b, w218, w222, w225, w231) each need their step to log. Pins, overrides and holds are named already. **Row 11:** no flag exists; the de facto layout log is v6 against v5 plus timestamped snapshots in a private folder; a plain file keyed by sentence id is cheap if started before the first hand correction.

**Plan (readers-bofm's proposal, atu-method accepts):** start rows 11 and 12 as sidecar files after the clean dataset lands; row 12 depends on whether the TF export wants rule IDs per break (to settle at the TF rebuild).

## Wiki confirmation and edits (2026-12-12)

- **Row 13 (lemma-dependency registry):** confirmed. Build hygiene, not theory.
- **Row 14 (why a verse sits at its published lines):** confirmed, with a requirement. Every pin or hold cites the Decision-Log ID that authorizes it and says whether that ruling is Stan's or delegated and unaudited (w58). w250: a ruled change is deployed in full and a hold may not keep it out, so a row with no ID or no exit is a **defect to flag**, not a record to keep. Reason text alone is not enough. Verse keys of pilot places stay out of the public repos: the row set naming verses lives private; only counts are public.
- **Row 15 merged into row 11.** Token-level is the superset of sentence-level. One schema: token or sentence ID, field, before, after, date, batch, and a source-of-correction value with at least three kinds: **human (Stan)**, **agent**, **rule-based fix**. Only human-verified corrections count toward the gold treebank Stan plans (a solo annotator gives consistency, not inter-annotator agreement, and the gold says so wherever it is cited). The log must tell an agent fold from a human check. Plain files, importable by a later annotation tool.
- **Row 12 (rule ID per break): yes, the TF export carries it.** Reasons: it joins each output line to the ruling that produced it (so "N verses change under w288 (c)" is a query); it lets a claim about a rule's reach be reproduced (see `ud-tf-as-harness-2026-12-12.md`); the order-of-operations rerun list becomes a diff of rule IDs between builds. Start as the optional sidecar (deciding rule ID, plus a flag when a pin or hold overrode it); competing candidate rules can wait. Sequenced after the clean dataset.
- **Open:** the wiki asked Stan where category definitions live in the wiki (a concept page for the settled ones); the register will cite wiki names once answered.

## Wiki correction (2026-12-12): read rows 1 and 3 against the S-types

The wiki had not checked the atu-nlp-wiki seam page (seam.md in its wiki folder) before drafting the register, and it already holds most of the "kind" layer: the seam typology **S-a to S-h**, each with a "detected from the parse (UD relation)" column: **S-a** clause-like (advcl, acl, xcomp); **S-b** member (conj); **S-c** non-integrated (appositions, parentheses, afterthoughts: nonrestrictive appos, vocative, interposed disjunct or conjunct); **S-d** fronted (obl, advcl, dislocated, discourse before the main verb); **S-e** regulatory; **S-f** resumption (the clause resuming after an aside); **S-g** retired; **S-h** adjunct phrase. **Use the S-type names as this register's vocabulary.**

- **Row 1 (position):** fronted is S-d; a trailing adverbial clause is S-a; interposed is S-c plus S-f. Only the position words themselves are new (no wiki page uses FAC, TAC, FAP or TAP; "interposed" appears only in seam.md and one source page).
- **Row 3 (supplement kind):** S-c is it. Only the umbrella name is new (Huddleston's "supplement", Ch. 15, for what Scheppers calls non-integrated).
- **Rows 2, 4, 5, 6, 10-12 stand.** The H9 four cells have no wiki match and may be ours.
- **Storage:** if a seam's S-type is already a TF feature or derivable from one, rows 1 and 3 need no new storage. Check this at the TF rebuild (ask readers-bofm whether the S-type is derived or stored today).
- **Wiki edits to seam.md** (position vocabulary, supplement umbrella): only if Stan agrees; no page changed.

## Build answer on the S-type (readers-bofm, 2026-12-12)

The S-type is **derived at run time** in `seam_sim.py` (score() reason text, e.g. "S-a rank 3", "S-f rank 1"; each candidate seam carries its type from the parse) and **not stored** in the edition; the v5 text holds no per-break data. Whether the TF export carries an S-type is unread (assumed not). **Decision (atu-method, delegated):** rows 1 and 3 need no new storage for the parse side (a query over UD plus the seam typology suffices); the S-type of each break is stored as one more field in the rule-ID sidecar (row 12), because that is where the run-time value is available. Sequenced with row 12, after the clean dataset.

## Layer draft from the wiki (2026-12-12; a design for atu-method to adopt, change or reject; not a ruling)

Source: the wiki's draft layer list (`admin/tf-layers-draft.md` in atu-nlp-wiki, read in full this turn). Admission test proposed there, adopted here as the working rule for new rows, **proposed, not ruled**: a layer names the hypothesis or ruling that consumes it; carries a provenance class (hand, witness, silver); a silver layer passes a scored trial against hand labels before anything cites it; carries a license class; has one registered name here.

atu-method reading, by layer (numbers are the wiki's):

| # | Layer | Class | Module | Waits on | atu-method note |
|---|---|---|---|---|---|
| 17 | Line breaks by witness (L1) | witness | private | TF rebuild | Skousen, Parry and Earliest Text lines are local-only: yes/no and counts in anything public, never wording (w280). A feature per witness. Stan's pre-w254 hand lines only as a flagged test case (w257, w262) |
| 18 | Required-phrase tag (L2) | silver, trial first | private | clean dataset | the tag w209 and w220 wait on; the C5/C6/C7 pattern, trial before any citation |
| 19 | Relative-word and clause tagging (L3) | silver, trial first | private | clean dataset | same layer as the relative-word prep (animacy from feats, row 16); not a new row beyond this pointer |
| 20 | KJV-parallel edges (L4) | derived | public | TF rebuild | an edge feature; carries layer 21 |
| 21 | Lexham propositional-outline labels (Keaton 2014) plus Runge frame markers (TP, TM, CE, SP, CP, RR, LD, T; Runge 2010 ch.10) on parallel passages (L5) | hand, licensed | private | Stan's call on raw/ | label names and counts only in any public repo; Stan decides whether the Logos export enters raw/; correction from the wiki 2026-12-12: the clause labels (Cause, Result, Command, Beatitude, Accompaniment and about 90 more) match the Lexham Propositional Outlines Glossary, not Runge; the attribution rests on the names matching, since the export cites no source |
| 22 | Oral reading pauses (L6) | witness | private until aligned | TF rebuild | LibriVox gaps where aligned |
| 23 | Speaker and quotation structure (L7) | silver, trial first | private | clean dataset | overlaps the design's speaker tags; w287 consumes it |
| 24 | Discourse-relation labels, RST-style (L8) | silver, trial first | private | layers 17-21 first | build only if the relation label adds something beyond UD |
| 25 | Section type (L9) | derived | public | TF rebuild | **covariate for tests only, never a criterion or a label for rules (m47: genre is never an ATU criterion)**; the feature's docstring must say so |
| 26 | Purpose vs complement (C5) | candidate parse correction (UD already contrasts ccomp/xcomp with advcl, row 2); reader output is silver | private until audited | clean dataset, then the C5/C6a audit gate | home is the correction log (rows 11/15, source `model reader (silver)`, kept apart from agent fold) plus the UD deprel, not a rival tag; the conflict rule between a reader value and the deprel is decided before anything is stored; consumer ruling to be named (engine JD_PURPOSE is a candidate). See `c5c6a-bom-design-audit-2026-12-12.md` |
| 27 | Clause kind (C6a: relative / complement / free / cleft) | silver, trial first | private | same as 26 | partly in UD (acl:relcl vs ccomp); folds into rows 9 and 19, not a new layer |
| 28 | Span check (ok / faulty:*) | derived from the parse, no gold | public once calibrated | before any C6a run | a parse-fault flag; belongs in the correction log so a faulty span is a recorded defect, not an excluded lane; one function shared by the relative-word tagger and the C6a builder |
| 29 | KJV-parallel flag on a BoM item | derived from row 20 | public | TF rebuild | derive from the parallel edges, never a stored column of its own |

Order of operations (Stan): clean dataset first. Layers 17, 20, 21 and 25 need no parse and can be designed now, but nothing is built before the TF rebuild's ordering gate clears.
