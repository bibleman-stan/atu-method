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
  (next: **m116**).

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
- **m102**: two conflicts readers-bofm found building w60 (8839848, 0a22fd9). (A) w60's participle test (2), "no noun phrase the clause could postmodify stands directly before it", fails Stan's binding Mosiah 18:21 ("with one eye, / having one faith and one baptism, / having their hearts knit together"), so as a hold it fails its calibration and may not change output (standing default #6). The engine runs it release-only: a clause that passes is freed from the complement bars; one that fails keeps the engine's output and is listed for review ("When activation is in doubt, take the break", §2 step 3). Narrowing (2) to the verb's own object (measured +41, 18:21 kept) is the wiki's to rule, not ours. The wiki ruled (3ca3f5e): no narrowing. A case held only by test (2) goes to the a70 readers and breaks when both find a circumstance; release-only stands until they have run. (B) The +2 register weight applies to D4 (i) pairs only; a series stays at +1 under w48, which remains a weight. This is a BoFM calibration to Stan's own lines (m92), because +2 on a series split his must-nots 18:9 "and in all places" and Helaman 8:26. Making w48 a hold would change a wiki ruling. It turns on only if every anchor and must-not holds.
- **m103**: framework §2 step 3 treats Stan's a73 word-count exemption as a general frame-marker rule with per-corpus scope: a ratified frame-marker's words are not counted in a line's length. It applies in BoFM ("And it came to pass") now. וַיְהִי or καὶ ἐγένετο are exempt only on their own corpus's evidence (§7.3 #11). It is not a BoFM-only rule, so the principle is stated once; it is not cross-corpus, since no other corpus has a ruling.
- **m106**: two members joined by *and* under one governor stay on one line when each is short (Marschall 2024, 153, "grouped by two"; w60, "decided by size"). This follows Stan's approval of the Mosiah 18:25 layout ("yes, this looks much better"). The bound is calibrated by readers-bofm (5, 6 or 7 words), taking the finest setting that holds every anchor (m92). Enters framework §2 step 3 as an `[ours]` weight once the calibration has run. **Two-lens audit (2026-12-03): both FAIL the build.** It joined independent sentences (3 Ne 11:22, 15:17), the last member of a series (1 Ne 2:4, 2 Ne 26:5), clauses with their own subjects (1 Ne 22:14), and pushed 62 breaks to worse places (1 Ne 7:8, 16:23). It is off until readers-bofm's structural fixes pass. m107 ruled (a). **Second two-lens audit (2026-12-03, rebuild 6a4dddc): both FAIL again.** The earlier failures are fixed, and the displacement veto holds (165 verses, one break removed each, no word touched). But 97 of 168 joined lines carry more than the pair, up to 29 words, so independent clauses get fused (1 Ne 1:6, Mosiah 9:3, Jacob 1:5). Six "and also" members are joined (1 Ne 3:3, Alma 5:10). A hidden subject under "behold" slips through (2 Ne 27:3), and a misparsed series is taken as a pair (3 Ne 18:9). The anchor 18:25 is still split, pending a61. Fixes sent to readers-bofm: the joined line must be exactly the pair; the members must be adjacent; subjects are checked over the whole subtree; "and also"/"yea, and" members stay apart; a misparse guard; stronger calibration. The scope questions are in m108. Off until a third audit passes. **Rounds 3–4 (readers-bofm c9500e1, e3b95fa):** atomicity PASS. Over-merge failed only on hidden three-verb series, and round 4 removes exactly those 4 joins (verified by diff: 6,604 verses, 4 differ). The build passes; N=6 gives 52 joins. **m108 ruled V2 (2026-12-03):** the rule's shape is now V2. It stays off until V2 passes the two-lens audit.
- **m90**: already closed by Stan's ruling of w46 (a′) (commit ffcd661). It is not reopened, since backward containment can only remove breaks. Its reach is fitted to m92's target.

## Open

### m115 — [2026-12-03] Run the AI parse corrections on the Book of Mormon, after a format fix?
**Where things stand.** The held-out trial (m111 (b)) passed both classes on the gate as set (readers-bofm 9970807, `readers-bofm/2-evidence/m111-lever2-held-out-trial-2026-12-03.md`).

| Class (NT) | Fixed : broke | Readers agree |
|---|---|---|
| C1 series | 88 : 5 | 90% |
| C2 shared subject | 173 : 13 | 92% |

The early-modern sermons and histories came out 7:0 and 9:0.

**The problem: a rescoring of the same answers** (readers-bofm, reported 2026-12-03, to be committed).
- **The options come from Stanza's parse.** When the true answer isn't among them (C1 31%, C2 12%), the readers often agree on a *different wrong* answer. That is churn: wrong to wrong, and in a Book of Mormon run no gate would catch it. NT C1 has 42 churn against 88 fixed; C2 has 31.
- **Counting churn as broken:**
  - C1 falls to 1.9 : 1 (88 : 47), under the 3 : 1 bar.
  - C2 is 3.1 : 1 (173 : 55), borderline.
- **A question-builder flaw in C2.** 4% of its questions didn't offer Stanza's own call, so the readers had to change it. That is where C2's extra 11 "broke" come from.

**Options.**
- (a) **Fix the format, re-test, then run.**
  - Add "none of these: name the word", and always offer Stanza's own call.
  - Re-test on the same held-out set: about 210 runs.
  - The gate counts churn as broken.
  - If a class passes, run it on the Book of Mormon: 7,126 questions, 792 runs for both classes.
  - Its changes go into the parse cache only after the two-lens audit.
- (b) **Run C2 on the Book of Mormon now**, with only the builder flaw fixed: about 340 runs. C1 waits for the re-test.
- (c) **Hold.**

**Recommendation:** (a). **Why:** churn is invisible on the Book of Mormon, so the gate has to count it before any run. C1 fails once it does, and the fix is cheap next to the run itself. **Cons:** about 1,000 runs in all; scoring a named word is harder than scoring a pick; and if the re-test fails, C1 is dropped.

### m114 — [2026-12-03] Keep Mosiah 18:25 and 18:23 joined as per-verse overrides?
**The ask.** Under m108 V2, neither verse joins by rule. Both split in every variant: 18:23 "that they should observe the sabbath day, / and keep it holy" by size, and 18:25 "to teach the people, / and to worship the Lord their God" by a parse error (a61). No source grounds joining them because they state one command or purpose. But no source ties events to lines either (Hopper p.168; Tsumura p.66), so a join is not contradicted.
- (a) Keep both on one line as overrides (lever 3): 18:25 as you approved it, 18:23 as published.
- (b) Let the rule decide: both split.
- (c) Override 18:25 only.

**Recommendation:** (a). **Why:** both are your reading, and nothing in the literature argues against it. An override records that honestly, as a judgment and not a rule. **Cons:** two hand-held lines that the rules don't explain, and every override is one more thing to maintain.

### m112 — [2026-12-03] The parse's purpose-clause call is unreliable: fix it with AI questions, send it to review, or accept it?
**Measured** (readers-bofm d643946, `readers-bofm/2-evidence/w57d-purpose-call-on-gold-2026-12-03.md`, against the PPCEME hand-parsed purpose marks).
- **Any trailing purpose clause, any verb:** precision 56%, recall 47% on the AV; 49% and 62% on Tyndale.
- **Finite "that … may/might":** recall 15% on the AV. Stanza reads them as complements or parataxis.
- **BOFM-R7's motion-verb test** (`readers-bofm/5-machinery/scripts/seam_sim.py` r7_site) is more precise (80%) but finds only a quarter (24%).
- **In a hand check of 30 disagreements,** 17 were Stanza wrong.
- **BoFM:** Mosiah 18:3, 18:25 and 18:31 are purpose clauses the parse reads as complements.

**Options.**
- (a) Add a fifth AI question type, C5 "purpose or complement?", to the lever-2 trial after C1/C2, with the same gate. The test has at most about 1,390 clauses in the AV+Tyndale gold, so at most about 140 runs at 20 per call with two readers (estimate). A Book of Mormon run would need its own approval.
- (b) Send unsure purpose sites to your review instead. There is no AI spend, but many verses.
- (c) Accept the parse's call. Where it misreads a purpose as a complement, the complement bar usually keeps the line whole anyway.

**Recommendation:** (a), but only if a free measurement first shows real line changes. readers-bofm will flip the call at the BoFM purpose sites and count the lines that move. **Why:** a misread mostly matters where a21's split exceptions apply (a series of purposes, as in 18:25, or a wider scope), and under w57 (d), if ruled. If few lines move, (c) costs little. **Cons:** a wait, and the count depends on the same parse.

### m110 — [2026-12-03] Does hand-parsed period gold reopen the BoFM parser-training route?
**Measurement in (readers-bofm c013e2e, `readers-bofm/2-evidence/m109-ppche-stanza-measurement-2026-12-03.md`).** Stanza was run as the edition runs it, against PPCHE gold: 556k tokens.
- **Head attachment:** AV 1611 84.6%, Tyndale 81.4%, Early Modern 78.5%, Late Modern 80.9%, Middle English 52.8%.
- **On the AV, coordination is the weak spot:**
  - shared-subject clause conjunct 83%;
  - own-subject clause conjunct 67%;
  - any conjunct 64%;
  - a series with every member right 42%;
  - parataxis 45%.
- **These are lower bounds.** In 30 hand-checked AV disagreements, 14 were Stanza wrong, 11 gold or convention, and 5 ambiguous.
- **Repairs tested on the gold.** Blanket conj flattening breaks more than it fixes (AV 77 fixed, 110 broken). Moving a verb conjunct hung on a noun to the nearest verb is a small net gain in every period (AV 13/6).

**Revised recommendation: (b) for now.** The gap is concentrated in coordination and series, then speech and parataxis. That points first to gold-tested targeted repairs and AV/Tyndale worked examples for lever 2: 148k hand-parsed tokens, in register. Fine-tuning would have to beat those on the same gold, then pass the blind gate. Revisit if the targeted repairs plateau.
**The ask.** The route is closed. A parser trained on PCEEC letters lost to Stanza 21–6, and the record says not to reopen it "without genuinely new *real in-register* gold" (atu-settled-routes; _north_star.md). m109 brings in PPCHE: hand-parsed Middle, Early Modern and Modern British English, including the 1611 Authorized Version and Tyndale. That may meet the condition.
**Options.**
- (a) Decide after m109's measurement. If Stanza's error on the AV and EModE gold is large in the constructions that break BoFM lines (coordination, series, frames), try fine-tuning on PPCHE gold. It must pass the same blind two-adjudicator gate that closed the route.
- (b) Keep the route closed. Use PPCHE only to measure, to supply worked examples for lever-2 corrections, and to mine repair classes.

**Recommendation:** (a), decided on the measurement, not now. **Why:** the route closed for want of in-register gold, and this is the first such gold we've had. **Cons:** a large build. The AV is in-register for the KJV-style passages only, so the gate must sample narrative and sermon verses too.

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
