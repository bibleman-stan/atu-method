# Hotspot detector trial on 1 Nephi, anchored on 1 Ne 18:6 (2026-12-13)

Stan asked for a layout-hotspot detector (m186): find places that look too choppy or too long, for further examination, not as verdicts. He set the test: run it over 1 Nephi, see whether it notices 1 Ne 18:6, diagnose the verse, and say whether the fault is in the parse or in the rules. Prototype: `5-machinery/scripts/hotspot_probe.py`, over readers-bofm's Text-Fabric dataset `data/tf/1.0` (= the published layout). Counts and published text only.

## Signals (thresholds from the whole corpus, 95th percentile, fixed before any verse was read)

- LONG: a line's content words, frame marker not counted (corpus p95: over 21).
- SHORT: a line of 3 content words or fewer in a multi-line verse.
- SWING: longest/shortest line ratio (p95: 5.5 or more).
- CROSS: dependency arcs crossing a break, with each conjunct re-attached to the previous one (p95: 3 or more).
- OPEN_END: the opening before the main clause breaks inside, but the main clause does not start a line (the w264 shape, {FW-OPENING-END}). A one-word lead-in (*therefore*, *wherefore*, *yea*) may sit at the line start.

Calibration is in the script, on constructed layouts only, so the trial verse is not an anchor. Joining a verse into one line must flag LONG. Chopping lines must flag SHORT and CROSS. A two-line verse with one crossing arc must flag nothing. Merging a main clause's line into the line before must flag OPEN_END, and that verse's published layout must not.

## How the trial went (honest order)

1. **First pass (LONG, SHORT, CROSS, SWING): 1 Ne 18:6 ranked #7 of 618.** The verses above it were mostly long, hard sentences laid out sensibly (13:34, 13:29, 13:8). CROSS measured hard syntax, not bad breaks. UD's convention of attaching every conjunct to the first one made a list laid out one member per line look like damage; re-attaching conjuncts in a chain fixed that class.
2. **OPEN_END was added after that pass.** It is grounded in canon (w264), not in the verse, but it was written after seeing what the first pass missed. Its other hits were checked for that reason.
3. Its first version false-flagged 1 Ne 18:4 (the w264 anchor itself) and 1 Ne 1:1. There were two class bugs: it measured the clause start from the subject's head word, not the subject phrase, and it did not allow a one-word lead-in at the line start. After the fix, OPEN_END fires on 12 verses in 1 Nephi.
4. **Final: 1 Ne 18:6 ranks #1** (LONG 31, SHORT 3, SWING 10.3, CROSS 6 at the first break, OPEN_END). Read and real: 19:15 (#2) and 18:18 (#5), each with the main clause mid-line after a broken opening. The rest of the top 20 is unread, so precision is not yet measured. Stan's read of the top list is the next step.

## Diagnosis of 1 Ne 18:6

Published (= TF 1.0), five lines, all `mechanical-v1`:

1. *And it came to pass that on the morrow, after we had prepared all things, much fruits*
2. *and meat from the wilderness, and honey in abundance, and provisions according to that which the Lord had commanded us, we did go down into the ship, with all our loading*
3. *and our seeds,*
4. *and whatsoever thing we had brought with us, every one according to his age;*
5. *wherefore, we did all go down into the ship, with our wives and our children.*

What looks wrong:

- **A list pair is split.** Line 1 ends on *much fruits*, and its partner *and meat* opens line 2. The list is "all things" spelled out: *fruits and meat, honey, provisions*.
- **The main clause starts mid-line.** The opening runs to *commanded us,* and the main clause *we did go down into the ship* starts in the middle of a 31-word line 2. The opening breaks inside but not where it ends, which is against {FW-OPENING-END}.
- **The cargo list is cut badly.** *all our loading / and our seeds, / and whatsoever thing …*: the first member ends line 2, a 3-word member stands alone, and *every one according to his age* (which goes with *we did go*, not with the list) rides on the third member's line.

