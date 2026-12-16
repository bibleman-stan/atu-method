# Gold study (w303): build plan and gates for readers-bofm (2026-12-13)

Stan approved w303 in the wiki session on 2026-12-13 ("w303 - approved"; verified in that session's transcript). The wiki reads it as its three recommended options: (1) the loop is approved and the build routes through atu-method to readers-bofm; (2) about one section (chapter) in three is drawn as a held-out test section when it is opened, lined blind, never used to tune the engine; (3) a closed section publishes at once on the reader, marked *hand-lined*. The design is in the wiki's private admin folder (`admin/gold-study/design.md`, with a working prototype on 1 Nephi 1). This note is atu-method's build plan and gate list. Lanes: the evaluation design is the wiki's (w25); the build is readers-bofm's; the plan, the gates and the audits are atu-method's.

## What readers-bofm builds, and the gate on each

**(a) Per-gap rule trace, precomputed into the page's data.** *Staged by m198 (a), Stan 2026-12-14:* (a1) first on readers-bofm's step-provenance record, labelled "provisional: engine literals on", with every protected verse and seam marked and kept out of the headline numbers, and pre-fill from a protected verse flagged as not raw; (a2) the raw, unheld and unpinned trace below once a shared off-switch exists. For every verse: the engine's lines, run *unheld and unpinned* (the raw engine output, not the published text), and for every gap a trace: taken or not, the seam types, the score, and the rule IDs and parse relations `why` records.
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

**2026-12-14: (b) is overdue.** Stan froze 1 Ne 1 (dev, v1) and 1 Ne 2 (test, v1), and nothing publishes gold yet. (b) is now at the head of readers-bofm's list, behind only a82's dry run. Its steps:
1. readers-bofm re-submits the design with the conditions below built in;
2. two lenses audit it;
3. readers-bofm builds it, and atu-method measures its reach;
4. it ships on Stan's typed OK.

Under w303 (3)(a) and w317 (a), a dev chapter publishes as frozen once (b) exists. A test chapter publishes only after its one score (w304 (1)(a)). A retest verse shows the engine's line until its blind retest (w304 (2)(a)).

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

## Back end: one record, written by the page, read by every session (Stan, 2026-12-14)

Stan's direction (atu-method session, 2026-12-14): "we need a way to wire up the gold-study data in a way you all can draw upon it, track changes, etc. on the back-end and have the changes reflect dynamically for me as the user via the html interface on the front-end". It follows his question to the wiki the same evening, which asked what the page lacks "to move it from prototype to legitimate input", and his complaint that his feedback lives "scatter-shot thru various claude chat jsonl records". Design (atu-method's; the §7.3 design audit runs before code):

1. **Two kinds of file in the private gold-study folder, one writer each.**
   - Stan's marks: the page is the only writer. It writes the state file it already writes, plus its dated daily copy.
   - The back end: sessions are the only writers. They write `backend/` files, and the page only reads them. No session ever writes the state file, so the page and a session can never overwrite each other.
2. **Back-end files.** Each is keyed by verse and carries the commit or session that produced it:
   - *earlier word*, collected from three sources: Stan's typed chat messages that name the verse (harvested from the session records, his words only: 42 typed messages naming 38 verses in the current records, out of 2,416 typed messages. A pasted block is kept as a pointer, never as his word; 186 more verses are named only inside pasted blocks. The first count, "58 messages naming 279 verses", wrongly included 12 relayed subagent reports and the pasted text; the tactical lens caught it); decision-log rows that name the verse; and the pins, holds and overrides on it, with their reasons.
   - *engine*: the engine's lines from the latest measured run, with the commit.
   - *replies*: what a session did with Stan's verse note (the class it went to, the reach, the status).
   - *manifest*: a version and hash per file. The page re-reads the back end when the manifest changes, checking when the tab gains focus and once a minute. Nothing reloads mid-mark.
   - *Labels* (the wiki, 2026-12-14). Earlier word carries one of three labels, never merged:
     - "your words": a chat message or row that quotes Stan naming the verse. The quoted string must appear in his typed messages; the harvest is the check.
     - "ruled class (ID)": a Stan ruling whose row names the verse only as an example. It is the rule his gold checks, not his reading of the verse.
     - "delegated (Claude's)": a delegated ruling (w75, w58). Never Stan's word.
     A sibling's question about a verse (the w217 places, for example) goes with the replies.
