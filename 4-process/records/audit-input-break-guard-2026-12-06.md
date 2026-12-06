# §7.3 design audit: readers-bofm's input-break guard (f349c7f), 2026-12-06

Design: `readers-bofm/2-evidence/input-break-guard-design-2026-12-05.md`. Predecessor: SEAM_REWEIGH_JD, which failed its gate on 2026-12-05 (no displacement veto). Two lenses ran in parallel, each with receipts, and edited no repo files.

## Verdict

- **SUBJ (m105, a subject alone at a line's end): PASS-WITH-CHANGES.** It may be built once the changes below are in the note.
- **TRAIL_BARE: blocked** until w53's slot test runs before it (B1).
- **TRAIL_DEP: FAIL.** It leaves this note. It reads w130 as allowing a phrase that carries a relative clause, while readers-bofm's own SEAM_W130 code refuses such phrases (`_w130_phrase`). Which reading is right is a scope question for atu-nlp-wiki.

## Blocking

1. **V2 as worded can never fire** (tactical). The span holds only the input break being judged, so the check can never see anything else. The prototype checked every engine-made break inside the span (`input_break_guard_scan.py` l.224), and V2 must say that.
2. **GUARD_FORBID and V3's fixpoint are dead** (tactical). Re-splits land only on candidates (`split_line` l.5103), and a join leaves the candidate list unchanged (`Verse.__init__` builds it from the sentences). Both detectors need "no candidate here", so neither can fire where a re-split lands. V3 must become the prototype's in-window bar test, and the fixtures must be frozen.
3. **TRAIL never applies w53's slot test** (strategic). {FW-KEEP-SCOPE} excludes "S-c non-integration (FW-SEAM-SC: w53's *even*-afterthought …)" from w130. {FW-SEAM-SC} adds: "Where the list cannot place the slot, the case goes to v3/v4 (m41)". `extra_seams` reports an unplaceable slot as no candidate, so TRAIL would join cases the canon sends to review. Ether 2:13 *brethren forth / even to that great sea*: *forth* fills the direction slot, and Skousen breaks there. It becomes a review fixture, not a must-find.
4. **A TRAIL forbid would turn a join-default into a bar** (strategic). If TRAIL survives, its forbid holds only below 35 syllables and is labelled a join-default (w65; {FW-SIZE-OUTER}).

## Should-fix

- Rerun every count on the twelve-switch release base: the scan used 58 flags, and the working tree has 70.
- Name `switch-gate-held.txt` among the holds. Ship each tag through `switch_gate_hold` with its own release list built on the gated release build.
- Snapshot and restore `OUTER_REVIEW` around every trial (`split_line` l.5154 leaks rows into `review-held.txt`). V0 reads a frozen pre-guard review list.
- Put the pass where the spec says (after `w99_join`) and rerun V1–V5. The V1 fixture (2 Ne 16:11) only arises with the prototype's raw join.
- Replace the must-nots that cannot fail (Hel 14:21, Mosiah 18:10, Mosiah 2:26, Ether 2:9, Ether 2:13: each sits at a candidate or a protected verse).
- Delete the a63 exclusion: m123 narrowed it, and it contradicts the 2 Ne 24:18 must-find.
- Add an in-code assert that each detector runs only where the break is not a candidate. Add bar must-nots (Mosiah 27:31, 1 Ne 19:1).
- Replace the "one parser sentence" stand-in with a structural check: no two independent clauses that the input kept apart may share a line ({FW-CALIB}; {FW-PUNCT}).
- One tag per canon bar, not per verse shape: FW-BAR-NP, FW-BAR-CORREL, FW-BAR-COMP (a fronted object included), and FW-TEST-FWD for *said / I*.
- Restate the counts after the exclusions: TRAIL_BARE has 23 actionable sites, not 25. Code V4b's S-a exemption, with Hel 9:36 as a must-not.
- Show Skousen beside each must-find. He breaks at SUBJ's Ether 2:12: a divergence under a ruled bar, recorded, not a miss.

## The design's six questions

1. **w130 as m88's join-default.** Within its own scope only, which excludes w53 sites. Two questions go to atu-nlp-wiki: (a) does a phrase carrying a relative clause "predicate nothing" under w130? (b) does a direction particle fill w53's slot?
2. **The two *even* shapes.**
   - RESTATE (*into the borders …, / even into the city*): settled by w53. It is a licensed S-c that the candidate list misses, so the fix is to the list.
   - RANGE (the second half of a *from … to*): goes to atu-nlp-wiki. Published lines are held meanwhile.
3. **Bars at input breaks.** No bar is used as a trigger until it is calibrated at input breaks. One tag per canon bar. The postposed subject *even a hundredth part* goes to review. The 1,076 bar-flagged input breaks are filed as one ledger class.
4. **1 Ne 7:12 and 1 Ne 6:6 go to OUTER_BOUND_WORD_PROXY.** Hand counts: 33 and 35 syllables, within the 35-syllable bound.
5. ***yea*-led lines with no seam.** Fix the candidate list first ({FW-SEAM-SE}). Where a1's conditions fail, a calibrated a1 tag may join. "Never a join" overstates it.
6. **A vetoed join** keeps the published lines and goes to review (m41; {FW-SIZE-OUTER}).

## Revision 2 re-audit (readers-bofm e18df85), 2026-12-06

