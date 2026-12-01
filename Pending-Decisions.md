# Pending Decisions — atu-method

Open decisions only — each one **Stan's to make**. Each carries the ask, the options,
a recommendation, why, and its cons (per
`memories/operational/feedback_always_recommend_in_options.md`). If this file has no
entries, nothing is waiting on you. Decisions already made are in
[`Decision-Log.md`](Decision-Log.md).

**Every decision has a permanent ID — `m1`, `m2`, `m3` …** (`m` for atu-**m**ethod;
`readers-bofm` uses `a`, so two repos never both have an "a1").
- **To close one, say so by ID:** *"close m11: new core"*.
- **When closed, it leaves this file** and is entered in the log under the same ID.
- **An entry already answered by a decision Stan has made is OVERTAKEN: Claude verifies that against the files, closes it, and logs it as overtaken — it is not left open with a "recommend close".** (Stan, readers-bofm 2026-11-30: *"if entries are overtaken, remove them"*; and here: *"if it is moot, it is moot"*.)
- **No decision hides** (Stan, 2026-12-01, for every repo: *"no decisions hide; everything is documented/metnioned in pending decisions until they're closed"*). **This file is the ONLY home of a question waiting on Stan.** **A proposal is a decision in draft** (Stan, 2026-12-01: *"proposals are really just decisions as well, right, so there should be no proposals floating out there w/o an entry in pending decisions; that ensures there's a single point of entry/exit on the human's decisions"*): every `4-process/proposal-*.md` names its ID on a `**Decision:**` line; the ID is entered here when the proposal is written and leaves for the Decision-Log when ruled. Any further question a proposal raises gets its own ID here in the same commit. **A theory question — grounding, what counts as evidence, how success is measured — is not queued here: it is ruled in atu-nlp-wiki (w-IDs), and this file carries only how atu-method implements and rolls it out (m51).** `5-machinery/scripts/health_ci.py` fails any proposal whose ID is in neither file. (`4-process/records/` holds superseded proposals as history and is out of scope.) Work already decided but waiting on an audit or measurement lives on the board, one item per gate. A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own. (Stan, 2026-12-01: *"do you think it's a good idea or bad one to hide things in proposals multiple places instead of keeping a pending decisions ONE place"*.)
- **IDs are unique across all of Stan's repos** (Stan, 2026-12-01: *"decisions should get permanent unique IDS (UID)"*): the letter names the repo and is registered once — **m** atu-method, **a** readers-bofm, **w** atu-nlp-wiki, **t** meta-wiki, **l** lyt-theme-fork, **u** turkish-tools — the registry is the decision-ID registry in meta-wiki's admin folder; a letter is taken only once listed there. The other readers (tanakh, gnt, gnt-morph, lxx, vulgate, rev-reader) keep no decision log of their own; their decisions are queued here as m-IDs. A new repo takes an unused letter there before its first ID. Cite across repos by the bare ID (m51, a41, w21). `5-machinery/scripts/health_ci.py` fails a reused ID or a stale next-ID counter.
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m76**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m54 — [2026-12-01] The historical decision register: how far to verify before it gets IDs?
You asked for every past decision to be found and filed (*"identify ALL the decisions that have been made/proposed historically"*). The sweep read every atu-family transcript and repo history (Mar–Dec 2026): about 1,260 atu-method-family decisions and 560 BoFM ones, consolidated and cross-checked. Three independent audits then sampled it against the sources and failed it each time (43%, 29%, 44% of sampled rows wrong). Transcript-backed rows are the more reliable; rows found only in commits or docs often credit you with my engineering choices, my deferrals, or questions still waiting on you — a pattern test cannot tell "Stan ruled X" from "Stan caught a bug and Claude designed X". Nothing has been filed into a Decision-Log. The open questions it found are filed below (m55–m75).
**Recommendation:** (a) put the whole register in `2-evidence/` as a searchable, non-authoritative index — no IDs, a banner stating the audited error rate — so nothing found is lost; (b) give permanent IDs only after per-item verification by an agent that reads each source, in batches, starting with decisions still in force that govern current rules; (c) decisions the sources show as mine (engineering choices recorded in commits) get no ID as your decisions. **Why:** a wrong "Stan ruled X" row in the log would be cited by future sessions as your ruling, which is worse than the row not existing. **Cons:** (b) costs about as much again as the sweep (dozens of agent runs); until it is done, past rulings sit in an index, not the log.

