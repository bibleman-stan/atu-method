# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`Decision-Log.md`](Decision-Log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m166**)

## Open

### m165 — Re-baseline three validator rises left by the w212b round-6 release (built, blocked at the pre-commit gate)

**Ask:** may readers-bofm re-baseline `validate_ep_01_according_to_ud` (37 to 40), `validate_frame_predication_merges` (36 to 37) and `validate_severed_complement` (27 to 28, both at Alma 55:26) so the audited w212b round-6 release (49 verses, byte-matching the audited candidate) can be committed?

**Options:** (a) re-baseline all three; (b) none, release stays unshipped; (c) fix first.

**Recommendation:** (a). All six new ep_01 sites are audited joins (2 Ne 29:11 and Jacob 1:9 are the 19-syllable sites the validator itself tags ambiguous; 3 Ne 1:20, Alma 30:50, Jacob 5:14, Moroni 1:4 are in the audited reach and were joined by the step). The Alma 55:26 pair is the step's own expected join ("when he had fortified the city Gid, according to his desires,"). Same shape as m164.

**Why:** a build needs it (the release is blocked); no layout question for Stan is opened by it.

**Cons:** a re-baseline hides the rises from the validators; the four cleared ep_01 records are not yet listed.

**Evidence:** readers-bofm private w212-replacement-2026-12-11 folder (violation-diff-w212b-r6-reversed-vs-HEAD.md, precommit-refusal-w212b-r6.txt).
