# Gold study (w303): build plan and gates for readers-bofm (2026-12-13)

Stan approved w303 in the wiki session on 2026-12-13 ("w303 - approved"; verified in that session's transcript). The wiki reads it as its three recommended options: (1) the loop is approved and the build routes through atu-method to readers-bofm; (2) about one section (chapter) in three is drawn as a held-out test section when it is opened, lined blind, never used to tune the engine; (3) a closed section publishes at once on the reader, marked *hand-lined*. The design is in the wiki's private admin folder (`admin/gold-study/design.md`, with a working prototype on 1 Nephi 1). This note is atu-method's build plan and gate list. Lanes: the evaluation design is the wiki's (w25); the build is readers-bofm's; the plan, the gates and the audits are atu-method's.

## What readers-bofm builds, and the gate on each

**(a) Per-gap rule trace, precomputed into the page's data.** For every verse: the engine's lines, run *unheld and unpinned* (the raw engine output, not the published text), and for every gap a trace: taken or not, the seam types, the score, and the rule IDs and parse relations `why` records.
- **Shares the TF 1.1 hook.** The TF 1.1 engine edit already adds a key at the two take sites. The trace extends the same side record to gaps not taken; it does not add a second mechanism.
- **Gate:** the identity gate as for the TF engine edit. Raw engine output byte-identical with the trace projected out, a fixed seed, a planted decision change that must show, and two lenses on the built code. A new integration shape, so the design gets the §7.3 audit before code.

**(b) Publication layer.** The reader shows a closed gold section's lines with a *hand-lined* mark; unclosed verses show the engine as now.
- **The wall (w292's aim):** gold is never an engine input. The engine is always run and scored unpinned; gold is what it is scored against. In the publish chain gold is the last layer, after every engine and post-engine step, kept in its own versioned file.
- **Pins and holds:** a pre-w254 pin or a hold on a verse retires when that verse's gold closes (w262: such pins are unprotected), in the same commit, listed by count.
- **Gate:** §7.3 design audit (two lenses) before code. Then the built-code gate: parity words identical, only verses of closed sections change, the mark renders, the validator set-diff, Stan's baseline OK in readers-bofm's session, and a live-site check.

**(c) Scorer over the page's exports.** κ on gaps with *unsure* excluded; WindowDiff later; fixes per verse and seconds per verse on dev sections; self-κ on blind retests.
- **Test blinding, enforced in code, not by promise:** test-section scores leave the scorer in aggregate only, and the scorer refuses a per-verse output for a test section. Builders and audit agents never read test exports per verse.
- **Gate:** calibration in the script on constructed exports. Identical marks must give κ = 1, unrelated marks must give κ near 0, *unsure* gaps must not count, and a per-verse request on a test section must be refused.

**(d) Error analysis by cause (parse, rule, annotator)** and the book-wide search for the same parse-and-rule configuration. It waits on the parse cleanup and the TF rebuild, as the wiki's order says. No change from a single verse; every change is a named rule or parse fix through the usual gate.

**(e) Witness panel after commit.** The page stays local. Witness text with restricted terms never goes to a public repo, a published artifact or the page's public data. The 1830 witness comes from a public-domain scan, never the Joseph Smith Papers transcription.

## Pre-fill and calibration rules (wiki, 2026-12-13)

- **Dev sections pre-fill with the raw engine**, unheld and unpinned, not the published text. The approved design measures the engine by fixes per verse; published pre-fill would measure the published layout, pins included (against w292's aim), and anchor Stan toward pre-w254 hand breaks (w257, w262: test cases, not evidence). The published lines go into the post-commit witness panel. The cost is real until the frame-guard and w264 work lands (1 Ne 18:6 pre-fills as one line of about 66 words). If Stan prefers speed over measurement meanwhile, that is his ruling. The current prototype's published pre-fill is practice only.
- **Test sections stay out of all calibration and tuning**, the hotspot detector (m186) and the anchor registry (m185) included, or the held-out score is contaminated. Only closed dev sections calibrate anything.

## Ties to work already in flight

- **Hotspot detector (m186).** Closed *dev* sections are the ground truth the detector's precision is measured on (never test sections); the detector's hits are candidates for the order in which sections are opened.
- **Anchor registry (m185).** A disagreement class that turns into a rule fix gets its gold verses as must-find and must-not anchors.
- **TF 1.1.** The trace in (a) and the TF break key come from the same engine hook.

## Order

(a) and (c) now, after the TF 1.1 engine-edit commit. (b) before the first section closes. (d) after the parse cleanup and TF rebuild. Stan's marking runs meanwhile on the published lines.

## Design audit, 2026-12-13: both lenses NOT APPROVED for (a); (b) and (c) need conditions

readers-bofm's build design (private review folder) went to two parallel lenses. Probes and receipts are in the agents' reports; atu-method checked the load-bearing ones against readers-bofm 5c3222c: split_line returns before scoring when `p == 0` or `depth > 12` (seam_sim l.10231-10232); no script reads a `NO_PINS` / `--no-pins` switch (0 hits in `5-machinery/scripts`); publish_edition refuses when seam_sim's calibrations fail (l.432-434).

**What fails in (a), the trace.** Measured on 1 Nephi + Jacob, with a wrapper whose layouts match a seeded engine run on all 1,642 verse-bands:
- Settling each gap to the record at its final line's span mislabels 2,604 of 8,030 candidate gaps: 1,734 were never scored (the early return above) and 870 only at a wider span. These are the gaps the page would call a "new class".
- Only 1,121 of 4,064 final breaks carry a key. 2,936 are input breaks the engine never decides (each input line is laid out on its own); 7 come from m107_split after split_line; overrides.json enters at the generator, outside the trace.
- Alternative and counterfactual layouts write records after the real one: FRAME_JOIN off/on, R7INF twice, M119 hold re-runs, the W17X settle, and main()'s later review simulate() calls. 207 gaps hold conflicting records; 1 Ne 8:25 is laid out by the run whose records are overwritten.
- So the "shares the TF 1.1 hook" line above is too small. The trace needs a record at every split_line exit (including "span needs no split"), records tagged by layout branch with only the returned branch kept, input-pass and input-guard verdicts recorded, and generator breaks labelled as such.

**"Raw engine" is not raw.** Pins and holds live in many places, not one switch: final-pins.json read by six post-engine steps, final pins plus stan-overrides by three more, step hold lists (234 entries), and engine literals (STAN_OV for 8 verses, DASH_HELD 9, PAIR_HELD 3, M119_HELD 18). The scored run needs one shared off-switch read by every step, not edits scattered over nine files. Per the wiki's answer, verse-named exemptions are off in the scored run except where a ruling names the verse as a class anchor (m159), and a second, diagnostic score is reported with holds on ({FW-GOLD}).

**Gold must not reach calibration.** seam_sim's v5 calibrations (11 sites) exempt only pinned or ruled-step verses (`_hand_set`, l.20984). Once gold is in v5, a gold verse the engine does not reproduce fails seam_sim and blocks every publish, and gold becomes an engine gate input, test sections included. 84 scripts read v5. Fix: freeze those calibrations to a pre-gold copy (the calib_freeze_published precedent) and exclude gold verses; the ruled-cases check needs a stated order against gold.

**Conditions for (b) and (c).** The wall validator scans the repo root and the validators folder too, catches v5 readers on the calibration side, and carries its own must-find / must-not. Test-section exports live in their own subfolder that agents skip; no reveal and no tier-1 feedback in a test chapter until the whole chapter is committed; the commit must predate the chapter's opening (wiki). gold.json is append-only with reasons; the loader refuses unknown split labels. Gaps map on publish_edition's word tokens, since a dash break sits inside a whitespace token. Holds retire by a skip, not by deleting entries. The κ calibration bar is set from its standard error.

**w305, ruled (c) by Stan in the wiki session, 2026-12-13** (verified in that session's transcript, typed 17:18Z): "...let's aggregate data and we can always make changes thusly later". w254 stands; the "awaits more" breaks are aggregated. Reading it as (c) is the wiki's. What it adds to the build:
- **Scoring.** At a gold break Stan marked "awaits more", with nothing between the awaited part and what supplies it, the engine is scored against w254's join. The difference goes in its own column, "reading-voice breaks", and is not counted as an engine error.
- **Chapter-end review** (the wiki's implementation, not Stan's words). Before a chapter freezes, the page lists each such break with "keep break / join". A "join" is a revision with the reason "chapter-end review (w305)". It is never asked per verse. In test chapters it comes only after every verse is committed. The filter uses the parse: a line whose next line is set off under w254/w264/w215 (an aside, a *yea* phrase, a participle between subject and resumed clause) is not listed. The prototype has no such filter and lists 21 lines on 1 Nephi 1 where the real set is 8.
- **Aggregate, per site:** the class (fronted frame with type and length; subject to verb; verb to *that* clause), Stan's break, his completeness mark, his review answer, and the witnesses. Witness fields stay in the local, private output only. The question goes back to Stan after about three more chapters (the wiki's trigger).

**Next.** readers-bofm revises (a) and re-submits; (b) and (c) are re-audited with the conditions in. Nothing is built before that.

**Pre-fill stage, checked 2026-12-13.** The prototype pre-filled from `v4-assembled`, which is the engine's *input*, not its output. It has 192 lines in 1 Nephi ending "came to pass"; the raw engine (seeded run at readers-bofm 5c3222c, oral band; 449f6ad changed 0 of 115 output files) and v5 both have 0. So Stan's κ of 0.62 was measured against a pre-join stage. Every human break the wiki listed for 1 Nephi 1 as an engine miss is already made by the raw engine: the frame-formula joins, 1:7 and 1:8 (trailing participle), 1:15 and 1:16 (*for*), 1:8 (*even*), and the 1:1 set-off breaks. The raw engine still differs from Stan in 1 Ne 1 at 1:4 (no break before the parenthesis), 1:18 (no break around the *yea* phrase: w264, not built), 1:19 (no break inside the subject series: m40 check first) and 1:14 g65. It also adds a break that v5 does not have: 1:5, after the interposed *as he went forth*. The dev pre-fill must come from the scored run's output, and κ is re-measured against it.

**First clean-up batch from 1 Nephi 1** (Stan's instruction in the wiki session, 2026-12-13, verified: "if i'm consistently doing things that also seem to converge w/rules, etc. let's not wait unnecessarily to start making fixes and clean-ups"). Against the raw engine, Stan vs engine κ is 0.72 over 882 gaps (the wiki's measure). These are cases where Stan's gold, a ruled rule and v5 agree and the raw engine differs. Each is treated as a class, with a reach report and the two lenses; no new ruling is needed.
- w215 (l.306): an absolute clause in an opening takes its own line. 1:4, before the parenthesis.
- w254: direct speech starts its own line. 1:14, after *such as:*. This is an input break (v4-assembled) that the engine keeps; the engine never decides it.
- w87 (b) (l.138): a describing relative that ends its clause leans to break. 1:2, 1:16, 1:20 are joined by the engine. The cause is to be found first: the size weights or the relative tagging.
- w263 (l.457): 1:16 *prophesied / and spake*. The engine takes it as S-b, "member with its own dependent", plus a67. Whether a shared relative object counts as "a word written only once" is the wiki's reading to give.
- w242 on w306's terms: 1:15 and 1:19 *because of the things* are must-finds for its build.
- Diagnosis only: 1:4 *repent, / or the great city* is an input break the engine keeps. Stan and v5 join it. Find out which generator rule put it there before anyone calls the class.
- Not clean-ups: 1:19 inside a two-member subject series (FW-RBAR-SUBJ, l.153, bars it; aggregated as "inside a subject series of two", evidence on m40), and 1:5 (an m105 resumption on a short line; a weight to fit on dev gold).

**w304 ruled (1)(a) and (2)(a)** by Stan in the wiki session, 2026-12-13 (17:20Z; verified as typed by Stan: "both of those are approved; it seems wise to see if i'm being consistent"):
- (1)(a): a test chapter is scored once, when it closes, against the engine at that commit, with the commit recorded. Publication is gated on that record. After the score the chapter is ordinary data. "Test sections stay out of all calibration" above, and the same rule for m185 and m186, now read "never before its one score".
- (2)(a): retest verses, about 1 in 10, stay off the reader until their blind retest is done, and the engine's line shows meanwhile. The publication layer needs a retest hold list. It skips per verse, like the gold-closed skip, and it is not an engine input.
- The wiki records these conditions in the row as adopted (not Stan's words): the engine commit predates the chapter's opening; version comparisons are paired over several of the newest test chapters; no reveal or feedback until the whole chapter is committed; no agent reads unscored test marks.
