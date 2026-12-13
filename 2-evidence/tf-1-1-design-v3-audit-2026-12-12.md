# TF 1.1 side-record design v3: §7.3 audit, 2026-12-12

**Verdict: NOT APPROVED.** Two independent read-only lenses (risk/privacy; completeness/atomicity) each returned NOT APPROVED with receipts (file:line pasted by the agents; I have not re-run their probes). Both agree the engine edit itself is small and sound. Both find the labelling measures one object (the engine's dry-run layout) and labels another (the published v5). The design document itself is private (readers-bofm's private reviews folder); this note carries counts and file:line only.

## What both lenses accept
- A fourth element on `info` (the third element of a piece, never the piece: eight unpackers expect a 3-tuple piece) changes no decision, return shape or published line. Consumers index `info` (seam_sim `i[0..2]`, a trace script `inf[0..2]`) or unpack the row as a 2-tuple; none is length-sensitive on `info`.
- The second construction site is the aside close at seam_sim l.10323 (not a `split_line` call); the two "unread" sites in the design (l.10314, l.11847) are `score()` calls.
- `s_type_engine` needs no engine edit (it sits in `why[0]`), but it is multi-valued (a set; W143 trims it inside `score`): about 7% (oral) and 9% (silent) of rows name more than one S-type. The design needs a precedence or a multi-value rule.

## Blockers (both lenses)
1. **Wrong layer.** Probe compared engine output with `added` rows; the build labels v5, which comes after pins (408), 12 hold sources (about 2,100 verses), 15 ruled publish steps, and overrides. Final v5 has 6,985 breaks not in the input against 5,557 engine-made in the probe: at least about 1,400 final breaks (about 20%) do not come from the engine's output. Roughly a third of the corpus is curated.
2. **No-effect gate is blind.** `v5_hash` equality cannot see an engine change inside a held, pinned or overridden verse; silent has no published layout at all. The gate must compare raw seam_sim output (before holds) byte for byte, with a double baseline run to prove determinism, and a planted perturbation inside a held verse as a must-find. Oral full gate is a publish dry-run; silent gate is a baseline-run identity.
3. **Change #2 (out2 rebuild) is unnecessary** (the reader-side offset reconcile already drops closed rows) and would change `summary.json` and the stdout line for 12 oral and 48 silent verses, failing the design's own widened identity check. Delete it.
4. **"Curated breaks report as `input`" has no mechanism and is false for held lines** (held and pinned are post-engine). A pinned or held break that coincides with an engine row offset would be labelled `engine`; no listed must-not catches it.
5. **Residual 21/18 is probably a unit artifact.** The probe used whitespace-token offsets; the engine cuts inside a dash token (80 verses have a different token stream in v5 versus input, all with a dash). Stack-leader split is upstream (input); the `w84` branch is dead in the shipped build (`W84_PARTS`); `m107_split` (oral only) is the one real unrowed cut path. The first build gate named the wrong suspects.
6. **The zero floor was silently replaced.** "`engine` with no row = 0 by construction" is a tautology; the real quantity moved to a 0.5% `unmapped` ceiling set after seeing the counts, which `m107_split` alone exceeds (29 oral verses against a ceiling of about 28; silent margin about 1).
7. **Leak test cannot fail on the real channel.** A string/verse-key test is vacuous for a public TF (it carries every verse key); the channel is the per-verse mix of labels (a long verse with no `engine` label is a tell). Needs a membership-inference test with planted must-find/must-not and a minimum class size.

## Conditions for v4 (all before re-audit)
1. Re-measure on the object labelled: input / dry-run layout with rows / final v5, in the engine's alnum offsets; table of v5 breaks by class (input, engine-with-row, in-layout-no-row, post-engine: pins, holds, ruled steps).
2. State the label algorithm per class in order, with the curated policy rule and its source-of-truth lists taken from publish_edition's own functions; a planted must-not for a pinned verse whose break coincides with a dry-run row.
3. Fix the offset unit; a must-find per dash-split verse; re-derive the residual; name `m107_split` as the known unrowed path (its global `M107_LOG` is never rolled back and fed by discarded trial layouts: state a rollback rule or do not use it).
4. Replace the tautological zero with a measured quantity per cause, ceilings set before counting, recorded with the count-script hash.
5. A break-level ledger per cause that sums to rows minus engine-made (65 oral, 35 silent).
6. `s_type_engine` multi-type rule, taken from the value `score` used.
7. Gate for silent (baseline before/after) and oral (full publish dry-run); state run cost (1 to 2.5 hours of engine time) and a realistic build estimate (two to four days, not one).
8. Correct the "not verified" list (the two `split_line` cites, the third `added` consumer, the aside second tuple, the 15-step count: the publish steps are 15 copy-pasted blocks, not a loop, so a generic stage hook is a refactor).
9. Enter the new decisions (curated-label policy, `unmapped`/`derived` ceilings, `rule_id` deferral) in `method-pending-decisions.md`; only the curated-label policy is opened here (m176).

## Opened
**m176** (curated-break label) in `method-pending-decisions.md`. Both lenses flag it: the public label for breaks in held, pinned or overridden verses.