3. **Blinding.** The rules are w304's, applied to the back end. A verse's earlier word, replies and witnesses show only after that verse is committed, in dev and test alike. In a test chapter they show only after the whole chapter is committed. Earlier word is a witness under w314 (1), so it comes after the blind commit, as design.md's step 3 has it: "Your marks lock first. Then the witnesses appear". The engine pre-fill is not a precedent for showing it earlier. The pre-fill is what fixes per verse measure. Stan's earlier word is what the gold re-grounds (w262), and showing it first would inflate the you-vs-you retest agreement (w26). Engine lines pre-fill dev chapters only. No session reads a test chapter's marks before its one score.
4. **Change tracking.** A snapshot step copies the state file and `backend/` into a local git repository that is not synced and is never pushed. It commits with a summary: verses committed, revised and frozen since the last snapshot. Every session runs it before reading the gold, so the history of Stan's readings is that repository's log. The daily copies stay as a second net. **Freeze:** freezing a chapter also writes a fixed per-chapter file (the wiki's proposal). That file is the binding artifact. The snapshot tags the freeze and records the file's checksum in the log, and the freeze is never rewritten; a later change is a new version.
5. **One place to read.** A ledger generated at each snapshot, private: per chapter, the split, binding or not (w314: only frozen sections bind), and per committed dev verse his lines, reason, note, unsure and awaits marks, earlier word, and replies. Test chapters show counts until scored. The page gets the same view.
6. **What makes it legitimate input.** A frozen dev section is Stan's ruling on its verses (w314), and sessions act on it as a class through the usual gate, never one verse at a time. An unfrozen section is evidence only. Chat feedback on a verse that has no gold yet stays in the earlier-word file until Stan lines the verse.

**Design audit, strategic lens (2026-12-14): approved with conditions.** The folder with File System Access is the right store. A local server adds a daily start step for nothing that a scheduled snapshot can't give. A hosted store is rejected, because witness text must stay local (design.md, "Privacy"). Conditions:
- **Sealed test marks.** The snapshot repository must not expose unscored test marks (w304: "no agent reads unscored test marks"). `git log -p` on a full state file would print them. Unscored test chapters go into a sealed file that agents skip and no summary or diff prints, and the commit summary gives counts only.
- **Snapshot schedule.** The snapshot also runs on a schedule, because sessions alone leave gaps on quiet days. It runs under a lock, and the repository lives outside Dropbox.
- **Engine fixed per chapter.** The page records the engine commit when a chapter is opened and pre-fills that whole chapter from it. That keeps fixes per verse to one engine version and makes w304's "the engine commit predates the chapter's opening" checkable.
- **Binding wording.** "Stan's ruling on its verses" in point 6 means: the verse's published line changes through publication gate (b), and pins retire only through that gate (m192), never through the Freeze button. A rule changes only on several instances. Where gold breaks a ruled rule, the case is flagged to the wiki, and the gold does not override the rule (w314 (2)). A test chapter binds after its one score (w304 (1)(a)), a dev chapter when frozen.
- **Ledger and engine comparison.** The ledger compares against the raw engine where its output exists, not the published text (l.26), and carries a w314 (2) flag column.
- **Harvest gaps.** The harvest also matches quoted text against the corpus words, which catches rulings that quote a line with no reference, such as w221's. It maps ID-only rulings through their rows, takes references from the preceding assistant turn and tags them "context", and covers the archived sessions. It moves into atu-method's scripts folder, and its output goes to the private folder only.
- **Session wiring.** One line per repo's orientation names the ledger as the first place to read Stan's verse judgments.
- **Order.** First build: snapshot, ledger, harvest, session wiring. Later: the engine file (after readers-bofm's trace redesign and the single pin-and-hold off-switch), the gold.json export (after gate (b)'s re-audit), replies, and the page's back-end reading (a wiki page change).

**Design audit, tactical lens (2026-12-14): approved with conditions.** The page can read `backend/` through the folder handle it already holds; `fetch()` of a file URL is blocked, so it must use the handle. Before code:
1. **Harvest.** Reject relayed subagent reports (`<agent-message`), and read references only from typed text (done; must-not calibration added).
2. **Auto-reconnect.** It writes the browser's copy to disk without the newer-work check (prototype l.281-282), and every save overwrites the daily copy, so that copy is no second net. Route auto-reconnect through the same compare, and write a dated copy only once per hour.
3. **Two tabs.** A stale tab's save overwrites a newer commit. Hold a one-tab lock, and re-read the file on focus before writing.
4. **Per-writer files.** No shared manifest. Each writing repo has its own file, each with its own version (`engine-<commit>.json` from readers-bofm; earlier-word and `replies-<repo>.json` from atu-method). Writes go through a temporary file and a replace. Engine files are kept per commit and never overwritten.
5. **Partial reads.** Data is written before its version stamp. On a mismatch or a read error, the page keeps its old copy and tries again.
6. **Engine commit per chapter.** The page records the engine commit when it draws a chapter's split, and pre-fill reads only that commit.
7. **Score file.** "Scored" has a record behind it. readers-bofm's scorer writes `backend/scores/<chapter>/<w304 commit>-holds-on.json` (commit and aggregate only), and every reader shows a test chapter's marks only when that file exists and meets every w304 term. *(2026-12-14: the flat `scores/<chapter>.json` name this item first gave is no longer read. Nothing wrote it, and it checked fewer terms than readers-bofm's gold_source.scored, publication design r4, S4. One test for both is `gold_snapshot.scored`.)* The ledger carries a calibration: a planted test mark must not appear without one, and a flat file must not unseal.

During the build:
- **Snapshot summaries** come from parsed JSON (counts only for test chapters), and hand-run git in that repository is banned by its header.
- **Earlier word** holds back Stan's chat about a test chapter, dated after the chapter's first open, until its score.
- **Binding marks** come only from the frozen copy in `S.sections`. A later revision shows as not binding, and records still mid-revision are skipped.
- **Every reader** runs the snapshot first and refuses to run if it fails.
- **The snapshot** picks up set-aside and conflicted copies and warns.
- **Saves.** A failed save retries and warns on close. A lost folder permission shows as "back end not loaded", never as an empty back end.
- **Prototype controls.** The clock-skip control and the `?split=` override come out before the page counts as input.
- **Paths.** Scripts refuse output paths outside the private gold-study folder, and the snapshot repository has no remote.

**Built, 2026-12-14 (atu-method).** Three scripts in `5-machinery/scripts/`, each calibrated in the script, each refusing to run if its calibration fails:
- `gold_snapshot.py --gold <private gold folder> --history <local history folder>` takes a lock and seals unscored test chapters into an untracked `sealed/`, with counts only in the commit message. It copies `backend/` except witnesses, commits only on a change, and refuses a history folder inside Dropbox, inside any repository, or with a remote. First snapshot: 1 dev chapter open (20 committed verses); the test chapter is sealed.
- `gold_earlier_word.py --gold <private gold folder> <session JSONLs>` writes `backend/earlier-atu-method.json` in the page's format (wiki 47029bf: {writer, version, data: {ref: [{kind, text, src}]}}; pasted pointers under a field the page does not read): 214 verses, 38 of them with Stan's typed words; pasted blocks are pointers. Unscored test chapters are left out. It refuses an output folder inside a repository.
- `gold_ledger.py --gold … --history … --data <page data folder>` runs the snapshot first and writes the private ledger file (in the private gold folder): the chapter table, then per committed verse the lines, reason, note, unsure and awaits marks, the difference from the published lines, and the earlier word.

**Session wiring is a skill, not a CLAUDE.md line.** Stan, in the wiki session on 2026-12-14: "putting stuff in claude.md is almost always the least effective optin … if you're just piling up stuff there, it prob does nothing and needs a hook, skill or guard or sthg". So atu-method's wiring is the repo skill `gold-study`. The scripts read their folder locations from a machine-local config file in no repository, so they run with no arguments and no private path enters a tracked file.

**Rulings of 2026-12-14.** Stan typed "w317 - a; w316 - a" in the wiki session (03:19:50Z, verified in its record; rows at wiki 49431f7).
- **w316 (a):** dev chapters are lined now, on the published lines. Fill is recorded per chapter and per verse, and fixes per verse are recomputed later against the raw engine.
- **w317 (a):** frozen gold stands on the reader until a line is reopened by one of four conditions: his blind retest disagrees; the line breaks a ruled rule (w314 (2)), shown with the witnesses; a later class ruling fitted from aggregated gold covers it; or a misreading. A reopened line goes back to him as a question in a replies file, and changes only when he freezes again. Gold never rewrites a rule and is never an engine input.

**Scorer (c), the wiki's evaluation design (49431f7).**
- The one score runs at the freeze ("closes" in w304 (1)(a)).
- Headline: the engine against Stan's blind marks. Beside it, labeled: the engine against the frozen marks.
- Engine version: the last commit before the chapter's opening (15da9d2 for the first test chapter).
- "Awaits more" gaps, until the "nothing between" filter exists, give three labeled κ:
  - (i) excluded and counted: the provisional headline;
  - (ii) scored as Stan's breaks;
  - (iii) scored against w254's join (over-applied).
- The run is the holds-on diagnostic, labeled "provisional: engine literals on". Recomputing the same commit with holds off, once the single off-switch exists, is not a second score.

**Roadmap: Stan's consistency check** (the wiki's evaluation design, 2026-12-13, at his request: "the engine CAN also start to measure and prompt me when it comes to my own potential lack of consistency, right? this is one reason i want to hold on to the humility that my "gold" can be overturned"). This is design.md tier 3's "cause: you" branch.
- Gaps that the parse and the rules treat as one configuration, which he lined two ways in frozen dev gold, go to him as ONE question about the class, in the replies file. They never go to him verse by verse.
- Line length is held fixed, because size may rightly differ (w37).
- The question is asked only after several instances on each side, and for test chapters only after their score.
- His answer becomes a class ruling, which reopens the other side's lines under w317 (a) condition 3.
- It waits on the parse cleanup and the rule trace, like the rest of (d).

Not yet built:
- the scheduled snapshot (waits on Stan's OK);
- corpus matching of quoted lines, ID-ruling mapping, and archive sessions in the harvest;
- the three-label split of decision rows;
- the freeze file;
- the page's back-end reading (the wiki's).

Lanes: the page and its blinding are the wiki's (w25); it installs page changes. atu-method builds the back-end scripts (harvest, snapshot, ledger) and keeps them. readers-bofm supplies the engine file from its measured runs. Engine items (a) to (c) above are unchanged.

**w304 ruled (1)(a) and (2)(a)** by Stan in the wiki session, 2026-12-13 (17:20Z; verified as typed by Stan: "both of those are approved; it seems wise to see if i'm being consistent"):
- (1)(a): a test chapter is scored once, when it closes, against the engine at that commit, with the commit recorded. Publication is gated on that record. After the score the chapter is ordinary data. "Test sections stay out of all calibration" above, and the same rule for m185 and m186, now read "never before its one score".
- (2)(a): retest verses, about 1 in 10, stay off the reader until their blind retest is done, and the engine's line shows meanwhile. The publication layer needs a retest hold list. It skips per verse, like the gold-closed skip, and it is not an engine input.
- The wiki records these conditions in the row as adopted (not Stan's words): the engine commit predates the chapter's opening; version comparisons are paired over several of the newest test chapters; no reveal or feedback until the whole chapter is committed; no agent reads unscored test marks.

**Breaches of "no agent reads unscored test marks"** (recorded here; no marks are quoted):
- 2026-12-16, Mosiah 5 (test, frozen v1, not yet scored). readers-bofm's session printed the chapter's state entry to read its freeze metadata. Its key filter missed the marks, which are kept under "verses", so it saw gap positions for about the first five verses. No words or lines were printed, and nothing was written or committed. The score is unaffected: it compares the frozen marks with the engine at 2fce716, a commit before the chapter opened (2026-12-16T02:08:38Z). Mosiah 5 is not used by that session as calibration or evidence, the same as a frozen chapter. Fix: readers-bofm's script now prints key names only. Check for every agent spec and script near the gold state: filter the state file by an allow-list of keys, never a deny-list.
