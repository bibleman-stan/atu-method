# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`Decision-Log.md`](Decision-Log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m165**)

## Open

### m164 — Re-baseline three validator rises left by the 2026-12-12 undo release (commit e2c16a7)

**Ask:** may readers-bofm re-baseline `validate_frame_predication_merges` (35 to 36), `validate_severed_complement` (26 to 27), both at Alma 46:11, and `validate_rule_29_ud` (14 to 15, 1 Ne 21:5, "to bring")?

**Options:** (a) re-baseline all three after Stan reads the set-diff; (b) re-baseline none and leave the rises as standing deviations; (c) fix the two cuts first (Alma 46:11 frame/main-clause cut, 36 syllables joined, past the bound; 1 Ne 21:5 `to bring` after a finite purpose clause), then re-baseline.

**Recommendation:** (a). Both lenses cleared the verses; the validators flag cuts that were already in live v5 (Alma 46:11's frame cut is a w103 (d) review case under any layout; the 1 Ne 21:5 record is an adjacency proxy) and the undo made them visible without creating them.

**Why:** the release is live and verified; leaving the rises un-baselined keeps the pre-commit gate noisy for later releases.

**Cons:** a re-baseline hides the two cuts from the validators; Alma 46:11 stays a review item either way (keep it on the review list, not only in the baseline).

**Evidence:** readers-bofm private publish-2026-12-11 folder (violation-diff-undo6.md); lens reports in the atu-method session of 2026-12-11/12.