Where the layout comes from:

- **Not pinned. Held.** The verse is on three hold lists (switch gate, UD fold, w102 review), so the published lines are frozen old mechanical output.
- **What the current engine gives** (raw run, both bands): the whole first sentence as one line of about 66 words, sent to review, plus line 5. That is the same class as Moroni 10:32 and Alma 27:4. The engine's "whole frame joins its main clause" guard (FRAME_JOIN, readers-bofm `seam_sim.py` about l.13822) keeps the opening on the main clause's line, so neither the list default nor any seam inside the opening can act. Past the bound, with no seam opened, it goes to review (FW-SIZE-OUTER).

Cause, by bin:

- **Ruled but not live (the main cause).** {FW-OPENING-END} (w264) has no engine code. {FW-LIST-DEFAULT} (w223, w265: a list of three or more breaks when the joined line is past about 10 words and each side has 3 words or more) cannot act inside a joined frame because of the guard. This is the guard-versus-ruling collision already logged for m185, and the w264 measurement queued with readers-bofm covers it. The wiki's 2026-12-13 analysis (a size-conditioned exception inside fronted frames past about 10 words; the frame/main seam is opened by w264's end break) applies. 1 Ne 18:6 is a nominal-list opening, not coordinated predicates, so it widens the measurement. It should be a must-find for that build alongside Moroni 10:32.
- **Parse.** Nothing in the parse causes the layout fault: *much fruits* is an appositive of *all things* and the list members are its conjuncts. One consistency class surfaced: *down* after a motion verb is `ADP compound:prt` 164 times and `ADV advmod` 35 times in TF 1.0; this verse has one of each. It is a lever-2 consistency candidate; which analysis is right is the wiki's call.
- **Missing rule.** None found. The rules exist; they do not reach.

Not proposed: a pin. The fix is the class build, measured and audited, then the holds lift.

## Signal list after the wiki's check (2026-12-13, m186 approved by Stan)

This is the wiki's analysis, from sources read on its pages, not a ruling.
- **Dropped: SWING.** Breen-2011 pp.1554-1555 found balance models explained none of the segmentation effects, so unevenness is not evidence of a wrong break.
- **Regrounded: CROSS becomes BAR-ARC.** It counts only severed arcs the canon bars or awaits: a verb from its required object or complement (FW-BAR-COMP, w218), det, case, aux, and a subject alone (m105), grounded on w254. Breaks between clauses (conj, advcl, parataxis) no longer count.
- **Kept:** LONG, SHORT, OPEN_END, CHANGE.
- **Added:**
  - **WITNESS:** the external witnesses agree at a gap against the engine. It is a detector only, never a weight (w291 (b), FW-PUNCT). Its output stays in the private reviews folder as counts or yes/no flags; no witness wording and no verse list leave it.
  - **PARSE-FLIP:** the punctuated and stripped parses disagree at a seam's deciding relation. This waits for the stripped parse.
  - **CHANGE by WindowDiff** (Pevzner-2002), so a break moved by one word is a small change.
  - **Optional:** a joined seam with large constituents on both sides (Breen-2011's recovery model), as a grounded "missed break" signal.
- **Ranking:** the p95 cut is a fixed-in-advance "unusual" mark, never "wrong". Hits are ranked by combined score, and precision at k is reported on Stan's read and on closed gold-study dev sections, never test sections.

## What the trial says about the detector design

- Detection plus diagnosis needs four inputs: TF (text, parse, lines), the current engine's raw output (what the rules would give unheld), the hold, pin and review lists (why the published line differs), and the canon (which ruling a shape violates). TF alone shows the symptom; the cause needs the other three.
- Each hit should carry its hold status. Held verses are exactly the rollback targets.
- CROSS alone over-flags hard syntax. Its weight stays low; OPEN_END, LONG and SHORT carry the signal.
