# C5/C6a Book of Mormon run: counts and the m169 blind-slice protocol (2026-12-12)

Ruling behind the protocol: w301 (b), Stan, 2026-12-12 (typed in the wiki session): a blind preference test on disagreements is the evidence above silver; a class counts as "reader beats the parse" only if the lower end of a 95% interval on the reader-side win share is above one half, ties and unsure counted against the reader. The extra hand slice of items where readers and parse agree (w301 (c)) was not chosen; deferred until the corrections are applied, not ruled out. Status: silver, provisional, agreement-only. Counts only; no verse keys, no wording. Caption on every table: "same-family readers and auditors show agreement only; plants only, no check on real parse rows." Nothing here enters the live parse. Source of the numbers: readers-bofm's reports to atu-method (not independently re-run by atu-method; the plan hash was recomputed by atu-method at each gate). Rulings: m168 (b) and its full-run size, m169 (a), both Stan, 2026-12-12 (`method-decision-log.md`).

## Counts (pilot + full run, both-differ = both readers agree with each other and differ from the parse)

| Class | Asked | Both-differ | By cell |
|---|---|---|---|
| C5 | 1,374 | 62 | complement-fin 11, complement-inf 19, purpose-fin 5, purpose-inf 27, lanes 0 |
| C6a | 972 | 203 | complement-that 2 of 230, complement-wh 130 of 211, relative-that 59 of 230, relative-wh 6 of 229, span lane 6 of 72 |

Audit pair (claude-opus-5-5, on all both-differ items, 28 calls, 0 outside the set): the pair "agrees" only when both auditors give the same value.

| Cell | Items | Pair agrees with readers | with parse | splits | unsure | third value |
|---|---|---|---|---|---|---|
| C5 complement-fin | 11 | 5 | 6 | 0 | 0 | 0 |
| C5 complement-inf | 19 | 9 | 9 | 1 | 0 | 0 |
| C5 purpose-fin | 5 | 4 | 0 | 0 | 1 | 0 |
| C5 purpose-inf | 27 | 27 | 0 | 0 | 0 | 0 |
| C6a complement-that | 2 | 2 | 0 | 0 | 0 | 0 |
| C6a complement-wh | 130 | 125 | 1 | 0 | 3 | 1 |
| C6a relative-that | 59 | 57 | 0 | 1 | 1 | 0 |
| C6a relative-wh | 6 | 2 | 4 | 0 | 0 | 0 |
| C6a span lane | 6 | 5 | 1 | 0 | 0 | 0 |

What the table shows and no more: in C6a complement-wh the parse label and the readers' reading differ systematically and the audit pair sided with the readers; C5 complement-fin and complement-inf split about evenly between readers and parse (the open cells). This is not a finding that a reader beat the parse; same-family agreement cannot show that (wiki w301).

## Blind-slice protocol (m169 (a); atu-method's proposal for the wiki's w301 position)

Purpose: the only route above silver is a blind human preference test.

1. **Judged pool.** Every both-differ item in a class, whatever the audit said (the audit must not select the slice). C5: 62 items, below the ~100 the wiki asks for, so C5 pooled is reported "not powered" and read per cell only. C6a: a seeded draw of 100 from the 203, proportional by cell with a floor of all 6 relative-wh and all 2 complement-that included, so complement-wh does not drown the rest; per-cell results are reported beside the pooled one.
2. **Control pool.** Items where both readers and the parse agree: 40 per class, seeded, drawn equally across cells (C6a complement-wh has only 46 such items, so it contributes at most 10). They ride in the same stream as the judged items and are scored separately; they test whether the judge favours the reader's side by habit.
3. **Blindness.** Each item shows the sentence and two candidate answers, "A" and "B"; which is the parse's and which the readers' is randomised per item, seeded, and hidden. The item stream is shuffled; items are named by q-id only; the id-to-verse map stays private. The judge applies the grammars' written tests for the class (the relative-'that' evidence notes and the C5 purpose/complement tests), is told no counts, and may answer "tie" or "unsure".
4. **Scoring, fixed before the slice is built.** Per class: wins for the reader side among judged items that are not tie or unsure; ties and unsure count against the reader side. "Evidence that a reader beat the parse" requires the Wilson 95% lower bound of the reader-side win share above 0.5 on at least 100 judged items; below 100 the class is "not powered" and is reported descriptively. The control stream must show the judge picking the reader side on no more than chance (Wilson interval containing 0.5) or the result is void. Fixed reading (atu-method, 2026-12-12, before any answer): a control item has no reader-versus-parse difference, so its second card is a decoy; the result is VOID when the Wilson 95% lower bound of the judge's decoy-side share (non-tie, non-unsure answers) is above 0.5.
5. **Conflicts** with the wiki's a21/a32 rulings go to Stan, not scored.
6. **Privacy.** The slice files stay in readers-bofm's private folder; no verse key or Book of Mormon wording enters a public repo; only counts.
7. **Who judges is Stan's to name (open).**

## Result of the C6a blind slice (Stan judged, 2026-12-12; scored by readers-bofm after in-script calibration; counts only)

Single human judge (Stan), 140 items, 100 judged plus 40 control, scored under the rules fixed before any answer. Same-family readers and auditors show agreement only; plants only, no check on real parse rows.

| Judged cell | Items | Readers' side | Parse's side | Tie / unsure | Reader-side share | Wilson 95% lower |
|---|---|---|---|---|---|---|
| complement-wh | 61 | 57 | 4 | 0 | 93.4% | 84.3% |
| relative-that | 28 | 27 | 1 | 0 | 96.4% | 82.3% |
| relative-wh | 6 | 3 | 3 | 0 | 50.0% | 18.8% |
| complement-that | 2 | 2 | 0 | 0 | 100% | 34.2% |
| span lane | 3 | 3 | 0 | 0 | 100% | 43.8% |
| **All judged** | 100 | 92 | 8 | 0 | 92.0% | 85.0% |

