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
  (next: **m114**).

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
- **m106**: two members joined by *and* under one governor stay on one line when each is short (Marschall 2024, 153, "grouped by two"; w60, "decided by size"). This follows Stan's approval of the Mosiah 18:25 layout ("yes, this looks much better"). The bound is calibrated by readers-bofm (5, 6 or 7 words), taking the finest setting that holds every anchor (m92). Enters framework §2 step 3 as an `[ours]` weight once the calibration has run. **Two-lens audit (2026-12-03): both FAIL the build.** It joined independent sentences (3 Ne 11:22, 15:17), the last member of a series (1 Ne 2:4, 2 Ne 26:5), clauses with their own subjects (1 Ne 22:14), and pushed 62 breaks to worse places (1 Ne 7:8, 16:23). It is off until readers-bofm's structural fixes pass. m107 ruled (a). **Second two-lens audit (2026-12-03, rebuild 6a4dddc): both FAIL again.** The earlier failures are fixed, and the displacement veto holds (165 verses, one break removed each, no word touched). But 97 of 168 joined lines carry more than the pair, up to 29 words, so independent clauses get fused (1 Ne 1:6, Mosiah 9:3, Jacob 1:5). Six "and also" members are joined (1 Ne 3:3, Alma 5:10). A hidden subject under "behold" slips through (2 Ne 27:3), and a misparsed series is taken as a pair (3 Ne 18:9). The anchor 18:25 is still split, pending a61. Fixes sent to readers-bofm: the joined line must be exactly the pair; the members must be adjacent; subjects are checked over the whole subtree; "and also"/"yea, and" members stay apart; a misparse guard; stronger calibration. The scope questions are in m108. Off until a third audit passes. **Rounds 3–4 (readers-bofm c9500e1, e3b95fa):** atomicity PASS. Over-merge failed only on hidden three-verb series, and round 4 removes exactly those 4 joins (verified by diff: 6,604 verses, 4 differ). The build passes; N=6 gives 52 joins. **The default stays off until m108's literature pass reports**, because its finding may reshape the rule.
- **m90**: already closed by Stan's ruling of w46 (a′) (commit ffcd661). It is not reopened, since backward containment can only remove breaks. Its reach is fitted to m92's target.

## Open

### m113 — [2026-12-03] OK the validator re-baseline so the approved ship can commit (a7)?
**The ask.** You approved the ship ("ship the preview version; it's an improvement"). a7 forbids re-baselining the validators until a per-violation set-diff explains every change. readers-bofm has built it (`readers-bofm/2-evidence/ship-w37-violation-set-diff-2026-12-03.md`).
- **Most rises are the intended change.** Old checkers encode the pre-w37 rules: BOFM-R29 flags every line opening "to + verb", including your approved 18:25 "/ to teach the people", and the participle checkers flag the w60 releases.
- **The grammar checkers were read one by one.** Two real errors are fixed: 2 Ne 2:6 and Alma 8:1. 1 Ne 8:27 "had come at / and were partaking" stays, listed for a later class fix.
- readers-bofm's safety check blocked the re-baseline without your explicit word. It is held, not done.

**Options.** (a) OK: re-baseline from the set-diff, and the ship commits. (b) Hold the ship.
**Recommendation:** (a). **Why:** a7's condition is met, and you have already approved the ship. **Cons:** the new baseline accepts the old checkers' rises as intended. A checker that encodes a retired rule keeps firing until it is rewritten or retired, which is w65's question.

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

### m108 — [2026-12-03] How far does m107's guard reach? (three parts)
**Status (2026-12-03): held for a literature pass, at Stan's request.** Stan: *"it feels like there is definitely 'something there' to these paired verbs, but i'm nervous to commit to it if we can't define it/find it in literature (perhaps we need to do some searches and bring more in?)"*. The search is with atu-nlp-wiki: verbal hendiadys, pseudo-coordination, serial verbs and the macro-event property. Rule after it reports.
**Literature verdict (atu-nlp-wiki 94b99da; w63, open for Stan): no source sorts the cases.**
- Against the reason for 18:16: Quirk §13.23 (p.930) and Langacker p.484 treat a result link as *integration*.
- Givón-1995 p.36 gives a tendency, not a rule: split when the second verb repeats its auxiliary or subject, or shifts tense, aspect or mood. It reads off a parse and sorts 7 of the 9 cases.
- The macro-event property sorts none: "coordination lifts the MEP".
- Pawley (2008) shows one intonation unit holding several events.
- Only coherence relations name the reason (Kehler 2002, Result versus Occasion/Resemblance), and that book is unread and paywalled.
- Correction: 1 Ne 17:37 ("raiseth up … and destroyeth") is a contrast, not a result.

