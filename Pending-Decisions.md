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
  (next: **m120**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m119 — [2026-12-03] Your pilot splits every finite trailing reason or purpose clause; does a21's join-default still stand for them?
readers-bofm a21 (your approval, 2026-11-30): "a trailing reason or purpose clause … **joins its main clause by default**". In gold pilot round 1 (atu-nlp-wiki 40dd057) you split all 8 clausal ones (the wiki report counts 7; Alma 19:23 "for the Lord had said" is the eighth), at ordinary lengths, each joined line 12 to 21 words. Examples: Jarom 1:14 *"and I Jarom do not write more / for the plates are small"*, Alma 10:9 *"wherefore I know he is a holy man / because it was said by an angel of God"*, 3 Ne 3:20 *"… into the wilderness / that we may fall upon the robbers"*. Openers: five *for*, one *because*, two *that ye/we may*. Skousen breaks at all 8 (checked in his lineation). You kept the phrasal ones on the line: *because of those*, *for the interpretation thereof*, *for a wise purpose*. Across the whole book, a rough regex count of Skousen's lines (not parse-based) starts a line at an in-sentence *for* + clause 844 times and keeps it mid-line 481 times; *that ye/we/they … may/might* 377 to 182; *because* + clause 91 to 123. Infinitival purpose (*went … to hear*, Mosiah 18:7) was not in the pilot, and Skousen joins it there.
**Options:** (a) lift a21 for **finite** trailing reason and purpose clauses (*for*, *because*, *that … may/might*): the seam becomes an ordinary clause seam, taken by default (framework step 3), as a72 did for a27. Phrasal reasons and infinitival purpose keep a21's join. readers-bofm simulates it behind a flag on the whole book with Skousen beside each line, the two-lens audit follows, and you see the lines before anything ships. (b) keep a21 as it is: the pilot is one grader, not blind to the rules, and only 8 cases. (c) lift a21 entirely, infinitives included.
**Recommendation:** (a). **Why:** two witnesses agree at all 8 sites, your marks and Skousen's lines, and Skousen leans the same way across the book (about 2 to 1 for *for* and *that … may*). It also serves your m92 objective of finer splits. (a) leaves infinitival purpose alone, because no evidence here covers it. **Cons:** n=8 from one grader who knows the rules; the book-wide count is a regex and counts some phrasal *for the …* as clauses, so readers-bofm re-measures it on the parse before the flag runs; *because* is close to even in Skousen (91 to 123), so it may not belong with the others.

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
