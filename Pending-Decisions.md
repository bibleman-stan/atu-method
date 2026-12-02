# Pending Decisions — atu-method

Open decisions only — each one **Stan's to make**. Each carries the ask, the options,
a recommendation, why, and its cons (per
`memories/operational/feedback_always_recommend_in_options.md`). If this file has no
entries, nothing is waiting on you. Decisions already made are in
[`Decision-Log.md`](Decision-Log.md).

**Every decision has a permanent ID — `m1`, `m2`, `m3` …** (`m` for atu-**m**ethod;
`readers-bofm` uses `a`, so two repos never both have an "a1").
- **To close one, say so by ID:** *"close m11: new core"*.
- **When closed, it leaves this file** and is entered in the log under the same ID; then `5-machinery/scripts/rulings_list.py` is run so [`Rulings.md`](Rulings.md), the master list across m, a and w, includes it.
- **An entry already answered by a decision Stan has made is OVERTAKEN: Claude verifies that against the files, closes it, and logs it as overtaken — it is not left open with a "recommend close".** (Stan, readers-bofm 2026-11-30: *"if entries are overtaken, remove them"*; and here: *"if it is moot, it is moot"*.)
- **No decision hides** (Stan, 2026-12-01, for every repo: *"no decisions hide; everything is documented/metnioned in pending decisions until they're closed"*). **This file is the ONLY home of a question waiting on Stan.** **A proposal is a decision in draft** (Stan, 2026-12-01: *"proposals are really just decisions as well, right, so there should be no proposals floating out there w/o an entry in pending decisions; that ensures there's a single point of entry/exit on the human's decisions"*): every `4-process/proposal-*.md` names its ID on a `**Decision:**` line; the ID is entered here when the proposal is written and leaves for the Decision-Log when ruled. Any further question a proposal raises gets its own ID here in the same commit. **A theory question — grounding, what counts as evidence, how success is measured — is not queued here: it is ruled in atu-nlp-wiki (w-IDs), and this file carries only how atu-method implements and rolls it out (m51).** `5-machinery/scripts/health_ci.py` fails any proposal whose ID is in neither file. (`4-process/records/` holds superseded proposals as history and is out of scope.) Work already decided but waiting on an audit or measurement lives on the board, one item per gate. A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own. (Stan, 2026-12-01: *"do you think it's a good idea or bad one to hide things in proposals multiple places instead of keeping a pending decisions ONE place"*.)
- **IDs are unique across all of Stan's repos** (Stan, 2026-12-01: *"decisions should get permanent unique IDS (UID)"*): the letter names the repo and is registered once — **m** atu-method, **a** readers-bofm, **w** atu-nlp-wiki, **t** meta-wiki, **l** lyt-theme-fork, **u** turkish-tools — the registry is the decision-ID registry in meta-wiki's admin folder; a letter is taken only once listed there. The other readers (tanakh, gnt, gnt-morph, lxx, vulgate, rev-reader) keep no decision log of their own; their decisions are queued here as m-IDs. A new repo takes an unused letter there before its first ID. Cite across repos by the bare ID (m51, a41, w21). `5-machinery/scripts/health_ci.py` fails a reused ID or a stale next-ID counter.
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m90**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.

### m71 — [2026-06-06] Add a non-colour channel for case and gender in the morphology reader? (readers-gnt-morph)
Accessibility finding (readers-gnt-morph/FINDINGS-2026-06-06.md:68): case and gender are encoded by colour alone; underline styles or glyph affixes would change the visual design. Still open.
**Recommendation:** Yes: one subtle underline style per case, colours unchanged. **Why:** Readers who cannot rely on colour lose the encoding entirely, and a teaching method needs to reach them. **Cons:** A busier page, and the visual vocabulary must document a second channel.

### m72 — [2026-06-06] How much to invest in the morphology gloss validator? (readers-gnt-morph)
FINDINGS-2026-06-06.md:71 (readers-gnt-morph): the ANTI_PATTERNS whitelist holds about 17 strings and the test set covers 1.9%; expanding it is open-ended.
**Recommendation:** Minimal: grow it only from gloss errors that readers or reviewers actually report. **Why:** Reader-facing work (accessibility, the deeper reviewer passes) buys more per hour. **Cons:** Systematic gloss errors stay hidden until someone notices one.

### m74 — [2026-08-11] Give rev-reader a GitHub remote? (rev-reader)
rev-reader has 3 local commits and no remote (checked 2026-12-01); it is a two-verse proof of concept (rev-reader/CLAUDE.md:9), so a disk failure loses it.
**Recommendation:** Yes, a private remote. **Why:** It is the only reader with no off-machine copy, and a private repo costs nothing. **Cons:** One more repo for the health checks and CLAUDE.md upkeep.

### m89 — [2026-12-02] One master list of standing rulings, with tests that catch a new ruling contradicting an old one: where does it live? (cross; carries readers-bofm a62)
Stan, readers-bofm 2026-12-02: *"where is the master list of these rulings? and what's the mechanism to make sure we're not making logical contradictions w/standing rules after we've made subsequent decisions?"*

Today the nearest thing is `2-evidence/rule-index.md`, generated by `5-machinery/scripts/rule_index.py` (m61). It covers canon rule IDs (where each lives, which validators, and one ID defined twice), but not decisions and not what any rule forces. Rulings sit in three Decision-Logs (atu-method, readers-bofm, atu-nlp-wiki). The only check is framework §7.7, a manual pass that asks whether a new rule contradicts an existing one. It missed the w37 complement contradiction that Stan caught (m86). `health_ci.py` checks IDs, pointers and checker calibrations, not what rulings say.

readers-bofm (a62) proposes a mechanism:
- every standing ruling that decides lines gets test verses it forces to split or to stay joined;
- an index lists each ruling, where it lives and its tests;
- every new ruling's simulation is run against all the tests;
- a broken test is either a contradiction or a named amendment of the ruling it breaks.

**Recommendation:** Home it in atu-method, by extending `rule_index.py` rather than building beside it:
- decision rows added to `rule-index.md` (one row per ruling: ID, the rule it set, canon location, test verses with expected split/join);
- a checker that runs the tests against each reader's published text and against any simulation, registered in `health_ci.py` with a known-good and a known-bad case, so the weekly GitHub run emails Stan on a break;
- process rulings (m63, m64 …) are listed without tests;
- seeded from the Decision-Logs' own anchors (m84's must-split and must-not lists, m86's grammar bar, the yardstick), line-deciding rulings first.

**Why:**
- atu-method's lane is keeping the readers in sync (m51), and it already runs the one scheduled check that reaches Stan.
- A test verse would have caught the w37 error: "I know that X" kept whole is a one-line test.
- meta-wiki only shares lessons, and the wiki rules theory, not lines.

**Cons:**
- Only line-deciding rulings get tests, so a contradiction in a principle with no verse attached still needs §7.7.
- Seeding three logs (m1–m88, a1–a62, w1–w40) is real work.
- Every reader's published text must stay readable from atu-method.
- A must-split test on a verse later ruled differently has to be amended by name, never silently edited.