**Sweep complete (atu-nlp-wiki a203b5c, f7534ab; `atu-nlp-wiki/wiki/seam.md`, "What the paired-verb literature gives (w63)", s59–s63).** Twelve works, plus Givón 2001 vol. II.
- **No source makes "one event" a test.** Haspelmath p.306 and Pawley p.197 reject it as untestable. Hopper p.153 calls it "often difficult to apply".
- **Grounded join weight: a closed class of bare first verbs,** mostly motion and posture. English: go, come, come up, stand there, sit around, try and (Hopper p.151; de Vos p.43). Hebrew: 5–8 verbs (Lillas p.255).
- **Grounded two-event signs, all parse-readable:**
  - a re-mentioned subject or auxiliary, a negated second verb, or a change of tense (Kehler pp.138–139);
  - any phrase between *and* and the second verb (de Vos p.29);
  - an argument or adjunct of one verb only (Andrason p.27).
- **No source ties events to lines.** Hopper p.168 has one pair spread "over two prosodic periods", and Tsumura p.66 has Ps 2:4, a hendiadys split across two lines.
- **What it means for each part:**
  - **Part 1:** nothing grounds the command/purpose carve-out. By the signs, 18:23 and 18:25 are two events each (a repeated *to*, separate objects). The 18:25 join is your reading, `[ours]`.
  - **Part 3:** grounded as (a). A motion verb with a phrase of its own is not pseudo-coordination (de Vos, Andrason).
  - **Part 2:** the signs count "conceived and bare a son" as two events. Since no source ties events to lines, that alone does not force a split.

**Direction pending simulation:**
- Part 1 (b). If you want 18:25 and 18:23 kept joined, record them as overrides (lever 3), not as a rule.
- Part 2 (b).
- Part 3 (a).

**Simulation in** (readers-bofm f58563b, `readers-bofm/2-evidence/m108-paired-verb-variants-2026-12-03.md`; read-aloud band, preview only). Every variant only removes breaks.

| Variant | Lines | Verses joined |
|---|---|---|
| Rule off | 25,545 | — |
| V0: as ruled today | 25,475 | 70 |
| V1: closed class + size bound, no forced split | 25,406 | 135 |
| V2: V1 + m107's forced split | 25,475 | 68 |

- **18:16** is split in all three. The size bound does it alone, because "they were baptized in the waters of Mormon" is 7 words, over N=6.
- **1 Ne 17:37**, your m107 split, **joins under V1.** So the forced split is still needed.
- **1 Ne 8:16 and Alma 1:11** split only in V2. That is part 3 (a).
- **18:25** is split in all three, but this is a parse error: the parse pairs *gather* with *worship* (a61). 18:23 is split by size.
- V0 needs a re-audit: a bug fix added 18 joins since the audited 52.
- The two-event-sign column in the evidence file under-reports. Its "one-only" test compares relation types, so two verbs that each have an object show no sign. 1 Ne 17:37 is an example. The signs feed no rule, so the line counts are unaffected.

**Recommendation: V2.**
- Part 1 (b): 18:25 and 18:23 become overrides if you want them joined.
- Part 2 (b).
- Part 3 (a).

**Why:** V2 keeps all of your case rulings (18:16 and 1 Ne 17:37 split, 1 Ne 8:5 joined). Its join is the one class the literature defines.

