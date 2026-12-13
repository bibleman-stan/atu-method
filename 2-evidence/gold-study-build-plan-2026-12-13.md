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
