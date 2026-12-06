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