### m55 — [2026-05-10] Shared binding engine's parse format: UD with adapters, or each corpus's own treebank?
Asked 2026-05-10 (readers-bofm session 05); Claude recommended UD with a Macula-to-UD adapter; no ruling. atu_method/parsing holds only CoNLL-U (UD) tools and atu_method/adapters is an empty package, while GNT rules read Macula features directly (binding-rules-greek.md). Board 'Binding-engine extraction into atu_method/bindings/' needs this answer first.
**Recommendation:** UD core with one adapter per treebank (Macula, BHSA) that carries the native features UD lacks. **Why:** BoFM, LXX and Vulgate are already UD, so two adapters beat three engines. **Cons:** Adapters must carry Macula/BHSA detail (clause roles, clause atoms) as extra features or the Greek and Hebrew rules lose it.

### m56 — [2026-05-12] Next reader feature: NT-to-OT quotation links, sibling audio, or study overlays?
Asked 2026-05-12 after the KJV unification (readers-bofm session 05); Claude recommended linking NT quotations to their OT verses; no ruling. None of the three exists today; the GNT citation-map idea you set aside on 2026-04-18 is the same linking data.
**Recommendation:** Defer all three until the criterion rollout on the board (m37, w20, w21) lands; then quotation links first. **Why:** Linking uses data largely mapped already and ties the readers together; audio is credit-bound and BoFM's own audio is in question. **Cons:** Readers wait months for a visible new feature.

### m57 — [2026-05-14] Does a parenthetical clause earn its own line?
Proposed 2026-05-14 (readers-bofm session 05) to settle two escalated R29 cases; never audited or ruled. Framework §2 step 1 (framework.md:24) says nothing on parentheses, and Moroni 3:3 now prints 'a priest( / or if he be a teacher, / I ordain you to be a teacher) to preach ...' (readers-bofm v5-published).
**Recommendation:** Yes, when it is a clause: it takes its own line and the interrupted frame resumes on the next, after a §7.3 two-lens audit. **Why:** It matches a18's resume rule for interjected amplifiers and repairs the Moroni 3:3 line that breaks inside the brackets. **Cons:** The edition marks parentheses by punctuation; the rule must find them by grammar (parataxis) or it lets punctuation decide.

### m58 — [2026-08-08] Run the experiment: is porting a rule across corpora cheaper than deriving it?
Proposed 2026-08-08 (records/proposal-loop-1.md:139, proposal-loop-2.md:480) as the most informative test of whether the method compounds; maturation-loops.md:336 still says 'Unmeasured'. The LXX smoke test measured whether ported rules helped, not what porting cost (binding-rules-lxx.md:111).
**Recommendation:** Yes, one bounded run: port one Hebrew binding rule to Greek and derive one afresh, logging agent effort and Stan-verdicts for each. **Why:** Porting is the only channel that could make the method compound, and the cross-corpus discipline forbids assuming it. **Cons:** One pair is a thin sample, and it costs a session of agent work.

### m59 — [2026-08-09] LXX and Vulgate: freeze them as deployed, or resume development?
The August migration audit proposed freezing both (sites keep serving, development stops; records/audit-migration-cost.md:816). Their status lines still say 'NO ATU work until the fabric reaches parity' while v1.5 lines are live, and both CLAUDE.md files leave the choice to you (readers-lxx/CLAUDE.md:7-10, readers-vulgate/CLAUDE.md:7-10).
**Recommendation:** Freeze both as deployed and rewrite each status line to say so. **Why:** The criterion rollout runs on BoFM, GNT and Tanakh; LXX syntax and Vulgate OT are already parked (_north_star), and two more sites in every cascade cost more than they give now. **Cons:** LXX Exodus–Malachi stays on unreviewed projected text while frozen.

### m60 — [2026-08-09] Build a shared template layer for the five reader sites?
Recommended in the August web-design audit (records/audit-web-design.md:539: Jinja2 templates in atu_method/app, rendered per repo by a small build script); never ruled. No app/ package and no Jinja exist today.
**Recommendation:** Not now; revisit if shared UI fixes keep having to be made five times. **Why:** Rewriting five ~5,000-line index.html files into templates is close to the rebuild m11 declined. **Cons:** Every shared UI fix (for example the lang attributes on the board) is made five times meanwhile.

