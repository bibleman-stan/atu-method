# The engine without its masks — first measure (2026-12-12)

**Source:** readers-bofm, relayed to atu-method; counts only; saved privately by readers-bofm with the script calibrated in-script (live against live gives 0 differing; a planted change is found). Not re-run by atu-method. Measured on readers-bofm main 9cec395, after the 334 fold release (sw.js v525). No verse moved and v5 is untouched. This is a measurement, not a layout proposal.

## What was measured

`publish_edition --dry-run --no-holds` on the clean parse: every hold list off, pins and ruled post-steps applied. The question: where does the engine's layout, with all holds lifted, differ from the published v5?

| Run | Verses | Differ from live v5 |
|---|---|---|
| Full dry run, holds off, pins and post-steps on | 6,604 | 1,675 |
| of which covered by a hold | | 1,592 |
| covered by a hold plus an override | | 83 |
| covered by nothing, or an override alone | | 0 |
| Bare engine (shipped flags, no pins, holds or post-steps) | | 2,278 |
| bare, by cover: hold / pin / hold plus override / pin plus override / override only / none | | 1,615 / 369 / 83 / 21 / 9 / 181 |

The 181 uncovered in the bare run are what the ruled post-steps change (w174 Amen, w218, w212b, w240 and others), since the full run shows none uncovered.

## Reading

- **No hidden gap:** every verse where the rules disagree with the published layout sits under a hold. Nothing is silently different.
- **The size of the gap:** about a quarter of the corpus (1,675 of 6,604 verses) is published at lines the rules would not produce on their own. That is the number the holds are masking, and the number a clean rule set has to close or justify, hold by hold. It is a surface count and includes small differences.
- **Ruled cases under holds off:** two fail, both on held verses: Alma 50:39 (the w130 join) and 1 Ne 22:17 (Stan's reading, a break). With holds in place, 0 fail. These two are the engine contradicting a ruling when unmasked (ledger `RAW_ENGINE_BREAKS_TWO_RULED_CASES`).
- 2 Ne 33:7 un-held (w102 engine-review hold): the same two lines as published, so that hold changes nothing today.

## What it is for

First measure of the engine without its masks, taken before the TF rebuild (order of operations, Stan: clean dataset first, then measures). Holds are the work queue: each hold lifted needs the two-lens read and a stated exit; the 1,675 is the upper bound of that queue, not a plan to lift them.
