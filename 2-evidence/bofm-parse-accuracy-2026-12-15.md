# BoFM parse: first accuracy score and parse-class state (2026-12-15)

atu-method, at Stan's request ("are there any other measures you can be taking in tandem to improve the UD or TF", then "dispatch agents and get on it"). Working files are private (session scratchpad); this note keeps the results.

## 1. Accuracy of the live parse (readers-bofm `data/parses/v0-cache`)

**Sample.**
- 40 sentences (seed 20261215) from 1 Ne 1, 3, 5 and 6, Ether 1 and Mosiah 2, stratified by length: 13 short, 13 mid, 14 long.
- 956 non-punctuation tokens were hand-adjudicated against the UD v2 English guidelines.
- Verses awaiting Stan's blind retest were excluded and are not named anywhere.

**Adjudicator calibration.** 27/30 on audited tokens (`audited-tokens.json`), exactly the 90% bar. This is not independent evidence: the adjudicator and the audit are the same model (Claude Opus 5.5; atu-method 4bf7760, readers-bofm f280ef7).

**Scores, v2, after the wiki's review (atu-nlp-wiki, 2026-12-15).** The headline uses the blind calls, made before seeing either parse. Audited arcs are excluded, because the audit is folded into the parse and would credit it with its own answers. Brackets are Wilson 95% intervals.

| Parse / subset | UAS | LAS | Model family |
|---|---|---|---|
| v0-cache, audited arcs excluded | 846/864 = 97.9% [96.7–98.7] | 838/864 = 97.0% [95.6–97.9] | Stanza (EWT-trained); 4 arcs carry Claude edits |
| v0-cache, arcs with no Claude edit | 842/860 = 97.9% | 834/860 = 97.0% | Stanza only (the independent part) |
| llm-direct, same arcs | 760/848 = 89.6% [87.4–91.5] | 737/848 = 86.9% [84.5–89.0] | Claude Sonnet, the adjudicator's family, so the correlation flatters it |
| **Seam arcs, v0-cache** | 72/76 = 94.7% [87.2–97.9] | 72/76 = 94.7% [87.2–97.9] | |
| Seam arcs, llm-direct | 67/75 = 89.3% [80.3–94.5] | 63/75 = 84.0% [74.1–90.6] | |

