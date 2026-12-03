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
  (next: **m102**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Decided under Stan's delegation (2026-12-02) — standing unless Stan overrules by ID

Stan: *"Make the correct decisions on anything open on your side (including m90) in light of that objective, record them in Pending-Decisions.md, and proceed."* The objective is finer splits in Mosiah 18, consistent with the wiki's rulings. These decisions are made and logged; they are listed here so each can be overruled by its ID. The full text is in the Decision-Log.
- **m91**: the framework §2 / §2.1 rewrite goes ahead now, tested on Mosiah 18. This lifts m86's wait on the whole a59 sheet. Nothing is published until the simulation is judged (w37).
- **m92**: the oral-band calibration is fitted to Stan's own lines first. A clause seam past about 6 words is taken unless a ratified join-default or a grammar bar holds (m87). Where that leaves the numbers free, the finer setting is taken.
- **m93**: m40's subject bar stays a bar between pairs and bare members. It is a weight at an apposition, at a describing relative (w47) and in a series of three or more (w48).
- **m94**: w47 and w48 are adopted, except w47's comma cue, which collides with the punctuation ruling. That cue goes back to the wiki.
- **m95**: a v3 reader that decides a break judges punctuation-stripped text (the punctuation bar's parse-substrate corollary covers readers as it covers parsers). readers-bofm's a70 verdicts stand only where a stripped rerun agrees.
- **m96**: a fronted object waiting for its verb is an S-d seam (18:18; the wiki is asked to confirm), and m93's weight extends to a participle w47 classes as describing inside a subject (18:32), narrowing class 1 (v).
- **m97**: inside a fronted object before its verb, m40's bar and its weights apply as inside a subject.
- **m98**: a resumption break (S-f) may be taken without the break that opens its aside. readers-bofm's stricter refusal goes. The break is tested like any seam: licensed, guarded, scored by step 3, with m80's condition that neither line carries a constituent of the other's phrase. Where it is unclear whether the resumed words belong to the aside's phrase (the distributive "every one … according to …", Mosiah 18:27), the wiki rules, and the case is listed for v3/v4 meanwhile (m41). **Held case resolved by wiki w51 (aaf911e):** "every one according to that which he had" is a verbless absolute (supplementive) clause (Quirk §15.58, §15.60; not a floating quantifier, §6.50). The break before "every one" is a seam; "every one / according to" has no seam, so it is never split there. The shape leaves the v3/v4 list.
- **m99**: a line that runs from the end of one clause into the next is neither guarded against nor weighted. It is a check that points to a missed grammar bar or to a lower seam taken where a clause seam was available. Mosiah 2:11 shows both: "a ruler / and a king over this people" cuts a shared postmodifier, and "kept / and preserved" cuts a shared auxiliary.
- **m100**: framework §2 step 1 takes in the wiki's w52 (S-h, the break before a verb's adjunct phrase that has a dependent of its own; Mosiah 18:10 "/ as a witness before him") and w53 (an *even*-phrase adding to a filled slot is S-c; 18:9 "/ even until death"). Both come from Stan's own Mosiah 18 reactions. **Applied** after three rounds of the two-lens audit, with w54 (a time discontinuity scores the break before a point of departure, 18:7): `4-process/proposal-m100-seams-w52-w53-2026-12-02.md`.
- **m101**: to keep Stan's Mosiah 18:10 "that ye will serve him and keep his commandments" on one line, a step-3 `[ours]` weight of −1 holds a pair of verbs that share one modal or auxiliary, neither of them bare (Marschall's "grouped by two"). Round 1 of the two-lens audit failed the simulated version; revision 2 narrows it to a pair whose second object refers back to the first's (18:10 "serve him and keep his commandments"). **Applied** to framework §2 step 3 after three audit rounds (final: both PASS-WITH-FIXES, fixes adopted); it enters the engine when its calibration gate passes: `4-process/proposal-m101-pair-weight-2026-12-02.md`.
- **m90**: already closed by Stan's ruling of w46 (a′) (commit ffcd661). It is not reopened, since backward containment can only remove breaks. Its reach is fitted to m92's target.

## Open

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