Rule verdict: "evidence" (lower bound above 0.5 on at least 100 answered). Control stream: 40 items, decoy side taken 2, parse side 38 (decoy share 5.0%, Wilson 1.4% to 16.5%): not void. Cells with fewer than about 30 items are descriptive only.

What this supports and what it does not. It supports: on the both-differ C6a items, one judge applying the written tests preferred the readers' reading over the parse in complement-wh and relative-that. It does not support: any claim about the C6a items where readers and parse agree (the large majority of firings); any claim for relative-wh, complement-that or the span lane (too few); any claim about C5 (not judged); a general claim that readers beat the parse. Limits: one judge; the cards' wording was written by the build session from the readers' option definitions, so the instrument is not independent of the readers; the judged pool is selected (both readers agree and differ from the parse). Status stays silver and provisional; nothing enters the live parse. What to do with the result is m171.

## Audit of complement-wh candidates A and B (m173 (a); two lenses, line-blind, key opened only after both reported; counts only)

202 items: 122 real (A 93, B 29) and 80 planted (20 must-find and 20 must-not per sub-class; the hand-built must-nots are flagged constructed in the private key). Lenses: over-merge and atomicity. Same-family caption applies; delegated audit, scoring by atu-method.

| Group | Items | Over-merge accept | Over-merge reject | Atomicity accept | Atomicity reject | Atomicity unsure |
|---|---|---|---|---|---|---|
| A must-find | 20 | 16 | 4 | 4 | 1 | 15 |
| A must-not | 20 | 0 | 8 | 0 | 0 | 20 |
| B must-find | 20 | 20 | 0 | 18 | 0 | 2 |
| B must-not | 20 | 0 | 20 | 0 | 20 | 0 |
| A real | 93 | 91 | 0 | 10 | 27 | 56 |
| B real | 29 | 22 | 7 | 2 | 7 | 20 |

Calibration: no must-not was accepted by either lens (the lenses refuse what they must refuse). B's pair also finds what it must find (20 of 20 and 18 of 20). A's atomicity lens does NOT discriminate: it marked 15 of 20 planted A must-finds and all 20 must-nots unsure on span, because the candidate's clause span includes the matrix predicate for subject free relatives. Its A verdicts therefore carry no weight until the span convention is fixed.

Strict rule (accepted by both lenses): A 10, B 2, both small and driven by the span convention. Over-merge alone: A 91 of 93, B 22 of 29 (B rejects are embedded questions and wrong antecedents). Nothing is applied anywhere. Before any item enters the silver correction log: fix the A span to the wh-clause's own subtree, re-run the atomicity lens on A, and handle B's embedded say/know clauses (two possible clause heads).

## Whole-chain relabel counts for complement-wh A and B (readers-bofm, scratch worktree, counts only; not re-run by atu-method)

Harness calibrated first: no-edit chain equals the live published edition in 6,604 of 6,604 verses; the plant (every ccomp with a relative-word child, 21 of 40 edits surviving) moves 2 verses. B: 9 of 24 edits survive the load-time repairs and the audited-tokens layer; the chain moves 2 verses, each one line fewer. A: 44 of 93 edits survive; the chain (engine run in reach mode, because its own calibration refuses the relabel) moves 1 verse, one line more, and that verse is the engine's own FRAME_JOIN must-find, which is ruled to stay on one line. Generate layer alone: B 0, A 14, plant 0. The edits that do not survive are held by the audited-tokens file (A 49; B 11 plus 4 by a load-time repair), so any real application first needs that layer to change, which reverses an audit-wins ruling on those tokens. Consequence: a live relabel of A is not held by the chain (it splits a ruled must-find) and B is a two-verse change; both stay silver in the correction log under m173 (a). Nothing applied.

## Audit round 2 for complement-wh A and B (span rule fixed; two lenses re-run, line-blind; key opened after both reported; counts only)

Same 202 items, A clause span rebuilt to the wh-clause's own verb dependents, B items carry the embedded flag and the intended head. Delegated audit, scored by atu-method; same-family agreement only.

| Group | Items | Over-merge accept | Over-merge reject | Atomicity accept | Atomicity reject |
|---|---|---|---|---|---|
| A must-find | 20 | 19 | 0 | 19 | 1 |
| A must-not | 20 | 0 | 12 | 0 | 12 |
| B must-find | 20 | 20 | 0 | 19 | 1 |
| B must-not | 20 | 0 | 20 | 0 | 20 |
| A real | 93 | 92 | 0 | 66 | 27 |
| B real | 29 | 23 | 4 | 18 | 7 |

Calibration passes: no must-not was accepted by either lens (the unsure ones are not accepts), and both lenses find what they must find (A 19 of 20 each, B 20 and 19 of 20); the atomicity lens now discriminates on A (round 1 did not). Accepted by both lenses: A 66 of 93, B 18 of 29. Of those survivors, Stan had judged 31 A items and 11 B items: A 30 sided with the readers and 1 with the parse; B 11 with the readers. The one A item Stan sided with the parse on is removed from the survivors (the human judge outranks the lenses), so survivors are A 65 and B 18; 35 A and 7 B survivors are lens-only (no human check). Rejects: embedded and direct questions called relatives, a noun before a candidate free relative, wrong antecedent nouns, span faults. Survivors go to the silver correction log only (m173 (a)); nothing enters the live parse; the live relabel results above stand.
