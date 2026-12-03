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
  (next: **m119**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m118 — [2026-12-03] Does m117 reach a noun subject with a bare name right before an aside? (1 Ne 1:5)
m117 (Stan): *"i do not think bare names can stand alone; even if it's long, 'after i nephi' by itself just isn't an atu"*. A pronoun subject with a bare name (*I, Nephi, / being grieved*) already falls under the bare-pronoun bar, which bars S-c too. The case left open is a NOUN subject with a bare name, where an aside opens right after the name: 1 Ne 1:5 *"my father, Lehi, / as he went forth"*. m105 lets the break fall around a nonrestrictive aside on the subject (S-c, S-f).
**Evidence (2026-12-03, counted in Skousen's lineation, every book, calibrated on 1 Ne 1:5 and Mormon 4:23):** the shape occurs **twice in the whole book**: 1 Ne 1:4 *"(my father, Lehi, having dwelt at Jerusalem …)"* and 1 Ne 1:5 *"my father, Lehi, as he went forth prayed unto the Lord"*. Skousen keeps each on one line; the published edition breaks after *Lehi,* in both. (Two other hits are vocatives, a different construction: Alma *"And now, Amulek, / because …"*, *"beloved brother, Moroni, / as well …"*.) For comparison, a pronoun subject with a name before an aside: Skousen joins 20 of 23, and breaks 3 (Jacob *I, Jacob, / according to*; Mosiah *I, Zeniff, / after having told*; Mormon 4:23), which m117 already bars. No source in the wiki speaks to this shape. Chafe's light subject constraint (p.92) concerns whether a subject is new, not where a unit ends.
**Options:** (a) yes: a line never ends on subject + bare name, even before an aside, so the aside joins the subject's line or breaks after it (S-f only). (b) no: m117 covers only a bare name with no aside after it, and m105's S-c before the aside stands. (c) no rule: the two lines (1 Ne 1:4, 1:5) take Skousen's lineation as per-verse overrides (lever 3, like m114), recorded as your judgment, not a rule.
**Recommendation:** (c). **Why:** the earlier recommendation of (a) rested on your words alone, not on evidence, and you asked whether it was agreement. With two instances in the book, a rule and two overrides give the same edition. The only evidence is Skousen's two lines, and Skousen is evidence, not grounding (w73), so a rule would claim more force than its basis (w65). **Cons:** if the shape turns up in another corpus, the question returns there without a rule to apply.

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