**Cons:**
- The forced split rests on your m107 reading. The literature does not tie events to lines.
- V2 splits two published lines, 1 Ne 8:16 and Alma 1:11.
- It is a join rule, so it needs the two-lens audit before it goes on.
**Part 1: a command or purpose.**
**The ask.** m107 (a), as worded, never joins two verbs that each carry a complement. That also splits two lines of yours:
- Mosiah 18:25, the layout you approved and m106 is built on: "to teach the people, and to worship the Lord their God" (*teach* and *worship* each take an object). It hasn't shown yet only because 18:25 waits on the a61 parse repair.
- Mosiah 18:23, published: "that they should observe the sabbath day, and keep it holy". readers-bofm 6a4dddc reports that the guard splits it at any size bound.

Your reason for 18:16 was "a happened, and resultant b happened": two events. 18:23 and 18:25 state no events. Each pair is the content of one command or one purpose: what they should do, what the day was for.
**Options.**
- (a) The guard applies to events that happened: indicative predicates such as 18:16 and 1 Ne 17:37. A pair that is the content of one command or one purpose (under *should*, a *to*-infinitive, or a command's *that*-clause) joins under m106's size bound. 18:23 and 18:25 join; 18:16 and 1 Ne 17:37 still split.
- (b) Keep m107 as worded. 18:23 and 18:25 split, which reverses your 18:25 approval.

**Recommendation:** (a). **Why:** it follows the reason you gave for 18:16, and it keeps both lines you approved. **Cons:**
- It gives fewer splits than (b).
- The line is `[ours]`. atu-nlp-wiki w61 (c0feeb1) found no source that draws it. By newness (Chafe-1994 p.118, p.110), 18:16, 18:23 and 18:25 each hold two new ideas. Quirk §13.52 Note [a] treats every shared-subject pair as one clause. So the ruling rests on your ATU reading: 18:16 split, 18:25 joined.
- It is a join rule, so it needs the two-lens audit before canon. Commands such as "repent and be baptized" would join too.
**Part 2: a bare first verb, then a resulting event.** (Over-merge audit of readers-bofm 6a4dddc, 2026-12-03.) m107 blocks a join only when *both* verbs carry a complement. So "had been taken / and were cast into prison" (Hel 9:9) and "were pacified / and did humble themselves before the Lord" (1 Ne 15:20) still join, although each is your 18:16 shape: a happened, and resultant b happened. (a) The guard also blocks when only the second verb carries a complement. (b) Keep the both-verbs wording. **Recommendation (revised 2026-12-03): (b).** The round 3 over-merge audit lists 15 verses in this class. Your published lines keep every one checked on a single line: "And I looked and beheld a tree" (1 Ne 11:8 and four more), "she conceived and bare a son" (2 Ne 18:3), "as oft as they repented and sought forgiveness" (Moroni 6:8), "the prophets mourned and withdrew from among the people" (Ether 11:13), Hel 9:9. Most read as one act. **Cons of (b):** Hel 9:9 "had been taken and were cast into prison" stays joined, although it fits your 18:16 reason.
**Part 3: a motion or posture verb with its own complement.** The exemption joins "stood before Alma / and pled for himself with much boldness" (Alma 1:11) and 13 more pairs where both verbs carry a complement. The exemption's own anchor, 1 Ne 8:5 "came and stood before me", joins without it, because "came" has no complement. Grammar treats the first verb as near-auxiliary only when it is bare or nearly so (2-evidence/motion-verb-coordination.md). (a) The exemption holds only when the motion verb has no complement of its own; otherwise the guard applies. (b) Keep the exemption unconditional, as ruled. **Recommendation (revised 2026-12-03): (b).** The round 3 audit lists 8 verses in this class, and your published lines keep each on one line: "they did come unto me and partake of the fruit also" (1 Ne 8:16, 8:18), "angels came down out of heaven and ministered unto them" (Hel 5:48), "the king stood forth among them and administered unto them" (Alma 22:25), "he stood before Alma and pled for himself with much boldness" (Alma 1:11). Grammar reads these as pseudo-coordination: the motion verb sets the scene for one act (2-evidence/motion-verb-coordination.md). **Cons of (b):** fewer splits; Alma 1:11 stays joined.
**w61 (final, c0feeb1):** no source separates any of the three parts, so each is your reading. **Net recommendation:** part 1 (a), parts 2 and 3 (b). This keeps every line you have approved or published, and splits only where you split (18:16, 1 Ne 17:37).

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
