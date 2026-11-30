# Finding — BoFM reproducibility gate, first real run

**Measured at:** `readers-bofm@726fa3a` — `data/text-files/v2` *(the last commit to touch the deployed text; pin per decision m20)*

**Date:** 2026-11-30. **Instrument:** `5-machinery/scripts/decision_log.py --corpus bofm --regenerate --record` (calibrated: all three poles PASS). **Raw rows:** [`decision-log.jsonl`](decision-log.jsonl), 437 rows, `status: unreviewed`.

## Result

**437 of 6,604 deployed verses (6.6%) are not what the current code produces.** The lines in those verses: 1,422 deployed → 1,467 regenerated, against 16,508 deployed lines corpus-wide.

| Book | Divergent / verses | | Book | Divergent / verses |
|---|---|---|---|---|
| 1 Nephi | 51 / 618 | | Alma | **0** / 1,975 |
| 2 Nephi | 73 / 779 | | Helaman | 48 / 497 |
| Jacob | 21 / 203 | | 3 Nephi | 70 / 785 |
| Enos | 2 / 27 | | 4 Nephi | 2 / 49 |
| Jarom | 2 / 15 | | Mormon | 28 / 227 |
| Omni | 4 / 30 | | Ether | 40 / 433 |
| Words of Mormon | **0** / 18 | | Moroni | 16 / 163 |
| Mosiah | 80 / 785 | | | |

**Direction if regenerated:** 280 verses would split *more*, 152 would split *less* (merge), 5 keep their line count but move a break.

## What it means

1. **The code is deterministic and the environment is sound.** Alma and Words of Mormon — the two books regenerated since 2026-06-03, per the 2026-08-09 migration audit — reproduce **exactly**, on a machine freshly installed 2026-08-16 with newly downloaded stanza models.
2. **The divergence is staleness, not noise.** 436 of 437 divergent verses read the *cached* parse; only 1 is a Skousen-affected verse (the only class re-parsed live, so the only one a stanza-model difference could reach; 4 such verses corpus-wide). The other 13 books were simply never regenerated after later rule changes.
3. **This confirms the August diagnosis and does not resolve it.** The gate says *that* 437 verses differ, not *which side is right*. Regenerating is a deploy: the 152 merge-direction verses sit on the over-merge red line and need the adversarial audit before they ship.

## Unit note

The 2026-08-09 audit reported **789 lines**; this reports **437 verses**. Different units, same phenomenon — not a change.

## Tooling defect found and fixed on the way

`decision_log.py --regenerate` regenerated **in place over the deployed tree** and then set `regen_dir = deployed_dir`, so it compared the corpus with itself (always 0) while overwriting the live text. Calibration passed because none of its poles reach that branch — a calibrated detector with an uncalibrated driver. Fixed 2026-11-30: regeneration now writes to a fresh temp dir through `readers-bofm/5-machinery/scripts/regen_to_dir.py`, which hashes `v2/` before and after.
