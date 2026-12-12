# Does the parser depend on printed punctuation? Two measurements (2026-12-12)

Evidence for the wiki and Stan; not a rule change. FW-PUNCT stands unamended. Scoring spec is the wiki's lane reading (gold parse agreement, not line outcomes). Figures are readers-bofm's, aggregates only; items and verse keys stay in the private folder (gold is licensed). Not re-run by atu-method.

## 1. BoM sample: dependence only (1-in-16 verses, 422 of 6,604)

Punctuation dropped (variant A) changes 8.4% of tokens (upos, deprel or head) in 341 of 422 verses, about the size of all folded corrections together (control vs live 9.0%). Outside the holds the engine moves 28% of verses on A against 14% for a plain re-parse. This shows dependence, never which parse is right: lines scored against Skousen or the published lines share the printed marks. The engine cannot yet run on a re-numbered parse; offset re-key first, full corpus after the builds.

Ledger match (readers-bofm read the entries in bofm-cleared-switches.json; relayed, not re-read by atu-method): B is the stripped parse PARSE_ON_PUNCTUATED_TEXT asks for. Neither A nor B tests PARSE_VERSE_END_SPLITS (every verse end is a forced parser sentence boundary; proposal: join across ; : -- before parsing). That needs a variant C (join a verse to the next when it ends in ; : --; 496 of 6,604 verses end without . ? !: 260 ;, 150 -, 84 :, 1 comma, 1 on a letter; parse the run; map tokens back by offset). Not built; low priority.

## 2. Gold set: does dropping punctuation lower agreement with gold?

Gold: the m109 set (PPCHE, all three parts; the wiki's "PPCEME" is the EModE part) plus the NT gold. Same Stanza as m109. Forms: printed; A = punctuation dropped, the gold's own sentence splits kept (the fair variant); B = two-sentence run-on, first sentence scored (deviation: corpus ids carry no verse number, so B is not one sentence per verse; PPCEME B rests on 404 units). Scored subset: NT 1,500 sentences; PPCEME non-biblical 750 each of e1, e2, e3. LAS is comparative only (gold clause-type labels are converter approximations). Calibration in-script: planted head change, planted punctuation-dependent attachment and head on a punctuation token each score exactly 1 error; identical re-read and drop-and-renumber score 0.

UAS, printed / A / B:

| class | NT | PPCEME |
|---|---|---|
| all | 83.6 / 81.5 / 80.3 | 75.4 / 73.3 / 68.6 |
| relative | 60.5 / 55.9 / 55.7 | 48.9 / 49.9 / 39.2 |
| complement | 69.7 / 69.1 / 65.9 | 64.7 / 63.5 / 58.9 |
| advcl | 62.7 / 64.4 / 61.6 | 45.7 / 42.8 / 36.2 |
| conj/cc | 79.0 / 76.5 / 74.9 | 68.2 / 64.6 / 60.3 |
| for | 72.0 / 64.9 / 65.0 | 74.5 / 69.8 / 69.5 |
| that | 87.7 / 85.5 / 83.4 | 75.3 / 72.0 / 65.2 |
| behold | 57.1 / 46.4 / 50.0 (28 tokens) | 25.0 / 12.5 / - (8 tokens) |

Reading rule (fixed in advance, judged on A): overall lower than printed in both (-2.1 UAS) and in every period, so punctuation carries information the grammar uses. Lower in both NT and PPCEME: complement, conj/cc, for, that (behold direction only). Relative: lower in NT (-4.6), equal or higher in PPCEME (+1.0; e2 +1.1), within pair noise. advcl: higher in NT (+1.7), lower in PPCEME (-2.9), labels approximate. Paired counts overall PPCEME 2,523 vs 1,219: not noise; small classes not reliable.

Caveat on every use of this result (wiki lane reading, 2026-12-12): Stanza was trained on punctuated text, so a drop under A can be the parser meeting out-of-distribution input, not proof that the marks carry grammar the text lacks; this design cannot separate the two. A parser trained or fine-tuned on punctuation-free text would (not urgent; behind C5/C6a and the w212b build). Use of the result: the punctuation-free parse is not the safer input and does not become the default or enter the live parse; it stays a sensitivity check, where a rule whose sites change between printed and A is a rule whose outcome rides on the marks, to be reported beside the rule. Wiki reading of the FW-PUNCT symptom claim: marks track real grammar in the gold for the four classes, unsettled for relatives and advcl, not testable on the BoM; kept out of any ruling until Stan asks.

Reading: on this gold set the data does not support "punctuation is not the harm" for complement, conj/cc, for and that. It does not settle the BoM question (different register; the gold's sentence splits were made with punctuation in view). No conclusion enters the rules; the theory question is the wiki's.