### m61 — [2026-08-13] Adopt corpus-prefixed rule IDs, with a generated ID resolver first?
Stan 2026-08-13: "we need some sort of a better system that makes transparent where the rules and framework core components like this are located." Proposed: corpus-prefixed IDs (e.g. HEB.R.B5), § only for external sources, a generated resolver first and renames later. Not built; R28 still names two different BoFM rules (colometry-canon.md:91, :116).
**Recommendation:** Build the generated resolver now; decide on renaming after you have used it. **Why:** The resolver answers 'where does this live' without breaking a single existing citation. **Cons:** Collisions such as R28 stand until a rename.

### m62 — [2026-08-16] What to do with the private bibleman-orchestration GitHub repo?
Raised 2026-08-16 (home session 03; Stan: "i don't know that i really want bibleman-orchestration anymore"): keep and scrub, retire the remote, or delete and repush clean. Verified 2026-12-01: ~/.claude is no longer a git repository; GitHub still holds the private repo, last updated 2026-06-06.
**Recommendation:** Archive it on GitHub (read-only); do not delete. **Why:** Nothing pushes to it now, and archiving keeps its history (old memories, hooks) recoverable at no risk. **Cons:** A private copy of old settings and CLAUDE.md stays on GitHub.

### m63 — [2026-11-30] Ratify guard: on a quota or rate-limit stop, try one cheap resume first?
Captured 2026-11-30 after six review agents were scheduled for a 1 pm reset while requests were going through (Stan: "the fact we're talking should have clued you in"); 4-process/lessons.md:51, not yet promoted.
**Recommendation:** Yes. **Why:** An error's 'resets at' stands in for the current state, the same family as default #7. **Cons:** Occasionally one wasted retry.

### m64 — [2026-11-30] Ratify guard: source-seeking sub-agents must return find_reference.py output?
Captured 2026-11-30 after agents searched one folder, reported grammars 'not on disk', and that entered m32 (Stan: "this is very tedious if they're already there"); 4-process/lessons.md:47, not yet promoted.
**Recommendation:** Yes. **Why:** The step that failed is the relay; a required receipt makes the relay checkable. **Cons:** One more line in every source-seeking spec.

### m65 — [2026-11-30] May a bare address that is a whole speech turn stand alone (Gen 22:1)?
Framework §2 step 1 (framework.md:24) keeps a form of address on its frame's line 'even where it is a whole speech turn (Gen 22:1 אַבְרָהָם), unless a ruling admits such a turn alone (open case)'. No ruling in any log.
**Recommendation:** Admit it: an address that is the quoted speaker's whole turn starts its own line; inside a longer turn it stays with its clause. **Why:** It is then the whole quotation, and a quotation with its own speaker starts a new line (m33). **Cons:** One-word lines in call-and-answer scenes (Gen 22:1, 22:11).

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.

### m67 — [2026-05-11] Show the 17 TR/Byzantine-only verses (Matt 17:21, Acts 8:37 ...) in the GNT reader? (readers-gnt)
Extracted from STEPBible TAGNT (CC BY 4.0) to data/text-files/tagnt-source/gap-fill.json (readers-gnt@97441c4e, 2026-05-11); neither the Greek nor the KJV layer shows them (matt-17 runs 17:20 to 17:22).
**Recommendation:** Show them, marked as not in SBLGNT, line-broken by the engine. **Why:** Readers who know the KJV look for these verses, and today they simply vanish. **Cons:** Mixes text traditions inside an SBLGNT edition; the marking must be unmistakable.

### m68 — [2026-05-16] Add the hoy woe-series to the Tanakh list-formula closed list? (readers-tanakh)
Held as STAN-DECISION DEFERRED 2026-05-16 (readers-tanakh@1d49cfe00): adding הוי (Isa 5:20-22, 45:9-10, Zech 2:10-11) to LIST_FORMULA_PEERS is a closed-list expansion that trips §7.3 triggers 1-2. The list still holds only ארור, ברוך, אשרי (validate_list_formula_uniformity.py:103-107).
**Recommendation:** Yes, after the §7.3 audit. **Why:** The woe series has the same list shape as the curse and blessing series. **Cons:** BoFM's 'wo unto' ruling (a4) is not Tanakh evidence (§7.3 #11); the audit must find the case in the Hebrew.

