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
- **IDs are unique across all of Stan's repos** (Stan, 2026-12-01: *"decisions should get permanent unique IDS (UID)"*): the letter names the repo and is registered once — **m** atu-method, **a** readers-bofm, **w** atu-nlp-wiki, **t** meta-wiki, **y** lyt-theme-fork (it held `l` briefly on 2026-12-01; `l` is retired, as it reads like `1`), **u** turkish-tools — the registry is the decision-ID registry in meta-wiki's admin folder; a letter is taken only once listed there. The other readers (tanakh, gnt, gnt-morph, lxx, vulgate, rev-reader) keep no decision log of their own; their decisions are queued here as m-IDs. A new repo takes an unused letter there before its first ID. Cite across repos by the bare ID (m51, a41, w21). `5-machinery/scripts/health_ci.py` fails a reused ID or a stale next-ID counter.
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m91**).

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

### m90 — [2026-12-02] If atu-nlp-wiki w46 (a) is ruled, does backward containment stay a hard ban, as m86 ruled, or become a weight? (cross; follows w46, m86)
atu-nlp-wiki's guard grounding audit (`atu-nlp-wiki/wiki/guard-grounding-audit.md`, d9008d1; a reviewer and a hostile verifier, both shown) sorts each §2.1 rule by what the sources in `raw/` say. Its theory question is **w46**, which is the wiki's (m51).
- **GRAMMAR:** pro-drop and verbless closure, gapping, a verb with its required complement, a restrictive relative with its head, backshift.
- **TENDENCY:** backward containment, reason clauses, one main clause per line, m40's heavy members, a67, a63, m84.
- **OURS:** m1, m39's same-event test, the one-line reach, m40's subject bar, the N=3+ cliff, the performative bind (partly grounded).

w46 (a) keeps only the GRAMMAR rules as hard bars; TENDENCY rules become weights in the matrix; OURS rules stay as rulings tagged `[ours]` until the simulation tests them.

**The clash:** m86 (2026-12-02) kept "§2.1 item 2 (backward containment) as a guard". Under w46 (a) it becomes a weight. The rest of m86's hard list is safe under (a):
- complements and restrictive relatives are GRAMMAR;
- the speech frame and m40's subject bar are OURS, so they stay as rulings (only the label "grammar" changes);
- correlatives and clefts were not in the audited text.

The citation corrections the audit found are already applied (framework fn 5, fn 9, line 50, the m84 notes, the a63 entry); they do not depend on w46.

**Recommendation:** on w46 (a), keep backward containment a ruling, tagged `[ours]` for its one-line reach, with the audit's TENDENCY grounding cited (Lambrecht p. 108, hedged "in English"; Givón-1995 p. 329). It becomes a weight only if readers-bofm's simulation shows the ban costs lines a reader wants. Then roll w46 out with m86's rewrite, after the a59 sheet: tag the OURS rules, and move the TENDENCY rules to the matrix as weights.

**Why:** you kept the ban in m86 today, and turning it into a weight lets a line open on "these things" two lines from what it refers to whenever other weights outvote it. That is the stranded fragment the guard exists to stop. Keeping it as a ruling is what (a) already does for OURS rules, so it is a narrow exception, not a new kind of rule.

**Cons:** a rule the sources call a tendency is kept as a ban, and the one-line reach is our own number. The sources count clauses: an unstressed pronoun at a mean of 1.0, a stressed one at 2–3 (Givón-1995 p. 329).
