# TF 1.1 sidecar design (rule_id, s_type_engine, override_flag): §7.3 audit — 2026-12-12

**Verdict: NOT APPROVED as written; no code.** The design is private (readers-bofm's private reviews folder). The audit was delegated, read-only, with receipts; I have not re-run its line checks. The idea (re-score the final published lines with the engine's own `score()` in a read-only `explain_breaks.py`, no change to `simulate()`) is sound only as a reproduced-score check.

## Required changes (class level)

1. **Specify the explain pass's inputs.** `split_line` recurses top-down, so a break is scored with the span (a,b) of the line that existed when it was cut, not its final neighbours. State (a,b), `tys`, `s`, `i`, band and the `CURRENT_*` globals for each break, and which Verse (input lines or final lines) the pass is built from. Show on a planted case that the rescoring reproduces `split_line`'s own reasons.
2. **A finite score is not "the engine cut here".** `score()` returns a score for any licensed offset. `engine` requires a reproduced reason set AND a reproduced decision (the winning cut). The default is `unexplained`, never `engine`; assert it in calibration.
3. **Fix the precedence.** Post-steps run after holds on held verses; pins run before holds; verses released by m140 take engine lines through every hold; `w174_attach` runs in `simulate` and again at publish. Label per break by diffing lines before and after each stage, not by verse-level membership.
4. **Do not rely on unverified step logs.** The ruled post-steps are subprocesses that write files; no per-break log was found. Either verify each step writes one, or label by line-diff.
5. **Sources.** Pins come from the editorial pins file applied by `apply_pins`; the adjudicated overrides file is the v2-llm source already behind `boundary_source`; a third list holds Stan's overrides. Say which is `pin` and which is `override`, and how `override_flag` relates to `boundary_source` (1.0 already has it).
6. **The hold set is a union of many files**, not one: read from the list actually applied.
7. **Per-verse flag state does not exist as stored data** (W87B, FRAME_JOIN, M119 are toggled per pass and restored). Record which pass won, or accept a real side record keyed by the chosen pass, which touches the engine and needs its own §7.3. Decide before code.
8. **Load the shipped flag environment** before importing the engine; stamp the hash of the edition flags and of `seam_sim.py` into the MANIFEST (that is the "engine's own flag state").
9. **Privacy.** Hold and pin reason text carries Skousen wording (4 hold entries, 3 pin entries); per-verse pin and hold identity exposes Stan's per-verse judgment. Public module: closed-enum hold class, rule ids, and s_type only. Private module: per-verse hold/pin/override identity, reason and ruling text. Planted must-not: no "Skousen", "Parry" or verse key from those lists in any public file.
10. **A real "nothing reads it" test**: a planted must-find in a temp copy, an import and file-read check, names scoped so the unrelated rule-id prefix script does not trip it.
11. **Calibration must-finds from the hard cases**: a W87B-vetoed verse, a FRAME_JOIN synthetic-layout verse, an amen-attached verse, a held verse with a post-step break, an m140-released verse; a mutation check per flag; the count identity (1.0: 24,892 atu over 6,604 verses = 18,288 within-verse boundaries).
12. **Build mechanics**: new `data/tf/1.1` with its own MANIFEST and `tf_calibration` run; 1.0 untouched.
13. **Fix a numeric floor for `unexplained` before looking at the count**, and tell Stan.

The audit also found that the design cites four score call sites where about seventeen consume the reasons, that a second `score` is defined under the W115A flag, and that dozens of module-level why/reason logs exist, none keyed by the winning pass.
