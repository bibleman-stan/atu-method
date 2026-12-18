---
name: bofm-measurement-lane
description: Who runs what for the Book of Mormon reader (m189). Use before asking readers-bofm to measure, count, sweep, size a reach, run a determinism check, run a gauge pack, or run a lever 2 trial; before exporting a readers-bofm commit with bofm_measure_export.py; or whenever deciding whether a BoFM task belongs to atu-method or readers-bofm. Also before ordering, queueing or bundling BoFM ships, before writing a gates section's Go line, before sending held verses to the lens, and before filing an owed engine class (m207).
---

# The BoFM measurement lane (m189 (a), Stan 2026-12-13)

**The rule in one line:** readers-bofm makes every change to its repo and the site; atu-method runs the read-only measurements and lever 2's trials itself, from an export of a commit readers-bofm names.

**Before you send readers-bofm a request, ask:** does this change anything in its repo or on the site?
- **No** (a reach report, a count, a sweep, a gauge pack, a determinism run, TF 1.1's gates, a lever 2 trial): run it yourself. Ask readers-bofm only to *commit the switch default-off and name the commit*.
- **Yes** (code or data edits, identity chains, ship gates, re-baselines, deploy, applying a corrections file): it is readers-bofm's. Stan's OK for a ship is typed in readers-bofm's own session.

**The procedure, the rules on where results may go, and the export tool's refusals** are in `3-implementation/measurement-lane.md`. Read it before the first export of a session. Key lines it holds:
- export, verify, remove: `py -3 -I 5-machinery/scripts/bofm_measure_export.py export|verify|remove`. Never delete an export with a plain recursive delete; it holds links into readers-bofm.
- never put an export root in a synced folder (Dropbox and the like); the tool refuses, and the 2026-12-13 incident in that document is why.
- run the engine with readers-bofm's `.venv` python, `-B -s -P`, `PYTHONHASHSEED=0`, `PYTHONPATH=<atu-method>`.
- the report names both commits, every flag and seed, and the manifest hash.
- **every lens packet goes through `5-machinery/scripts/lens_packet.py`** (m95, m206; gates sec. 131): `prepare` builds it on bare words, with the two layouts in random order and nothing that says which is live, and writes a shell for each lens to fill in; `verify` runs just before the lenses; `tally` after both; `reconcile` once each earlier gate passage in `history.json` has a disposition; `applies` before acting on the result. Judge the layout you would go back to as well as the live one: if both are rejected, neither ships, and the verse needs a third. The lens never sees an earlier verdict. Before a hold release with no packet, run `gate_history.py` on the verses.
- **when a switch lifts a review hold, the lens reads the whole verse, not just the switch's seam**: bringing a review-held verse under the bound lifts the hold and ships everything else the engine does to it (Alma 7:16 under SEAM_SPEECHFRAME_TREE, 2026-12-14, exposed a base-engine join). The publish diff shows these verses; give every one a whole-verse read.
- **the outer bound is 35 syllables** (FW-SIZE-OUTER; readers-bofm `within_bound`, frame-marker words not counted); "about 25 words" is only a proxy. Never call a line past the bound from its word count (2 Ne 4:10, 2026-12-14: 31 words, 34 syllables, within).
- **a ship's reach of record is a dry-run publish diff, flags on vs off**, not an engine run alone: post-hold publish steps (w218, w222, series_groups, a79) import seam_sim helpers and inherit its switches, so a switch can move verses no engine run shows (Alma 10:17 through w218, 2026-12-14). Run both: the engine run for the lenses, the publish diff for the reach.
- **compare the engine with `data/text-files/v5-pregold`, never `v5-published`** (from readers-bofm 97efe93, 2026-12-14). Stan's frozen gold is laid over v5-published, so a measure read from it scores his lines as engine output (publication (b) tactical lens, H4). v5-published is right only where the question is what the site shows. **v5-pregold is not the raw engine either:** it carries readers-bofm's pins (`data/text-files/v4-editorial/final-pins.json`) and stored holds (`5-machinery/scripts/held-lines.json`) and the ruled publish steps. A claim about what *the engine* does excludes those verses (`gold_challenges.protected_refs`), or reads a measure export's own run (`_runs/base/oral`), which is seam_sim alone. 2026-12-14: "the engine already breaks 1 Ne 1:19" was read off a held verse; seam_sim joins it. atu-method's readers: `bofm_hotspots.py`, `w313_sites.py`, `witness_trend.py` (which reads v5-pregold at every commit that has it), and the private `reach_counts.py`.

Nothing is written to readers-bofm's repo except by readers-bofm (m51).

## Ship order (m207, 2026-12-18; contract `4-process/bofm-release-train.md` §1, §1a, §4)

Check these before writing any gate's **Go:** line or any ship plan to readers-bofm:
0. **Before handing readers-bofm ANY new item that needs a full engine run** (a switch, a parse batch, a calibration re-anchor), list everything else already queued for a full run and bundle the ones whose verses don't overlap into one publish. Say in the hand-off which bundle it joins. Don't queue it alone because it arrived alone (2026-12-18: W300, w299 and the frozen-calibration moves were queued as three separate publishes until Stan asked why).
1. **Bundle what can be bundled.** Lensed items whose verse sets don't overlap go in one publish under an attribution gate: every mover belongs to exactly one list, each list lands at its lensed lines, an unexplained mover stops the bundle, and a failing part drops alone. A publish costs about 2 hours, so never queue lensed, non-overlapping ships one after another. A regeneration stays its own publish.
2. **A parse change regenerates its inputs in the same ship** (regen_gate.py). Its regeneration movers must be the corrected verses. `cleared_vs_shipped.py` fails otherwise.
3. **Fix before review.** Don't send a held verse the lens has rejected back to the lens until a switch for its class moves it.
4. **File every owed class with `reach_verses`** (the count of published or held verses it reaches). Build the largest first, after Stan-flagged classes (m152). `cleared_vs_shipped.py` fails a class filed since 2026-12-18 without the count.
5. **Before calling a rule a habit, grep the release train and the decision log for it.** One-at-a-time was m147 §1, a ruling. atu-method called it a habit on 2026-12-18 without looking.
