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
  (next: **m84**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m60 — [2026-08-09] Build a shared template layer for the five reader sites?
Recommended in the August web-design audit (records/audit-web-design.md:539: Jinja2 templates in atu_method/app, rendered per repo by a small build script); never ruled. No app/ package and no Jinja exist today.
**Recommendation:** Not now; revisit if shared UI fixes keep having to be made five times. **Why:** Rewriting five ~5,000-line index.html files into templates is close to the rebuild m11 declined. **Cons:** Every shared UI fix (for example the lang attributes on the board) is made five times meanwhile.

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

### m78 — [2026-12-01] Do BoFM's parse-repair labels (R-INV, R-WLD, R-REL …) get the corpus prefix too? (bofm; follows m76)
readers-bofm applied m76/m77 (readers-bofm@53d61ba) and left these bare: they name repairs the parse-repair layer makes before the rules run, not canon rules (readers-bofm `1-method/colometry-canon.md:372-377`, "Parse-repair layer slot"; code `parse_repair.py`, `bofm_v1_fabric.py`). No other corpus has such labels.
**Recommendation:** Leave them bare. **Why:** m76's problem is one ID naming different rules in different corpora; these exist only in BoFM and are not rules, so nothing is ambiguous. **Cons:** "R-INV" sits in the canon looking like a rule ID at a glance; if that misleads you when reading, prefix them (BOFM-R-INV) — readers-bofm's tool can do it.

### m79 — [2026-12-01] Same rule in several corpora: one shared ID, per-corpus copies, or per-corpus IDs linked to a family? (cross; follows m76)
You asked: *"does it seem smarter to leave r11, or create dupes w/appropriate prefixes specific to each lang/repo?"* The rule index shows two separate problems. **Same number, different rules:** R11 is "never end a line on an article" in BoFM and "direct speech introduction" in GNT (29 such numbers). **Same rule, different numbers:** the article rule is BOFM-R11 and GNT-R3; No-Anchor is BOFM-R20 and GNT-R1; vocative units are BOFM-R15 and GNT-R7. A family map already exists, unused since 2026-08-07: `_old/rule-equivalence-map.md` (complement integrity, vocative integrity, formula integrity, …).
**Recommendation:** Keep the per-corpus prefixed IDs (no shared bare R11, no duplicated rule text); revive the equivalence map as the families, give each family a cross-corpus ID like the existing M4 → BOFM-M4-1 / GNT-M4-1, and have the rule index show "same rule as …" for every member. **Why:** A shared bare R11 is what caused the collision; copying a rule into each repo means text that drifts; each corpus's version already differs (its own closed lists, surface forms, validators, evidence), and the family link gives the "same rule" view without merging them. **Cons:** One more ID per family to learn; the August map must be re-checked against today's rules before it is trusted.

### m82 — [2026-12-01] "Therefore" is a conjunctive adverb, not an anaphoric pro-form: reword framework §2.1's anaphoric-failure line? (cross; follows atu-nlp-wiki w35 (a))
Framework §2.1 (line 43) lists "anaphoric pro-forms (`לָכֵן`, `עַל־כֵּן`, "therefore") whose antecedent is not the line just before" as failing backward containment, and says a causal connective ("for", "because") "is not an anaphor". The wiki (w35 (a), Stan) found that Halliday & Hasan 1976 file *therefore* under **conjunction**, with *so* and *then*: "We no longer feel that these have a demonstrative in them" (p. 230); "compound adverbs in *there-* and *where-*, eg: therefore, thereupon, whereat" (p. 231) — checked on the rendered page this session. Footnote 9 now says so (§7.4 capture); the rule text is unchanged. H&H say nothing about Hebrew לָכֵן / עַל־כֵּן. **Hebrew, reported by the wiki** (`atu-nlp-wiki/wiki/framework-grounding-map.md` fm8, fm9, c5dc643; not yet re-read here — both PDFs lack a usable text layer, so the pages must be found by image): the Hebrew grammars keep a backward referent for the כֵּן element — Waltke & O'Connor p. 666, לָכֵן "usually introduces a proposed or anticipated response after a statement of certain conditions ('the foregoing being the case, therefore')", עַל־כֵּן "a statement of later effects"; Joüon–Muraoka §170o, an apodosis "sometimes … begins with לָכֵן", "very rarely with עַל־כֵּן … (stronger than לָכֵן)".
**Recommendation:** One ground for both languages, keep the behaviour: "*therefore* / *wherefore* / לָכֵן / עַל־כֵּן fail when the relation they express reaches back past the line just before" — the test is the reach of the relation (`[ours]`), not a demonstrative inside the word. The footnote then says the English words are conjunctions (H&H pp. 230–31) while the Hebrew ones keep a referent ("the foregoing", Waltke p. 666) — different grammar, same test. The Waltke and Joüon passages are re-read on the page before the footnote cites them. **Why:** no line changes, and the canon stops claiming a grammar fact the source denies. **Cons:** it exposes an asymmetry the old wording hid: if *therefore* and *for* are both conjunctions, why does a far-reaching *therefore* fail while *for* is governed by the reason-clause rule? The reword leaves that `[ours]` and unargued; ruling it is a further question.

### m83 — [2026-12-01] GNT canon §3.16 says parallel members are "each their own atomic thought" and split; the framework says parallelism only activates. Align it? (gnt; follows m27, m46/m81)
readers-gnt `private/01-method/colometry-canon.md` §3.16 (line 1268): *"Container-not-originator applies to SUBORDINATING syntax only. It does NOT apply to COORDINATING or PARALLEL syntax. Parallel members are each their own atomic thought."* Its table splits "te/kai chains …; men/de pairs; tri-cola; asyndetic catalogs; anaphoric lists; tis/tis/tis isocola; coordinate relatives". The framework says rhetorical cues, parallelism included, "may only *activate* a break that grammar licenses" (m27; §1, §2 step 3), and a single remnant or bare member that fails §2.1 is "a coordinated phrase, not a closed clause" (m37 (b)); a member closes otherwise only through a named class (m46/m81), and the rhetorical-period class is not admitted. Found by the m46 self-consistency audit; GNT keeps no decision log, so it is queued here. Live practice already departs from the rule in places (2 Cor 11:27's verbless ἐν-series is one line).
**Recommendation:** Reword §3.16 so the split column reads "a break each member's own clause licenses and every member passes §2.1 (or a named class); parallelism activates the break, never licenses it; a bare member joins", keeping its subordinating/coordinating diagnostic as the activation test. Before any GNT line changes, measure: list live GNT lines that are a bare member of a catalog or anaphoric list with no verb of its own, and route them to v3/v4 (m41: published lines kept meanwhile). **Why:** the canon would stop contradicting m27 and m37 (b), and the audit's 2 Cor 11:27 / Rom 8:38–39 cases show the mismatch is real. **Cons:** asyndetic catalogs and isocola that read well as separate lines in Paul may end up joined unless the class-2 candidate (Marschall T3(b), a phrase with its own dependent) is later admitted; that is a further ruling.