### m69 — [2026-05-16] Ratify three Tanakh retraction entries (H19, te'amim retirement, Exo 2:6)? (readers-tanakh)
Drafted 2026-05-16 (readers-tanakh session 03); Stan: "keep on hold; I'll signal when ready to verify the 3 entries." None is in readers-tanakh/2-evidence/retraction-log.md, whose five entries are all 2026-05-17 seeds.
**Recommendation:** Verify the dates and factors, then enter all three. **Why:** The 3-strike promotion counter (m10) can only count what is in the log. **Cons:** A read of three drafts that now live only in the May session record.

### m70 — [2026-05-30] Spot-check the projected LXX Exodus–Malachi before it counts as promoted? (readers-lxx)
readers-lxx/2-evidence/projection-v1/README.md:200 sets a gate: you spot-check a Pentateuch chapter, a Samuel/Kings chapter, two Psalms, a late Jeremiah chapter and Daniel 3:24-90. The text has been live since 2026-05-30 without it; the Psalms/Jeremiah/Proverbs numbering tables are still deferred (:207).
**Recommendation:** Do the five spot-checks; if Psalms or Jeremiah read badly, label those books as lower-quality projection on the site. **Why:** It is the only human check on text that is already public. **Cons:** About an hour of reading Greek; lighter if LXX is frozen and labelled as projection throughout (cross-213 entry).

### m71 — [2026-06-06] Add a non-colour channel for case and gender in the morphology reader? (readers-gnt-morph)
Accessibility finding (readers-gnt-morph/FINDINGS-2026-06-06.md:68): case and gender are encoded by colour alone; underline styles or glyph affixes would change the visual design. Still open.
**Recommendation:** Yes: one subtle underline style per case, colours unchanged. **Why:** Readers who cannot rely on colour lose the encoding entirely, and a teaching method needs to reach them. **Cons:** A busier page, and the visual vocabulary must document a second channel.

### m72 — [2026-06-06] How much to invest in the morphology gloss validator? (readers-gnt-morph)
FINDINGS-2026-06-06.md:71 (readers-gnt-morph): the ANTI_PATTERNS whitelist holds about 17 strings and the test set covers 1.9%; expanding it is open-ended.
**Recommendation:** Minimal: grow it only from gloss errors that readers or reviewers actually report. **Why:** Reader-facing work (accessibility, the deeper reviewer passes) buys more per hour. **Cons:** Systematic gloss errors stay hidden until someone notices one.

### m73 — [2026-06-06] Morphology build gate: should a failing chapter block the write or only warn? (readers-gnt-morph)
FINDINGS-2026-06-06.md:74 (readers-gnt-morph): nothing runs validate_chapter automatically; wiring it into bulk_generate / sync_senselines is mechanical, the failure policy is the choice. Still unwired.
**Recommendation:** Block, with a dated per-chapter waiver list. **Why:** A warning in a bulk run goes unread; the health run already uses dated waivers (m21). **Cons:** A false positive stops a bulk build until it is waived.

### m74 — [2026-08-11] Give rev-reader a GitHub remote? (rev-reader)
rev-reader has 3 local commits and no remote (checked 2026-12-01); it is a two-verse proof of concept (rev-reader/CLAUDE.md:9), so a disk failure loses it.
**Recommendation:** Yes, a private remote. **Why:** It is the only reader with no off-machine copy, and a private repo costs nothing. **Cons:** One more repo for the health checks and CLAUDE.md upkeep.

### m75 — [2026-11-30] Has the CATSS courtesy declaration (Kraft/Tov/CCAT licence) been sent? (readers-lxx)
The CATSS licence asks users to send a declaration; readers-lxx/CLAUDE.md:27-29 says nothing records whether you sent it and, if owed, it belongs here. No log mentions CATSS.
**Recommendation:** If not sent, send it to the current CCAT steward (R. Kraft died 2023; confirm who) and reply 'sent'. **Why:** readers-lxx keeps a CATSS mirror under that licence. **Cons:** None beyond the email.

