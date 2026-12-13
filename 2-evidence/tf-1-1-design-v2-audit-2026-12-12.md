# TF 1.1 side-record design v2: section 7.3 audit (2026-12-12)

Verdict: **NOT APPROVED as written.** Approve-with-changes once the changes below land in a v3 design. No code, no engine edit, no `data/tf` write until v3 passes. Delegated audit (two parallel lenses, receipts pasted by the auditors; atu-method has not re-run their probes). Design reviewed: readers-bofm's private v2 (not committed here); prior audit of v1: `2-evidence/tf-1-1-sidecar-design-audit-2026-12-12.md`.

## Tactical lens (breaks something?): not approved
- The central claim "every accepted cut is recorded by construction, so engine-made `unlogged` is 0" is false. Breaks are made outside `split_line` (`m107_split`, the split branch of `_w84_apply`, a second aside site in the cut code), moved (`insomuch_mark`, `move_gen_breaks`) or closed (`pair_join`, `remnant_floor`). The design's own measurement file already shows 23 unlogged engine breaks; a corpus probe observed `m107` adding lines on the order of tens.
- Section 9's "exactly one accepted-cut site" is false (two sites). Discarded speculative subtrees exist and were tested only on 240 verses.
- The stage list omits four steps that run in the publish chain (w214, w211, w205, w208); each is flag-conditional, so a hand-written order will drift.
- The trace buffer is underscore-named, so the engine's own snapshot/rollback skips it: trial layouts (`guard_trial`) and the W143 re-simulation can pollute or overwrite it.
- The `SEAM_*` environment check in the publish step refuses any such variable not in the shipped flag set; a trace variable must be named and handled.
- Byte-identity of lines is necessary, not sufficient: the reasons list, module logs, review sets, exit code and stdout can differ. The identity check must run on the dry-run output folder.
- The count identity "labelled breaks = atu boundaries" is tautological. Replace with: the dry-run output hashes to the v5 that 1.0 was built from.
- The 0.1% overall clause contradicts the zero floor for engine-made breaks and `derived` has no floor.
- Privacy: a sixth Skousen-bearing string set exists in the flags file's `holds` (not named by the design); hold class must come from the source file, never reason text; `rule_id` needs a vetted whitelist and a leak test.

## Strategic lens (right design?): approve-with-changes
- Ends are right: `rule_id` and `s_type_engine` per break are what register rows 12 and S-type need first.
- Mechanism heavier than needed: the engine already carries a per-break record with the winning layout (`added`, returned with the chosen pass at every choice point). Enriching that channel avoids a global stack and a second engine mode. Not verified: whether the info it carries holds rule tags today.
- Missing from the claim tuple: parse version; and no assertion that the dry-run layout equals the published v5.
- `rule_id` answers "which rule cut here", not "which rule removed a break here"; joins and vetoes stay `derived`. Say so.
- Collapsing pin, Stan-override and hold classes into one public `override` does not protect per-verse identity (position still shows which verses carry overrides); register row 14 keeps verse identity private.

## Rulings for v3 (atu-method, delegated; Stan may overrule)
1. **Mechanism test first.** Before any engine edit, probe whether enriching `added` supplies `rule_id` and `s_type_engine` for engine cuts (planted must-find and must-not; FRAME_JOIN, W87B-vetoed, aside, amen-attached). If it does, drop the trace stack and the environment variable. If not, document why, and make the trace survive `guard_trial` and the W143 re-run.
2. **Scope narrowed to** `break_source` in {input, engine, derived}, `rule_id`, `s_type_engine`. Stage names, hold classes and `override_flag` move to 1.2 with the row-14 table. Curated (pin, override, hold) breaks are reported as `input`, which is what the published lines are.
3. **Floors, fixed before any count and written to a decision-log row with the count script hash:** engine-made unlogged = 0, no overall 0.1% clause; `derived` reported per step with a ceiling; engine-made set computed independently by diff (final minus input minus derived), not from the trace; precedence for an input break the engine re-cut stated.
4. **Gates:** dry-run output folder equals MANIFEST `v5_hash`, both bands; widened identity check (reasons, logs, review sets, exit code, stdout); must-finds for `m107`, `insomuch_mark`, the aside second site, `M119_HELD`, STAN_OV and the R7 veto.
5. **Stage tracing** (`--trace-stages`) hooks the step loop generically, including w214, w211, w205, w208, conditional steps handled; private only.
6. **Privacy:** the flags-file `holds` added to the private list; `rule_id` whitelist with a leak guard (no Skousen, Parry, verse keys, paths in any public file); a minimum-count rule for any public class.
7. **Sequence** the engine change as its own release-train item, re-run the no-effect gate against current main immediately before merge.
8. **Open for Stan** (register row 14): whether the existence of pins and holds may be public in TF. See m174.