Both lenses ran in parallel, with receipts, and edited no repo files. The tactical lens re-ran `input_break_guard_scan2.py` on HEAD 15ba9dd: every prototype verdict was identical to the rev2 TSV, and every count reproduced (v5 has 18,830 breaks, one more than the note, from the 15ba9dd release).

### Verdict

- **SUBJ: cleared to build.** All nine sites are canon-correct, and none touches a Stan line (`overrides.json`, `final-pins.json`, `stan-overrides.json`) or an ANCHORS_SPLIT key.
- **TRAIL_BARE: still blocked,** on new blockers N1 and N3 below. The first audit's B1 (w53's slot test runs first) is closed as written.
- **TRAIL_DEP: removed from the note** (closed).
- **No tag ships** through `switch_gate_hold.py` until T1 is fixed.

### Blocking

- **T1 (tactical, blocks shipping).** `switch_gate_hold.py` l.43 rewrites `switch-gate-held.txt` with only the current run's held verses (588 entries today). A per-tag run, as §5 specifies, would drop the twelve-switch release's holds and publish those verses unreleased. The script must take the union with the existing list, and its calibration must check that the earlier held set survives a run. The same applies to any further switch release, including the two branches gated today.
- **N1 (strategic, blocks TRAIL_BARE).** a2 is in force: `Rulings.md:61` reads "Approved: even is an amplifier like yea". The engine registers *even* as a §2.2 marker (`bofm_decisions.py:34`). {FW-SEAM-SC} keeps a2 out of w53's reach: "w53 adds no §2.2 marker, and readers-bofm's a2 (*even* is an amplifier like *yea*) is untouched." {FW-KEEP-SCOPE} excludes "D5 (a registry marker)" from w130. Three of the four joins (Alma 27:27, Alma 44:12, Moroni 9:10) remove breaks that a2 may license, and the note never mentions a2. The scope question goes to atu-nlp-wiki: does a2 reach an *even* that focuses a phrase filling an empty w53 slot? Alternatively, the note may apply to *even* the test it already applies to *yea*: join only where a1's conditions fail.
- **N3 (strategic + tactical, default #6).** The slot test is uncalibrated:
  - Its "filled" branch has no corpus hit and no fixture.
  - The Ether 2:13 and 2:7 fixtures return `E-PP-DEP` before the slot test runs, so they pass on `tag_of is None` and cannot fail.
  - Fix: calibrate on Mosiah 18:9 (w53's anchor, filled) and one known empty case, in-script. Relabel Ether 2:13 and 2:7 "held: particle question with the wiki (w147)", not "S-c".

### Should-fix

- **N2 (strategic).** Mosiah 15:7, TRAIL_BARE's only must-find, is an adjective-complement case: *subject* is ADJ and *death* is its `obl`. {FW-BAR-ADJCOMP} governs, at any length. Exclude an `obl` whose head is an adjective from TRAIL_BARE, and refile the verse under the adjective-complement tag (INPUT_BREAK_BARS_UNCALIBRATED).
- **V6 under-fires** (tactical N2). At 1 Ne 4:35, "which I spake. / Now Zoram was the name" passes as a pure join. Map each token to its independent clause through its head chain, or keep the parser-sentence test as a floor. Make the site a must-not.
- **Re-entrancy** (tactical N3). A pass inside `_simulate_inner` that calls `simulate()` recurses. Specify a guard-off flag during trials. Also, `simulate` resets `PAIR_SCORE_LIVE` in a `finally`.
- **Asserts and fixtures** (tactical N4, N5):
  - Put the no-candidate assert inside `subj_cut` and `even_class`; the present one cannot fail. Plant a call at a candidate to prove it fires.
  - Replace 1 Ne 19:1, which is protected by the switch gate.
  - Use Hel 4:7 for RANGE (Hel 8:16 is `E-PP-DEP`).
  - Assert in `calibrate()`: the Hel 9:36 must-not, the V1–V6 fixtures and ANCHORS_SPLIT.
- **V3 is calibrated only on a false veto** (both lenses). Its one fire is SEAM_G4 at Alma 20:23, an uncleared switch whose own calibration never runs in the trial, and the Alma 20:23 row joins a speech frame no tag would make. Drop G4 from V3, or run G4's calibration and add a true V3 must-find. V4 and V5 need fixtures (V5 by planting).
- **Filler scope** (strategic N4). The scan counts only `obl` phrases as slot fillers. {FW-SEAM-SC} looks "in the *even*-phrase's own clause and the clauses it is embedded in". State the scope, and send any site with a slot-bearing adverbial clause in an embedding clause to review (Moroni 9:10).
- **RANGE keys on punctuation** (strategic N5). It uses `[^,;:]` after *from*. Detect a *from*-phrase sibling from the tree ({FW-PUNCT}).
- **Skousen** (strategic S5). The §5 reach report must list him beside every changed line ({FW-WITNESS}). The three breaks of his at SUBJ sites (Ether 2:12, Alma 42:27, 3 Ne 18:25) are counter-evidence on m105 for the gold pilot, not divergences under a source-grounded bar.
- **Low** (tactical N7–N9):
  - Snapshot the report logs, which take rows from vetoed trials (`SPLIT_DROPS`, `DO_AS_REVIEW`, `PART_REVIEW_LIST`, `W99_JOINED`).
  - §3 should say whether the guard judges input lines or published lines.
  - Name the file the v3/v4 queue writes to.
