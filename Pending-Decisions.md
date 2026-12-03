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
  (next: **m123**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m121 — [2026-12-03] Your earlier joins of a reason clause (Mosiah 26:17, 2:26) against m119's split
m119 (your ruling) lifts a21 for finite reason clauses. readers-bofm's flag (f3f15d7) adds a break before such a clause in 272 verses; with overridden verses left out, 229 changed breaks move toward Skousen and 27 away. Two of your own earlier lines, made while a21 was in force, now differ:
- **Mosiah 26:17** (your a19 join): now *"And blessed art thou / because thou hast established a church among this people;"*. **Skousen joins it.** Across the book Skousen joins all three short *blessed art thou … because* clauses (1 Ne 11:6, Mosiah 26:17, 3 Ne 28:3) and splits 22 *blessed … / for* clauses. *Because* is the opener he splits least often (64%).
- **Mosiah 2:26** (your a63 layout): now *"… am no better than ye yourselves are; / for I am also of the dust."*. **Skousen splits it the same way.**
**Options:** (a) m119 governs both. Your earlier joins were made under a21 and give way, with no per-verse exception. (b) Your earlier lines stand in both verses as anchors. (c) Split 2:26, where Skousen agrees with m119, and keep 26:17 joined as your anchor.
**Recommendation:** (a). **Why:** both lines were made while a21 told you to join; m119 is your later and general ruling; and you asked for weighed criteria over per-verse exceptions. **Cons:** Skousen joins 26:17, and the short "blessed art thou … because" shape joins in all 3 of his cases. If you hear 26:17 as one unit, (c) keeps it, but as a held anchor, not as a rule drawn from 3 cases.

### m122 — [2026-12-03] Mosiah 18:12 and 18:26: your "correctly fused" against the purpose ceiling your pilot sets
m119 keeps a finite purpose clause (*that … may/might*) joined, up to a word ceiling calibrated on your lines (m92). readers-bofm's sweep (m119-purpose-ceiling-2026-12-03.md): the finest ceiling that holds all your lines is **17 words**. It cannot go lower because of your Mosiah 18:32 join (*"assembling themselves together to hear the word of the Lord"*, 17 counted words), and it cannot go higher because of your two pilot splits. At 17, two lines split before *that*:
- Mosiah 18:12: *"O Lord, pour out thy Spirit upon thy servant, / that he may do this work with holiness of heart."* (19 words)
- Mosiah 18:26: *"… they were to receive the grace of God, / that they might wax strong in the Spirit,"* (20 words)
On w57 you wrote: *"'length alone' continues to feel like an arbitrary criterion; 18:12 and 18:26 as presented both feel correctly fused as a single ATU (to me)"* (atu-nlp-wiki 61d83c7). In the gold pilot, verse-blind, you split both finite purpose clauses, Alma 17:11 and 3 Ne 3:20, at about the same length. **No single length ceiling fits all four of your marks.** Skousen splits all four, and 18:32 too. Across the book he starts a line at *that … may/might* 87% of the time.
**Options:** (a) the ceiling stays at 17, and 18:12 and 18:26 split; your earlier remark gives way to the pilot marks. (b) 18:12 and 18:26 stay joined; the ceiling rises past 20, and your two pilot splits are then not reproduced. (c) no length ceiling for purpose. Something other than length would decide when a purpose clause stays joined; that is a theory question for the wiki, and no criterion is known yet.
**Recommendation:** (a). **Why:** you made the pilot marks without seeing the verses' layout. The 18:12 / 18:26 remark was made while a21 told you purpose clauses join, which is the same reason as m121. Skousen splits all four. **Cons:** your own words were explicit, Givón-2001a pp.345–346 grounds a purpose clause's integration with its main clause, and four cases are too few to show what actually separates them. Your point that "length alone" is arbitrary weighs toward (c).
**Note:** until the purpose opener passes w74, the keep-reason does not count, so 18:12 and 18:26 split under w57 (d) whichever option you choose. The ruling decides what happens after it passes.

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