**What counts as a seam arc.** advcl, acl, acl:relcl, ccomp, xcomp, parataxis, conj between predicates, and the subject after a fronted clause. The selector is calibrated in-script (6 must-find, 4 must-not). Overall scores are carried by case and det (189 of v0's 864 arcs, all right), so the seam figure is the one that bears on lines.

**Clustered intervals (the wiki's second review).** Errors cluster by sentence, so whole sentences are resampled (B = 10,000, seed 20261215; point estimates asserted equal to the table above).
- v0 LAS 97.0%, sentence bootstrap [94.8–98.8].
- v0 seam LAS 72/76, bootstrap [88.2–98.9], across 28 sentences with seam arcs. On the clause-level arcs, v0's error rate could be as high as about 12%.
- llm-direct LAS [82.8–90.4]; seam [73.1–93.5].

**Update, 1 Ne 8 scored and added (same day).** 91 departures: 5 confirmed parse errors, 5/91 = 5.5% [Wilson 2.4–12.2]; 3 of them bear on the seam [1.1–9.2]. The unflagged miss sample (15 of 46) has 0 errors at the gap [0–20.4]. Two of the seam-bearing errors (1 Ne 1:6, 1 Ne 8:9) are one class: a clause after *it came to pass* without *that* parsed parataxis>came instead of ccomp>pass. atu-method first called it the only parse class with gold-evidenced line effect. **Measured, that is wrong:** readers-bofm built it (b553222, BOFM-R-PASS) and 59 of 64 sites re-hang, but the dry publish diff moves 0 verses, and 0 of the 5 sites in gold chapters move. "Bears on the seam" in the sorter means the parse label at the gap changes, not that the engine's line does. Folded as a UD-only correction. So none of the confirmed parse errors among Stan's departures has yet been shown to move a line.

**How much of Stan's departures the parse explains.** Of 69 departures, the UD adjudication confirmed 4 parse errors, all among the 33 flagged suspects; the other 29 are parse fine. That is 4/69 = 5.8% [Wilson 2.3–14.0]. 2/69 bear on the seam's label [0.8–10.0]. A seeded sample of 15 of the 36 unflagged departures found 0 parse errors [0–20.4], so up to about 7 more could hide there. The upper bound on parse-caused departures is then about 11 of 69 (about 16%).

**Secondary figures.** On calls revised after seeing v0, v0 scores 99.2 / 98.6 overall and 72/72 on seam arcs. The gap from the blind figures measures possible anchoring. The sample is 40 sentences and errors cluster (6 of v0's 26 blind misses are in 1 Ne 3:18), so the intervals understate the uncertainty.

**llm-direct's main fault.** It makes the copula the head ("X was the son of Y": *was* root, *son* xcomp). That is 38 of its 103 attachment errors.

**Errors in v0, by class:**
- *when* opening an adverbial clause is labelled advmod. UD English gives it as SCONJ, mark (en/pos/SCONJ.html, a page still marked UD v1; moderate confidence).
- Directional *up/down* with motion verbs is labelled inconsistently: sometimes compound:prt (1 Ne 4:2 "go up", 1 Ne 4:4, 1 Ne 3:23 "went up"), sometimes advmod (1 Ne 3:16 "go down"). UD English: compound:prt "excludes literal/directional uses of prepositions/particles, such as *up*, *down*, *in*, *out*", which "would typically become an ADV with the relation advmod" (en/dep/compound-prt.html). The advmod readings are right; the compound:prt ones are the errors.
- *It came to pass* + *there came* without *that* is parsed parataxis>came in 39 places and ccomp>pass in 25 (1 Ne 1:6). It should be ccomp>pass, the frame's displaced content (u/dep/expl.html; en/dep/parataxis.html), as readers-bofm's lever 2 review already ruled at Alma 51:13.
- *it must needs be that he flee* (1 Ne 3:18): *needs* is made the root. It should be *be* root, *needs* advmod, *flee* csubj, *it* expl.
- An embedded wh-question read as parataxis (1 Ne 3:11, "who of us should go in"): it should be ccomp. Moderate confidence.
- 25 audited corrections differ from `v0-cache/*.json` across the book (Ether 13, Alma 7, Mosiah 3, Mormon 2). Their docstring says `bofm_generate` applies them at load. Not yet confirmed by running the loader.

## 2. Parse-repair classes on the ledger

**Already fixed in the live parse.** Each detector was calibrated: it finds the class on the 2026-11-30 cache (readers-bofm 1214e48) and finds 0 in v0-cache at 3cd3237. atu-method re-probed two of them itself: *if it so be* 37/37 and *Lord God* 114/114 now correct.

| Class | Defects on the 11-30 cache | Live |
|---|---|---|
| WHERE_RELATIVE_MISPARSE | 24 | 0 |
| PARSE_IF_IT_SO_BE | 37 | 0 |
| PARSE_LORD_GOD_HEAD | 68 | 0 |
| PARSE_TO_BATTLE_NOUN | 59 | 0 |
| PARSE_DOUBT_IN_THE_LEAST | 1 | 0 |
| lemma table | 10,339 tokens | 4 tokens |
| *it* in *it came to pass* as subject | 125 | 0 |
| *ye/thou* as object | 184 | 0 |

These are closed in `bofm-cleared-switches.json`.

**Where their line effects sit.** They sit in held-lines.json's 375 "UD fold" verses, not in any parse repair. Today's gold witness (HOLD_LIFT_QUEUE) found the holds siding with Stan's gold more often than the engine, so those verses lift verse by verse under the two lenses.

**Open, ranked by published breaks a repair would move** (about 8 seeded spot-reads per class for precision):

| Class | Breaks it would move | Precision | Route |
|---|---|---|---|
| PARSE_IT_CLEFT | estimated about 5; **measured 0** (readers-bofm d44d253: 14 clefts relabelled, all already inside one line; folded as a UD-only fix) | 5/8 | relabel |
| PARSE_SENTENCE_FUSION | about 5–7 | 7/8 | re-segmentation |
| PARSE_QUOTE_SENTENCE_SPLIT | about 2–3 | 8/8 | lever 2 |
| two subjects on one verb | about 2–3 | — | — |
| everything else | 0–2 each | — | — |

PARSE_VERSE_END_SPLITS (496 verse ends) needs a trial with a moved-line list before any count.

## 3. What this says

- The point estimates favor the engine's rules and the held verses over parse repair (the wiki's wording, kept because the intervals allow the parse a minority share). The parse is not the main bottleneck. It is about 97% right overall (LAS, blind, audited arcs excluded) and about 95% on the clause-level arcs that decide lines, and most of the documented parse classes are already folded.
- Stan's gold departures sort the same way. Of 69, the sorter's UD check found 4 parse errors and 2 that bear on a seam (`gold_departures.py`, private output). The rest are rules and judgment.
- The remaining gains are in the engine's rules and in the held verses, not in UD.
