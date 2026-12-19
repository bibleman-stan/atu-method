# BoFM gates run 2026-12-05 after the second-pass fold

Filed by atu-method. Two-lens gates (over-merge and atomicity, one agent each per packet). Every packet carries one planted decoy per lens, and a lens that does not REJECT its own decoy voids its packet. Release needs both lenses to ACCEPT; REJECT holds the verse with an engine class; DOUBT keeps the published lines (m41). Verdict reasons are in the workflow journals (local; they quote Skousen, which stays out of git). Verse ids are book c:v as the hold list writes them.

## 1. Held verses the fold added or changed (wf_58138618-fe7)

The first Stage B gate (wcqetton6) judged the build before readers-bofm 6896f73 folded the second pass. 19 held verses differ on the new build: 15 newly held, 4 changed.

- **Released (11):** 1nephi 13:17, 3nephi 16:4, alma 32:12, alma 43:26, helaman 1:17, words-of-mormon 1:13, ether 13:11, ether 13:21, mormon 3:7, mormon 4:4, mosiah 2:24. Mosiah 2:24 is Stan's line.
- **Held (7):** 3nephi 20:41, alma 58:15, mormon 3:4, 1nephi 19:24, 1nephi 7:6, alma 52:19, ether 15:17.
- **Kept, doubt (1):** 4nephi 1:14.

## 2. SEAM_LINEEND_LONE (wf_f3360869-b50; switch on against the default build, readers-bofm 28e00f7)

- **Cleared (6):** 2nephi 28:21, 2nephi 30:4, alma 39:17, alma 58:34, helaman 10:4, helaman 2:8.
- **Held (1):** moroni 1:3. Both lenses accepted; atu-method overruled on {FW-KEEP-SCOPE} (w130): the switch lifts the lone *whithersoever* but the engine then breaks before the trailing adjunct *for the safety of mine own life* below the outer bound. Ledger W130_TRAILING_ADJUNCT_JOIN. The atomicity prompt lacked w130 and now names it.

## 3. SEAM_CONJ_CLAUSE (wf_cfd3c74b-1aa, then wf_95467e5d-816)

Run 1 had a void packet (its over-merge lens answered DOUBT on its decoy) and ran under the atomicity prompt without w130. Run 2 re-gated that packet and every verse run 1 cleared, with the amended prompt and new decoys; it governs those verses. It moved four run-1 releases out (Alma 33:10, Jacob 5:4, Mosiah 11:19, Mosiah 12:12).

- **Cleared (52):** 1nephi 13:29, 1nephi 15:20, 1nephi 1:6, 1nephi 20:20, 1nephi 4:2, 2nephi 1:9, 2nephi 24:2, 2nephi 28:5, 2nephi 32:4, 3nephi 11:22, 3nephi 14:13, 3nephi 14:25, 3nephi 14:27, 3nephi 17:15, 3nephi 18:13, 3nephi 18:32, 3nephi 18:8, 3nephi 1:19, 3nephi 20:41, 3nephi 28:10, 3nephi 2:10, 3nephi 6:4, 3nephi 7:13, 3nephi 9:16, 4nephi 1:40, alma 10:24, alma 19:18, alma 19:30, alma 19:33, alma 22:19, alma 30:6, alma 30:9, alma 3:3, alma 51:6, alma 60:12, ether 14:2, ether 15:17, helaman 16:2, helaman 16:8, helaman 9:13, jacob 7:26, mormon 8:41, moroni 7:38, mosiah 11:27, mosiah 21:15, mosiah 25:13, mosiah 29:12, mosiah 29:47, mosiah 2:10, mosiah 3:18, mosiah 8:8, omni 1:26.
- **Rejected (18):** 1nephi 17:52, 1nephi 20:5, 1nephi 3:25, 2nephi 15:14, 2nephi 28:22, 2nephi 33:10, 3nephi 19:27, alma 14:22, alma 33:10, alma 34:13, ether 13:11, ether 7:4, jacob 3:6, mormon 5:15, mormon 5:24, mosiah 10:13, mosiah 12:12, mosiah 19:6.
  - Breaks before a conjunct with no subject of its own: 1nephi 17:52, ether 7:4, mormon 5:15, alma 34:13, mormon 5:24 (ledger CONJ_CLAUSE_SUBJECTLESS_BREAK).
  - A pair whose verbs each carry a complement is joined (m107 not applied): 2nephi 15:14, 2nephi 28:22, mosiah 19:6, alma 33:10, jacob 3:6 (ledger FOLD_EXPOSED_ENGINE_MISREADS (a)).
  - Parse items: 2nephi 33:10 (vocative read as subject), mosiah 10:13, 1nephi 20:5.
  - Single cases: 3nephi 19:27, alma 14:22, ether 13:11, 1nephi 3:25, mosiah 12:12.
- **Kept, doubt (17):** 1nephi 3:15, 1nephi 3:29, 1nephi 4:28, 3nephi 14:6, 3nephi 15:9, 3nephi 26:16, 3nephi 8:1, alma 22:18, alma 31:38, alma 32:33, alma 48:15, enos 1:13, ether 12:25, jacob 5:4, mosiah 11:19, mosiah 14:4, mosiah 20:21.
  - 1nephi 3:25 and 1nephi 4:28: w83 against FW-BAR-COMP's coordinated-complements sentence, filed by the wiki as w140 for Stan.
  - 1nephi 3:29 with mosiah 12:12: the two runs split on *and this because of …*, so it is one class question (readers-bofm's item (6)).
  - 1nephi 3:15: an oath pair split inside a w137 frame join.
- 3nephi 20:41 and ether 15:17, held in section 1 because the default build joins their clauses, come out right with this switch on.

## What these runs taught the gate

- A lens accepted a break that a ruled keep-weight forbids, because its prompt listed only the bars. The prompt now names {FW-KEEP-SCOPE}; any gate prompt must carry the keep-weights as well as the bars.
- A decoy that joins a whole verse can be partly licensed by the canon (2nephi 8:10 removed a barred break as well), so a lens may fairly answer DOUBT. A decoy must be unambiguous; the void rule stood and the packet was re-run.

## 4. Stage B: every verse held after the first UD fold (wf_b4276e6c-a50, then re-checks)

Both lenses on 36 packets (every decoy rejected). Because the atomicity prompt then lacked {FW-KEEP-SCOPE}, every verse both lenses passed was re-checked by the atomicity lens with the amended prompt (wf_9981cd73-133, 17 packets, decoys rejected); it moved 11 out (Mosiah 15:24 and Alma 37:2 on w130 among them) and doubted 32. Five verses missing a lens verdict were re-run (wf_bb9935ba-b85, wf_83e427ac-9ec).

- **Cleared: 711** (1 Ne 4:17, Stan's m132 line, among them). Released only where the lines at readers-bofm HEAD equal the lines judged (`release_match.py`, calibrated on Mosiah 2:24 changed / 1 Ne 1:2 unchanged); anything changed since the gate comes back to be gated.
- **Held, rejected: 637**, each with the engine class its lens named. **Kept, doubted: 267.** 711 + 637 + 267 = the 1,615 gated.
- Found on the way: readers-bofm HEAD d8e4007 fails its own calibration (SEAM_LINEEND_LONE's 2 Ne 30:4 must-find still asserts the pre-ship published line); re-anchor before the release build.

## 5. The merged batches at readers-bofm 91fa6c4: CONJ_CLAUSE, W48_CLAUSE re-gate, M107_SPLIT + W141, OUTER_ATU (wf_cbf1e620-542, wf_a5a3ea51-820, wf_9dcfbaa5-595, wf_4bf0cced-c16, wf_648a0a2c-724)

Each set was judged against the default build at the same commit, both lenses per packet, two decoys per packet; no lens missed its decoy.

- **A, SEAM_CONJ_CLAUSE (class (a) + w140):** cleared 56, rejected 13, doubted 5, Alma 51:6 without a verdict. Five of its rejects are m107 pairs it joins on its own (2 Ne 15:14, 2 Ne 28:22, Jacob 3:6, Mosiah 19:6, Alma 33:10); **C** (SEAM_M107_SPLIT + SEAM_W141, judged against A's build) restores all five, so A and C ship only together. C: cleared 28, Alma 62:51 rejected (a result *so that*, outside w141's purpose / *lest* / *except* frame), Mosiah 21:31 and 21:32 doubted.
- **B, SEAM_W48_CLAUSE with its five fixes:** cleared 166, rejected 38, doubted 21. The rejects fall in five shapes: a clause conjunct with its own subject joined (Helaman 11:21, 3 Ne 20:35, Ether 2:22, Moroni 7:36); a gapped conjoin with two remnants joined as a phrase (2 Ne 17:8, Mosiah 21:9, Alma 1:20, Alma 41:5); a series of three joined unlike (Mosiah 15:22, Alma 31:37, 3 Ne 19:2, 3 Ne 19:27); m107 pairs joined (Jacob 3:6, 1 Ne 8:22, whose *come forth* is not bare); pseudo-coordination or a short pair split (Jacob 5:70, Mosiah 1:18, Mosiah 24:7, Helaman 9:6).
- **D, SEAM_OUTER_ATU + SEAM_PARA_FRAME + SEAM_GAP_FLOOR:** of the verses D changes, those on its outer-review list keep their published lines at publish (readers-bofm's probe e65c9a6: 1 Ne 2:5 kept, non-review changes reach the text); the rest were gated: cleared 32, rejected 25, doubted 11. Most rejects are past-the-bound splits that do not leave two complete ATUs: before a trailing phrase (2 Ne 3:24, Alma 35:15, Ether 13:18), inside a pair or series (Helaman 9:10, Mormon 2:8, 2 Ne 31:21), between a frame and its clause (1 Ne 15:11, Alma 34:33, Helaman 14:20). FW-SIZE-OUTER allows the split "only at a licensed, guarded seam where both parts predicate and close"; OUTER_ATU's test does not enforce that yet.
- **Together:** with all twelve switches on, a verse is released only where its lines equal a set's cleared lines; nine verses change only in combination and were gated as one packet (cleared 6, among them 1 Ne 4:36 and Alma 26:25, w141's must-joins; Mosiah 23:14 rejected, a w86 participle seam the except-clause rule must not reach; Alma 32:19 and Alma 3:14 doubted). **Released: 220. Held at the published lines: 78.** List: `bofm-gate-2026-12-06-release.json`.

## 6. Released verses still held by the UD fold (wf_232cfa1f-f17)

My section 5 gate judged the default build against E. A verse the fold still holds was therefore never judged against its published lines, since the fold's own change sat in the default. 90 released verses are fold-held. In 38 of them, E's lines equal the published text, so the hold is lifted with no line changed. The other 52 were gated, published v5 against E: cleared 16 (1 Ne 1:8 "in the attitude of singing and praising their God" among them), rejected 28 (2 Ne 20:7's three main clauses joined; Enos 1:13 a w93 review case joined automatically), doubted 8. The rejected and doubted verses stay held. Lists: `bofm-gate-2026-12-06-release.json`, `fold_held_followup`.

## 7. The two fix branches: outer-split 6af03b9 and gate-misreads a3ec128 (wf_757474e8-bae, wf_9274a121-bc1, wf_e32f6acf-568)

Both branches were built from main's data, with the twelve shipped switches on in every build. Each lens caught its planted decoys in every packet. Three gates ran:
- **outer-split** against base: 16 verses. 328 more go to review and keep their published lines.
- **gate-misreads** at default flags against base: 19 verses.
- **SEAM_ORPHAN_GAP + SEAM_PSEUDO_COORD** on that branch against its default: 49 verses.

**Release rule.** It is chained from the published text. A verse is released only if every step from v5 to the branch build is unchanged or released by both lenses. The first step (v5 to base) passes only where base equals v5, or where the verse is on the twelve-switch release with E's lines. A verse whose base change comes from the UD fold or the switch gate's holds stays held by that list (calibration: 2 Ne 15:20 must be held, 1 Ne 21:4 must be released).

The chaining fixes a gap in section 5's method. The ORPHAN_GAP gate released 2 Ne 15:20 against the base build, but the base had already joined the published break before *and good evil*, and nothing had judged that join.

**Released** (lists in `bofm-gate-2026-12-06-branches.json`):
- outer-split (5): 1 Ne 16:17, 2 Ne 8:16, Alma 13:13, Alma 14:8, Hel 7:5.
- gate-misreads at default (2): Mosiah 23:24, 3 Ne 9:14.
- with ORPHAN_GAP + PSEUDO_COORD (19): 1 Ne 21:4; 2 Ne 4:11, 8:8, 12:4, 13:25, 16:11, 20:27, 23:22; Mosiah 23:24; Alma 40:23, 41:4, 57:11; Hel 6:10; 3 Ne 9:14, 13:25, 20:19, 27:2; 4 Ne 1:5; Ether 7:7.

**Rejected or doubted by the lenses** (held):
- **outer-split:** 2 Ne 25:8 (a *for* clause joined); 2 Ne 26:20 (an object pair split); Alma 1:27 (a 3+1 series); Moroni 7:27 (a trailing *because* clause joined: m119 (a) lifted that join); doubted Alma 52:17 and 58:24.
- **gate-misreads:** Alma 36:26 (duo + 1 series); Alma 48:15 (*or in other words* joined back); Mosiah 7:8 (an m107 pair joined); Mosiah 10:13 (orphan gapping misread, *and all this*); Ether 3:2 (a pair split inside a content clause); Ether 13:11 (M119 R3 reads *are they* as an inverted operator, so a21's reason join fires; readers-bofm's own note found this); doubted Jacob 7:26, Mosiah 17:17, 23:14, Hel 4:13.
- **ORPHAN_GAP + PSEUDO_COORD:**
  - The widened remnant test fires where only one constituent has a counterpart: 1 Ne 15:13, 2 Ne 20:25, Mosiah 12:12, Ether 3:14, Hel 11:13. It also fires on a coordinated adjunct pair that is not gapped (Alma 5:1) and leaves a lone subject member, *and the calf* (2 Ne 21:6).
  - 3 Ne 25:6 splits *come / and smite*.
  - Doubted: PSEUDO_COORD inside a longer chain (1 Ne 1:11 *came and stood*, 1 Ne 17:7 *arose and went*), whose reach beyond a pair is `[ours]` by readers-bofm's record; 2 Ne 13:5.
  - In the switch build, 2 Ne 15:20 still joins *and good evil* while it breaks before the other two gapped conjoins. That is an under-fire to fix with the over-fires.

**Assertions readers-bofm asked to confirm on outer-split:**
- Mosiah 7:1 breaks at "/ for his people had heard nothing", in review.
- Mosiah 25:13 is the same in base, outer and v5.
- 2 Ne 9:15 goes to review, so it keeps its published lines.

**Reversal, 2026-12-06 (section 5, gate B):** the reject of 1 Ne 8:22 (*come forth* not bare) applied FW-WT-PAIR's sentence as written then, which was stricter than m108 V2 as ruled. The canon now reads "nothing of its own … but a particle or adverb" (atu-nlp-wiki e8f5fd5, audited). 1 Ne 8:22 is to be re-gated, and SEAM_PAIR_BARE is retired.

## 8. Main 934b404: CONJ_CLAUSE (c) from inside the line, and even-slot 2f9c03b's SEAM_EVEN_SH (2026-12-06)

atu-method built main 934b404 (default) and even-slot 2f9c03b (SEAM_EVEN_SH off, on) itself and judged each changed verse against v5-published, one step. Two lenses (over-merge, atomicity) ran in parallel on nine items, two of them planted decoys (Mosiah 4:23 joining two independent clauses; Mormon 4:18 splitting a passive from its *by*-agent). Both lenses rejected both decoys.

| Verse | Over-merge | Atomicity | Result |
|---|---|---|---|
| Alma 52:36 *and the remainder of them, being much confused, / knew not* | ACCEPT | ACCEPT | release (a subject no longer ends a line alone, FW-SEAM-SG-RETIRED) |
| 1 Ne 17:41 *and because of the simpleness of the way, or the easiness of it, there were many who perished* | ACCEPT | ACCEPT | release (the frame's two members kept together with the main clause) |
| Ether 2:17 *and the door thereof, when it was shut, / was tight* | ACCEPT | ACCEPT | release (atomicity caveat: if m105's aside must be on the subject, the line is one of 11 words; the published layout is barred either way) |
| Alma 14:28 *every soul within the walls thereof, save it were Alma and Amulek, was slain* | ACCEPT | ACCEPT | release (repairs a cut noun phrase inside a subject, FW-BAR-NP; equals the v4-editorial hand-pin) |
| Hel 8:25 *and even at this time, / instead of laying up …* | ACCEPT | REJECT | keep published (atomicity: an interrupting *even*, a2's break under w149 (c)) |
| 3 Ne 29:4 *and behold, at that day, if ye shall spurn at his doings / he will cause …* | ACCEPT | DOUBT | keep published; both lenses: the protasis is still cut from its apodosis (FW-KEEP-JD), and the conforming layout is one 21-word line. Engine item. |
| Alma 48:15 (HEAD splits at *that by so doing /* and *of God / that he would prosper*) | REJECT | REJECT | keep published |
| 3 Ne 2:18 (joined, 24 words) | not gated | not gated | review, published kept: 43 syllables (pronouncing; three words by fallback), past the outer bound with no seam where both parts close (FW-SIZE-OUTER); the 25-word proxy let it through |

**SEAM_EVEN_SH:** its four changes are new breaks below the bound before clause-final *even as* similes (2 Ne 27:3, Mosiah 12:3, Mormon 4:18, Ether 15:22). Held, not gated. FW-SEAM-SH opens no break there on its typing alone, and w149 (c) withholds a2 from a clause-final empty-slot *even*. Whether *even as* + a noun phrase is a phrase or a reduced comparative clause went to atu-nlp-wiki.

The packet stayed in a local temp folder (not tracked).

## 9. Gate-misreads cfe138f: SEAM_ORPHAN_GAP + SEAM_PSEUDO_COORD, and the 1 Ne 8:22 re-gate (wf_610efd29-24e, 2026-12-06)

atu-method built cfe138f twice, default and with both switches on (ORPHAN_GAP needs PSEUDO_COORD: with ORPHAN_GAP alone, 3 Ne 25:6 splits *come and smite*). Items: every read-aloud verse where the two builds differ, plus 1 Ne 8:22 (SEAM_PAIR_BARE retired; held on switch-gate-held for this re-gate). 16 verses where the switches put the default's change back to v5 ship nothing and were not gated. 38 verses were judged against v5-published, whole verse, in five packets. Each packet carried two planted decoys, built mechanically: a line opening *And it came to pass* joined to the line before (over-merge), and a line cut after *of* (atomicity). Both lenses rejected both decoys in every packet.

**Released (ACCEPT from both lenses), 33:** 1 Ne 1:11, 8:22, 16:23, 17:7, 18:7, 21:4; 2 Ne 4:11, 8:8, 12:4, 13:25, 15:20, 15:28, 16:11, 20:27, 23:22; Alma 3:23, 7:15, 14:20, 31:14, 40:23, 47:3, 53:1, 57:11, 58:2, 59:8; Hel 6:10; 3 Ne 1:11, 11:15, 20:19, 27:2; 4 Ne 1:5; Ether 7:7; Mosiah 22:3. The pseudo pairs follow FW-WT-PAIR's w150 (a) (a pseudo pair is one member of a chain of three or more; 1 Ne 1:11 and 3 Ne 27:2 are its named cases); the gapped-conjoin splits follow FW-SEAM-SA's elliptical clause with two remnants (2 Ne 15:20, 1 Ne 21:4, Hel 6:10).

| Verse | Over-merge | Atomicity | Result |
|---|---|---|---|
| Mosiah 3:5 | REJECT | DOUBT | review, published kept: the default build joins line 1 to 38 words, past the outer bound, with an open S-a seam before the postponed *that* clause (w120) still in it; it also joins the participle *working mighty miracles* to *go forth amongst men*. The published *the Lord Omnipotent / who reigneth* is itself a cut (m105), so neither layout stands. |
| Mosiah 9:2 | REJECT | REJECT | keep published: *and we returned, / those of us that were spared, to the land of Zarahemla* puts the goal phrase of *returned* on the appositive's line. The reason-clause and gapped-conjoin breaks in the same item are sound and can ship apart from it. |
| Alma 44:15 | REJECT | REJECT | keep published: *Now there were many, when they heard these words* joins across the trailing *when* clause and strands *that were struck with fear* from its head. The *came forth and threw down* join is sound (w150 (a)) and can ship apart from it. |
| 3 Ne 13:25 | REJECT | REJECT | keep published: *ye are they / whom I have chosen* cuts the pronoun head from its defining relative, and *nor yet for your body, / what ye shall put on* cuts *body* from its *what* clause. The final gapped split (*and the body than raiment*) is sound. |
| Alma 58:17 | REJECT | DOUBT | review, published kept: the default build joins the frame, clause, relative and *against the time* into one line of 38 words, past the bound. Atomicity names the seam where both parts close: *… in that same place / where we had first pitched our tents …*. The *on the right / and the others on the left* split is sound. |

**Engine item.** Mosiah 3:5, Alma 58:17 and Alma 41:4 (not gated: the switches leave it as the default makes it) carry default-build lines past the outer bound. If these are verses the engine sends to review, its output there is not a layout and should not be packeted as one; readers-bofm to say which. Alma 41:4's release in section 7 was of misOP's lines, which never shipped, so it is void: the verse stays at v5.

The packets stayed in a local temp folder (not tracked).

## 10. Guard-subj c8b9e1b (SUBJ, TRAIL_BARE, RANGE, W147, W149) and w144-w146 a778cb5 (W146) (wf_80d7c458-a5c, 2026-12-06)

atu-method built both branches' scripts over main's current data, each with its switches off and on (guard-subj: SEAM_INPUT_GUARD=SUBJ,TRAIL_BARE,RANGE, SEAM_W147, SEAM_W149; w144-w146: SEAM_W144, SEAM_W146). Items: every read-aloud verse where on differs from off, judged against v5-published, whole verse. 1 Ne 20:5, Alma 19:12 and Alma 60:12 (W146) come out equal to v5 and were not gated. W144 changes no read-aloud verse. 22 verses in three packets, each with two planted decoys (over-merge: a line opening *And it came to pass* joined to the line before; atomicity: a cut after *of*). Both lenses rejected both decoys in every packet.

**Released (ACCEPT from both lenses), 17:**
- SUBJ, all nine of its sites (a subject no longer ends a line alone, FW-GUARD-STATUS, m105): Ether 2:9, 2:12; 2 Ne 24:18; 3 Ne 1:7, 18:25, 23:3; Alma 5:40, 42:27; Hel 9:36.
- TRAIL_BARE (a clause-final empty-slot *even* joins below the bound, w149 (c), w130): Alma 27:27, Alma 44:12, Moroni 9:10, Hel 8:22.
- RANGE (a verb-hung *from … to* range joins, w147 (a)): Hel 4:7, Hel 6:29, 3 Ne 5:15.
- W146: 1 Ne 3:29 (*and this because of your iniquities*, w146's named appended clause).

**1 Ne 3:29's release is void** (atu-method, 2026-12-06, before it shipped): it is the same class as Mosiah 12:12 and Ether 3:14, held below, and the record already named 3:29 and 12:12 one class question. Ruled by applying FW-TEST-FWD: an appended *this* / *that* is not a remnant (a remnant "contrasts with a counterpart in the earlier conjoin"; an anaphoric pro-form stands for the whole earlier clause), and an appended *and this / that* + adverbial with no *be* is a verbless clause, which does not close under the copula working default (w34). The S-a seam w146 (a) (1) types is licensed but guarded: all three keep their joined published lines. Released: 16.

| Verse | Over-merge | Atomicity | Result |
|---|---|---|---|
| Alma 19:11 | REJECT | REJECT | keep published: the range joins rightly, but the 25-word proxy then forces *she watched / over the bed of her husband*, cutting a prepositional object (FW-BAR-COMP). Engine item: OUTER_BOUND_WORD_PROXY. |
| Mosiah 2:12 | REJECT | ACCEPT | keep published: whether *even up to this time* ends its conjunct (w149 (c), joins) or interrupts with the thought resuming in *and have not sought* (a18, a2's break). The trial tagged it "a18 main thought resumes". An application of w149 (c), to the wiki. |
| Mosiah 12:12 | DOUBT | ACCEPT | keep published: the S-a licence is w146's, but over-merge doubts that the verbless *and this because of thine iniquities* closes under the guard. |
| Ether 3:14 | REJECT | REJECT | keep published: *and that eternally,* is a two-word appended piece with one remnant; it does not close. |
| Mosiah 11:16 | REJECT | REJECT | keep published: the build joins *and while they were tending their flocks*, a clause conjunct with its own subject and finite verb (S-a); no join-default reaches a trailing clause (w57). Engine item. |

The packets stayed in a local temp folder (not tracked).

**Live check, section 9** (atu-method livecheck.py vs bomreader.com after readers-bofm 5c0a47a, 2026-12-06): all 33 released verses MATCH v5. The polysyndetic validator's +8 was lag; readers-bofm taught it w150 (a) (must-not 1 Ne 1:11, must-find Alma 30:20), count 152 -> 138, no re-baseline.

## 11. W119 fast-track, w119-liken b3e0eba (BOFM-R-LIKEN + SEAM_W119) (wf_9dbc6542-132, 2026-12-06)

Stan, to atu-method: *"my ear says liken unto can't be split"* (w119 confirmed). readers-bofm's gated build (BOFM-R-LIKEN: liken forms lemmatized *like* get *liken*, verbal tags only, calibrated must-find 3 Ne 14:24, must-not Jacob 5:3's *like unto*; the repair alone changes no line) against v5, whole verses, oral band, one packet with two planted decoys (over-merge: Alma 63:8's *And it came to pass* joined to the line before; atomicity: Alma 2:26 cut after *of*). Both lenses rejected both decoys.

**Released (ACCEPT from both lenses), 3:** 1 Ne 22:8 (*wherefore, it is likened unto their being nourished by the Gentiles*); 3 Ne 14:24 (*I will liken him unto a wise man, who built his house upon a rock--*); 3 Ne 14:26, the engine's long line past the bound (m140: the published *likened / unto* is barred and no seam leaves two complete parts; both holds lift for this verse). Jacob 5:3 is not W119's (address between); it ships as Stan's pin (m142).

The packet stayed in a local temp folder (not tracked).

**Live check (2026-12-06, after readers-bofm e49b207, sw v415):** 1 Ne 22:8, 3 Ne 14:24, 3 Ne 14:26 and Jacob 5:3 (the m142 pin, all eight lines) each MATCH v5-published on bomreader.com. The modern-view swap fix that followed (0fd5cc8, sw v416) is live too: 1 Ne 8:11 *did go forth and partake* now reads *went forth and partook*.

## 12. Release train item 3: SEAM_W146 on main 3258772 (wf_2f3a3a0e-f06, 2026-12-06)

The first gated item of the m147 train. Six publishable changes (packet: readers-bofm private batch-gate packet for SEAM_W146, 2026-12-06) and two unlabelled decoys, judged by an over-merge lens and an atomicity lens, each quoting the framework verbatim. **Calibration:** both decoys REJECTED by both lenses (Mosiah 12:12 *the blossoms / of a thistle*, a cut inside a noun phrase; 1 Ne 3:29 two independent questions joined on one line).

| Verse | Edition | Change | Over-merge | Atomicity | Result |
|---|---|---|---|---|---|
| 1 Ne 3:29 | both | adds *ruler over you, / and this because of your iniquities?* | ACCEPT | ACCEPT | **release**: an appended clause, FW-SEAM-SA's named anchor; closes with *be* restored (w166 (a)); no join-default at S-a. Supersedes section 10's void (it rested on the no-copula reading w166 (a) replaced). |
| Mosiah 12:12 | read-aloud | adds *except thou repent, / and this because of thine iniquities.* | ACCEPT | ACCEPT | **release**: same class, also a named anchor. |
| Ether 3:14 | read-aloud | adds *have life, / and that eternally,* | DOUBT | DOUBT | **keep published** (m41): FW-TEST-FWD leaves this line "to the floor and join rules", and FW-RBAR-FLOOR ("a one- or two-word clause side") does not say whether the coordinator counts (3 words with *and*, 2 without). To atu-nlp-wiki. |
| 2 Ne 6:6 | silent | joins *to the Gentiles, and set up my standard to the people;* | REJECT | REJECT | **keep published**: each verb carries an object, so m107 splits; FW-WT-PAIR (2) fails on size. Engine over-join. |
| 2 Ne 20:13 | silent | joins *the borders of the people, and have robbed their treasures,* | REJECT | REJECT | **keep published**: m107 (two verbs with objects); FW-WT-PAIR (2) fails on size. Engine over-join. |
| 2 Ne 31:11 | silent | joins *Repent ye, repent ye, and be baptized in the name of my Beloved Son.* | REJECT | REJECT | **keep published**: S-b member past FW-WT-PAIR (2)'s 6 words; no join-default; the break keeps the clause default (FW-ACT, m88). Engine over-join. |

Released: 2 (1 Ne 3:29 in both bands, Mosiah 12:12). W146 ships with Ether 3:14 held at v5. The three silent-band joins need no hold: v5 publishes the read-aloud band only (readers-bofm, checked: `data/text-files/` has one published set and `build_book.py` names no silent band); they stay an engine class. Engine class W146_SILENT_PAIR_OVERJOIN (Lane B): the switch joins pair members in the silent band that m107 or FW-WT-PAIR (2) split; must-find (stay split): 2 Ne 6:6, 20:13, 31:11; must-not: the two releases above.

## 13. Release train items 4-5: SEAM_W164 and SEAM_SPEECH_ADVCL on main 3258772 (wf_5aaaae09-8b6, 2026-12-06)

Lenses read readers-bofm's private packets for each switch (read-aloud band; verses held or in the review tier excluded), plus two unlabelled decoys. **Calibration:** all four agents REJECTED both decoys (Mosiah 18:16 joined across m107's named split; 2 Ne 8:23 *I will put it / into the hand*, FW-BAR-COMP's named bar).

**SEAM_W164** (w164 (a)'s prepositional-verb list): all seven removed breaks ACCEPT in both lenses, so **release 7**: 2 Ne 6:13 (*wait / for*, a sourced bar), Alma 54:3 (*resolve / upon*, a sourced bar; the joined line is near or past the bound, and m140 lets the long line replace a barred cut after this gate), 2 Ne 8:4 (*rest for*), 2 Ne 9:47 and Mosiah 2:38, 2:40 (*awake to*), Mormon 5:11 (*sorrow for*). The join-weight verbs join below the bound under w130 / w122 (a) in any case.

**SEAM_SPEECH_ADVCL:**

| Verse | Over-merge | Atomicity | Result |
|---|---|---|---|
| 1 Ne 11:11, Hel 9:1, 3 Ne 18:36, Moroni 7:1 | ACCEPT | ACCEPT | **release** |
| Jacob 4:13 | DOUBT | REJECT | keep published: *things as they really are* — the *as*-clause qualifies *things* inside the phrase (no seam); the candidate also splits the two parallel members two ways |
| Alma 36:7 | DOUBT | REJECT | keep published: *as it were the voice of thunder* is the fixed hedge plus a verbless phrase; the switch's own *as it were* exclusion failed to fire (detector misfire); the class is atu-nlp-wiki w173 |
| Alma 36:26 | REJECT | REJECT | keep published: the listed break is sound, but the build also joins *and have tasted*, a member of a three-member series under *many* (FW-SERIES-W48) |
| Alma 36:30 | REJECT | REJECT | keep published: the added break leaves *know* at a line's end before an interrupting *as I do know* (FW-BAR-COMP; w50); the removed break before the reason clause *for ye ought to know* is taken by default (m119 (a)) |
| 3 Ne 27:27 | REJECT | REJECT | keep published: *even as I am* is the performative's elliptical content (FW-PERFORMATIVE join-default), not a free adverbial; *Verily I say unto you,* alone fails forward closure |

Released: W164 7, SPEECH_ADVCL 4. SPEECH_ADVCL ships with Jacob 4:13, Alma 36:7, 36:26, 36:30 and 3 Ne 27:27 held at v5. Engine class SPEECH_ADVCL_MISFIRES (Lane B), one must-find each.

## 14. Release train item 6: SEAM_W87B (wf_4d4696e6-dcc, 2026-12-06) — blocked, not released

Lenses read readers-bofm's private W87B packet (the six "would publish" read-aloud verses) and two decoys; both lenses rejected both decoys. Over-merge: ACCEPT 2 Ne 8:15, 2 Ne 28:4, Jacob 7:9, Hel 9:27; DOUBT Alma 31:6, Ether 4:12 (joined lines past 13 words, where the pull rises). **Atomicity: REJECT all six, on the switch itself.** FW-ACT keeps the clause default for "a break before a describing or released relative clause with its own finite verb" (anchor Alma 10:19 *well did Mosiah say, / who was our last king*): taken unless a ratified join-default or the read-aloud test joins it. FW-GAUGE: "Theory still decides which seams and bars exist and which way each leans. Skousen sets only how strongly a weight pulls", and a curve "never supplies" a motivation. W87B's −2 lean toward the join reverses w87 (b)'s direction ("A relative w47 classes as describing leans toward a break"), so it is a new join-default, which needs a ruling, not a calibration. Nothing released; the switch stays default-off.

**atu-method's error, recorded:** atu-method opened W87B_SHORT_DESCRIBING_REL as "a calibration under w87 (b), not a new rule" on Skousen's 25-of-29 joins, without reading FW-GAUGE and FW-ACT. The class goes to atu-nlp-wiki as a join-default question for Stan; 1 Ne 10:11 and 10:17 stay pins (m92).

## 15. Release train items 7-8: SEAM_W156 and SEAM_PAIR_WALK (wf_df458185-191, 2026-12-06)

Lenses read readers-bofm's private packets (read-aloud, verses held or in the review tier excluded) and two decoys; all four agents rejected both decoys. PAIR_WALK's lenses were told w171 (come/go + goal) is unruled.

**SEAM_W156** (w156 (b): *so / such … that* is a weight; below the bound the result clause joins its degree word by default):

| Verse | Over-merge | Atomicity | Result |
|---|---|---|---|
| Alma 51:13 | ACCEPT | ACCEPT | **release**: removes *so wroth / with the chief judge* (FW-BAR-ADJCOMP) and joins the result clause, about 33 syllables |
| Hel 6:17 | ACCEPT | ACCEPT | **release**: FW-BAR-CORREL's own anchor |
| Hel 1:10, 3 Ne 7:18, Ether 14:27 | REJECT | REJECT | **keep published**: the build ADDS a break before *that* inside lines of 21-27 syllables, against w156 (b)'s below-bound join default |
| 3 Ne 10:2 | REJECT | REJECT | **keep published**: the added break falls before a trailing reason phrase (w123 (a), w130 keep it joined) |

**SEAM_PAIR_WALK** (FW-WT-PAIR (1), m108 V2's bareness walk): **release 7**, both lenses ACCEPT: Mosiah 7:12, Mosiah 23:27, Alma 14:25, Alma 17:36, Alma 49:13, Hel 13:4, 3 Ne 19:15. **Keep 2 Ne 12:5** (REJECT both): *come ye / and let us walk* — the postposed subject *ye* is neither particle nor adverb, so *come* is not bare (m108 V2), and the hortative *let us* stands between *and* and the second verb; rule (2) fails on size.

Engine classes (Lane B): W156_BREAK_BELOW_BOUND (the switch adds *that*-breaks below the bound; must-find: Hel 1:10, 3 Ne 7:18, Ether 14:27, 3 Ne 10:2 unchanged); PAIR_WALK_POSTPOSED_SUBJ (a postposed subject makes the first verb non-bare; must-find 2 Ne 12:5 unchanged).

## 16. SEAM_W146_PAIRFIX cleared as v5-unchanged (Lane B class W146_SILENT_PAIR_OVERJOIN, 2026-12-06)

readers-bofm branch w146-silent 1cd5fe6 touches only `seam_sim.py` (verified by diffing the branch against its merge base with main). Its packet's read-aloud section has 0 verses; the silent band (measurement only, never published) restores the published break at 2 Ne 6:6, 2 Ne 20:13, 2 Ne 31:11 and Mosiah 20:13. Cleared on the same footing as train items 1-2 (no published line changes, so there are no lines to gate). Classification, stated so it is not mistaken for canon: the fix is an engine-interaction weight marked [ours] (w65). The series' D4 +1 survives only where FW-WT-PAIR declines the remaining pair and exclusion (2) (direct speech after a quotative frame) is the only thing that removed the series. It adds no seam, bar or lean to the framework. Release condition: packet_release_check must show v5 changed in 0 verses. It ships after a train slot opens (cap 3). Once it is on, every later gate's reach is measured against it.

## 17. Release train items 8-9: SEAM_M119_SITE and SEAM_W135 (wf_fd865091-720, 2026-12-06)

Lenses read readers-bofm's private packets (read-aloud only, with verses marked held or in the review tier left out), plus decoys X and Y. All four agents rejected both decoys. Release needs ACCEPT from both lenses.

**SEAM_M119_SITE** (m119, m121, m124: a trailing finite reason clause is an ordinary clause seam, taken by default):
- **Release (8):** 1 Ne 8:4 (Stan's flag: *I fear exceedingly because of you; / for behold, methought*), 2 Ne 24:29, Jacob 5:75, Alma 45:16, 3 Ne 27:22, 3 Ne 28:3, 3 Ne 28:7, Ether 13:11. Each adds the reason break m119 takes.
- **Keep published (8), both lenses REJECT:** 2 Ne 9:27, 2 Ne 9:33, 2 Ne 9:34, 2 Ne 13:9, 2 Ne 13:11, Alma 1:18, Alma 5:31, Moroni 8:21.
  - The switch REMOVES an m119 reason break (*Wo unto the liar, / for he shall be thrust down*, and the like). FW-ACT: "No weight, `[ours]` weight or counterforce joins at a clause seam." No ratified join-default reaches a trailing reason clause, and FW-RBAR-FLOOR does not apply (each side has 3 or more words).
  - Moroni 8:21 also cuts *and an endless torment* from its noun series.
  - Whether a verbless *Wo unto X* closes is a question m119 does not rule. The lens sent it to review, not to a join.

**SEAM_W135** (w135 (a): a heavier keep weight for a same-subject purpose infinitive; w135 (c): past the outer bound, the seam before a trailing purpose infinitive is open):
- **Release (6):** Alma 17:8 (lines equal to published), Alma 17:12, Alma 30:19, Alma 43:47, 3 Ne 1:22, 3 Ne 6:26.
- **Keep published (8):**
  - Below the bound (w135 (c) opens nothing there, and w135 (a) leans toward the join), both lenses REJECT: 1 Ne 18:18 (28 syllables), Mosiah 1:18 (20), Alma 31:26 (33; it also adds an unlisted break before *and cried, saying*), Alma 51:5 (26; *a manner to overthrow* defines the noun, FW-BAR-REL), Alma 51:17 (29).
  - Not a purpose infinitive:
    - Jacob 4:5 (DOUBT / REJECT): *it was accounted unto Abraham … to be obedient* is a postponed subject (FW-BAR-COMP), and the candidate also removes an unlisted break.
    - Jacob 4:12 (REJECT both): *attain / to a perfect knowledge* is *to* + NP. The switch adds a break that w164 (a) bars at its own anchor verse, although the published lines already carry it.
  - Split lenses: Alma 10:14 (over-merge REJECT at 34 syllables, within the bound; atomicity ACCEPT). Kept under m41.

Engine classes (Lane B):
- M119_SITE_REASON_JOIN (must-find: the 8 held verses keep their reason breaks; must-not: the 8 released).
- W135_BELOW_BOUND (the switch opens the purpose-infinitive seam below the bound).
- W135_NOT_PURPOSE (*to* + NP, a postponed subject, or an infinitive defining a noun is read as purpose).

Open question for readers-bofm: why do the published lines of Jacob 4:12, the anchor of w164 (a)'s *attain to* bar, still break there after W164 shipped? **Answered (readers-bofm, verified: `switch-gate-held.txt` line 686):** Jacob 4:12 is held (its engine line is past the bound, review list), so W164 could not reach it. It goes to the next m140 packet: past the bound, where the published break is barred and no seam is open, the engine's long line replaces the cut after the two-lens gate.

## 18. SPEECH_ADVCL misfire fix cleared as v5-unchanged; SLOT_FILLED queued (readers-bofm speech-misfires 0b070fe, 2026-12-06)

readers-bofm's branch narrows the shipped SEAM_SPEECH_ADVCL. The speech-frame bar now holds in three shapes:
- *as it were* read with the next noun as clause head (Alma 36:7);
- an elliptical *as*-clause with a bare *be* (Jacob 4:13, 3 Ne 27:27);
- an *as*-clause before the frame verb's own content clause (Alma 36:30).

Those four now build as v5, which is what section 13's lenses held. The packet's read-aloud "would publish" list is exactly the four already released and live (1 Ne 11:11, Hel 9:1, 3 Ne 18:36, Moroni 7:1), so the published text does not move. Cleared on the footing of sections 16 and 1-2. Release condition: packet_release_check shows v5 changed in 0 verses.

The four still sit on switch-gate-held; lifting their holds is a later step.

readers-bofm's correction is recorded: Alma 36:26's *and have tasted* join comes from the default engine (the gate-misreads fixes, section 7), not from SPEECH_ADVCL, and section 13's REJECT stands on it. New class DEFAULT_SERIES_MEMBER_JOIN (FW-SERIES-W48).

SEAM_SLOT_FILLED (class COMPLEMENT_BAR_SLOT_FILLED) is built, default off. It would publish 3 Ne 15:23 and 3 Ne 17:2, and its must-find is 1 Ne 10:9 (pinned). It takes the next train slot and is gated against main as it stands then.

## 19. M119_SITE floor fix cleared v5-unchanged; atu-nlp-wiki checks answered (2026-12-06)

**M119_SITE_REASON_JOIN fix (readers-bofm m119-reason ea89215).**
- Cause, from readers-bofm's probe: FW-RBAR-FLOOR's "a one- or two-word clause side" was measured on the governor's subtree. After the *Wo unto X* re-rooting (repair_wo_clause), that subtree was "Wo"; at Alma 1:18 it was "nor murder".
- The fix measures the clause, climbing to the clause head when the governor is the subject or a subjectless conjunct. That matches the canon's own word, "clause side". Alma 8:29 *Repent ye, /* stays barred.
- Verified: the branch touches only `seam_sim.py`. The packet's read-aloud changes against main are the 8 gated releases (section 17) plus held verses only: Alma 36:30 (switch-gate held; it restores v5's *this is not all; / for ye ought to know*), 2 Ne 5:16 and Mosiah 2:26 (UD-fold held), and Mosiah 18:30 (review tier). The 8 held in section 17 go back to their v5 reason breaks.
- Cleared as v5-unchanged on the footing of sections 16 and 18. Release condition: packet_release_check shows v5 changed in 0 verses. Class M119_SITE_REASON_JOIN closes once it ships.

**atu-nlp-wiki checks (c34a629).** Each answer below is atu-method's reading of the canon, for the wiki to rule.

1. **3 Ne 6:20.** The line with the reformulation joined (*and testifying unto them concerning the redemption which the Lord would make for his people, or in other words, the resurrection of Christ;*) is 36 syllables (seam_sim line_syllables, CMU), one past the bound.
   - The relative ends its clause: FW-BAR-REL keeps the bar inside the clause only "before the verb, or before an extraposed subject", and an appended reformulation is neither.
   - The relative is a w87 (b) seam. FW-REL-W47's cues leave it unclassed: the head *the redemption* is no name, and Mosiah 18:2's *the redemption of the people / which was to be brought to pass* was sent to review. So it takes "neither lean, and Skousen alone sizes its pull", which corrects the wiki's "describing".
   - The parts are 15 and 21 syllables, and both predicate and close; the reformulation's referent is on the line just before it.
   - So the seam is open past the bound (FW-SIZE-OUTER), and w175 (2) loses this case.
2. **1 Ne 10:5.** m146 is corrected in the Decision-Log: its 44-syllable line holds only if the *how* seam is closed. FW-BAR-COMP names only *that* / *whether* as release points, so atu-method's open-seam reading is analysis, owed to w175 (1).
3. **Two stacked fronted frames (1 Ne 10:11).**
   - FW-MOT-D3 scores a clause's point "at the break that opens its clause; where a fronted frame opens it, that is the break before the frame". With two coordinated frames, the clause is opened by the frame group, so the main clause's point is scored before the first frame. That is the reading of w97's ground: the point of departure is the fronted constituent.
   - The second frame is itself a clause, though, and its own subject change (*they* to *he*) falls at the break that opens it, between the frames. The text does not say whether "No D3 point ever moves to the frame–clause seam" covers the frame–frame seam inside a group. That is the wiki's to rule, alongside w176 (b).
   - At 1 Ne 10:11 the break before the first frame is a sentence boundary, taken anyway.

**Mosiah 14:3** *and we hid / as it were our faces from him* (v5; v4 joins it).
- Under the object reading the break is barred. FW-SEAM-SF says an aside never leaves at the end of a line "a verb whose required complement lies past the aside", and FW-BAR-COMP applies too.
- But this verse was left out of SHIFTED_OBJECT_READ_AS_APPOS because its two blind readers split, and it is on switch-gate-held.
- It is below the bound, so m140 does not reach it. It goes to the hold-lift gate (two lenses, with the a61 split shown) and does not change automatically (m41).

## 20. Held-verse triage (readers-bofm re-gate rerun at 7807344, private reviews/regate-rerun-2026-12-06/; 2026-12-06)

The 1,494 held, unpinned verses, sorted by what each needs:
- **131: the default build equals v5.** Nothing to gate. The hold lifts, with no line change.
- **442: within the bound, and the published break is not barred.** The engine would only pick a different open break. m41 keeps the published lines, so these are settled as published, and nothing is gated.
- **582 ("outer_open only"): moved out of the m140 set into review, published layout kept.** The packet script counted a published break as "barred" when it merely fails FW-SIZE-OUTER's complete-ATU test past the bound. m140 is narrower: "where no seam is open AND the published break there is one the canon bars". FW-SIZE-OUTER: "Where no such seam exists, the line stays long and goes to review with its published layout kept (m41; FW-REVIEW). Except where the published break is one the canon bars". A seam that is not open is not a bar.
- **21: review tier, past the bound** (FW-REVIEW). Published kept.
- **To gate (two lenses, decoys):**
  - Set 1: 155 barred cuts within the bound (bars: 72 undecided, 60 grammar, 26 ruling, 15 floor, 2 ours, 1 guard).
  - m140: 151 past-bound lines where the published break is grammar-barred.
  - 7 past-bound lines with a named open seam.
  - 313 verses in all.
- Other: 8 past-bound lines that already equal v5 (lift), and 4 past-bound lines with an open seam and no barred break (published kept).

The packets were cut at 7807344, before W135. They are to be re-cut at current main before gating. Jacob 4:12, for one, leaves m140, because W135 opens *as to attain*; it goes to the hold-lift set.

## 21. Hold-lift gate 1: Jacob 4:12, Mosiah 14:3 (wf_d48bb05f-a8b, 2026-12-06)

Both lenses rejected decoys X and Y.

- **Jacob 4:12: release** (ACCEPT from both lenses). The build removes the published *and attain / to a perfect knowledge of him*, which FW-BAR-COMP bars: *attain to* is on w164 (a)'s carried list, with this verse as its anchor. The joined line is 22 syllables. The over-merge lens noted that both layouts keep the two infinitive members (*speak of …* / *and attain to …*) on one line, and m107 might take a break there. That is a possible missing break and not a bar, so it is noted only.
- **Mosiah 14:3: keep published** (REJECT from both lenses).
  - The build joins *a man of sorrows* to line 1. In the parse that is a member of the predicative series *despised and rejected of men* / *a man of sorrows* / *acquainted with grief* under *is*. The series stays broken before *and acquainted*, so the join makes the two-plus-one split that FW-MOT-D4 (ii) / w48 / w84 weigh against.
  - **Both lenses confirm that *and we hid / as it were our faces from him* is barred in both layouts.** *our faces* is the object of *hid*, so the line breaks FW-SEAM-SF: "an aside never leaves at the end of a line … a verb whose required complement lies past the aside". It breaks FW-BAR-COMP too.
  - The barred break is live, and the engine keeps it, as an input break it never re-judges.
  - New Lane B class ASIDE_STRANDED_VERB. Must-find: Mosiah 14:3 joins *hid as it were our faces*, keeping v5's series lines. Must-not: an aside after a verb whose complement is complete before it.

## 22. Re-gate packets at 2da63f9: undecided-only verses kept published; barred-cut gate launched (2026-12-06)

readers-bofm re-cut the 309 held verses at 2da63f9 (private reviews/regate-rerun-2026-12-06/2da63f9/): barred-cut 158, m140-grammar 144, m140-openseam 7.

**Verses whose only bar on the published break is an engine "[undecided]" verdict leave the gate (113: 64 barred-cut, 48 m140-grammar, 1 open-seam).** atu-method read every undecided reason in records.jsonl. They come in eight kinds:
- a relative or participle that w47's cues cannot class;
- a participle clause after its verb (w60, review);
- a postmodifier shared across a pair;
- a *that*-clause on a noun;
- an infinitive after a noun;
- a *when* / *where* relative.

The canon sends each of these to review (FW-REL-W47: "Cases the cues leave open → v3/v4"). §2.1 adds: "While any case waits for v3/v4 … the published edition keeps its current lines … nothing is changed automatically in either direction (m41)." An undecided verdict is therefore not a bar that m140 or a barred-cut release can act on.

The filter is calibrated: its counts equal the cutter's bar_kinds.txt (64 / 48 / 1).

Also left out: Jacob 4:12 (released, section 21) and Mosiah 14:3 (gated, section 21).

To gate:
- 92 barred-cut verses (wf_75743ef0-b33).
- 96 m140-grammar verses and 6 open-seam verses. The 6 have only outer_open on the published break, so they are FW-SIZE-OUTER splits at an open seam. They are gated, not assumed, and m41 decides any doubt.

The first launch of this gate (wf_053d5d9f-dc8) was stopped before any lens reported. Its verse list had been typed by hand and was wrong. The relaunch takes its lists from the cutter's records.

Landed:
- Jacob 4:12 (readers-bofm 9d67736; v5 changed in exactly that verse; live MATCH sw v428).
- Hold-lift batch 2 (fe44669): 140 verses whose build equals v5, with 114 hold rows lifted and v5 unchanged.

## 23. Re-gate, barred-cut set: 92 held verses (wf_75743ef0-b33, 2026-12-06)

All eight agents (4 packets × 2 lenses) rejected both decoys. Each lens also had to verify the bar the packet named on the published break against the framework. Per-verse verdicts and reasons are in readers-bofm's private folder (regate-rerun-2026-12-06/2da63f9/gate-barred-cut-verdicts.tsv).

- **Release, 11 (ACCEPT from both):** 2 Ne 16:1, Jacob 4:4, Mosiah 25:4, Alma 11:25, Alma 23:3, Alma 39:9, Alma 51:30, Alma 58:22, Hel 3:16, Hel 14:20, Ether 14:21.
- **Keep published, 81:**
  - 48 REJECT from both;
  - 15 DOUBT from both;
  - 18 split.

**Finding: the engine's bar is wrong far more often than right on these published breaks.** Both lenses refuted the named bar in 60 of 92 verses and confirmed it in 21. Bars both lenses refuted, by the engine's reason text:
- "an address, interjection or conjunct never stands" (alone): 16 refuted, 6 confirmed. It fires when the address shares its line, for example 1 Ne 22:14.
- "a speech frame is cut from what it says": 7, which includes postposed tags (*saith the Lord*) that are FW-QUOTE, not FW-PERFORMATIVE.
- "a complement is cut from what requires it": 7 refuted, 2 confirmed.
- "a relative that defines its noun": 5. Several are clause-final, where w87 (b) makes the relative a weighed seam, not a bar.
- Others: 1-2 each.

Several builds also fail the canon on their own. In 1 Ne 22:14 and 2 Ne 10:10, for example, a subject is left alone at a line's end (m105).

These bars shape the engine's output everywhere, not only on held verses. New Lane B class ENGINE_BAR_MISFIRES (calibrate each bar on the refuted verses as must-not and the confirmed ones as must-find).

## 24. Lane B SEAM_ASIDE_STRANDED gated (readers-bofm 03274fe, wf_e7f52dfe-e3d); barred-cut release live; Alma 11:25 (2026-12-06)

Both lenses rejected decoys X and Y. Basis: FW-SEAM-SF, "an aside never leaves at the end of a line … a verb whose required complement lies past the aside".

- **Release (ACCEPT from both):**
  - Five verses change on the site: Alma 26:1, Alma 36:22, Alma 36:29, Hel 13:12, Hel 13:19.
  - 2 Ne 10:24 already builds as v5, so its hold lifts.
- **Keep published (REJECT from both):**
  - **Alma 49:20 misfire.** *to smite* is an optional infinitive, since *they were prepared* closes on its own, not a required complement. It must go on switch-gate-held before the switch ships. Class ASIDE_STRANDED_OPTIONAL_INF.
  - **1 Ne 18:25.**
    - The 68-syllable line is wrong. The published break before *that there were beasts* is open: *find* (discover) takes a long content clause, and FW-BAR-COMP lets a long one "release at its *that* or *whether* without going to review" (1 Ne 4:17 "weighed, not barred").
    - The engine's OUTER_ATU test fails that seam, which contradicts the canon. Class OUTER_ATU_CONTENT_RELEASE.
    - This bears on the m140 gate in progress: an engine "no open seam" claim can be wrong at a content clause's *that*.
  - **Jacob 2:32.** The barred *suffer, / saith the Lord of Hosts* is right to join (*suffer* = permit, a clausal object outside the speech release). But the candidate also removes *unto me / against the men of my people*, which is not barred. m140 lets only the barred cut join; "a published break still open stays", and one that is not open but not barred keeps its layout under m41. The over-merge lens noted that m140's two conditions would be redundant if "not open" already meant "barred". That supports section 20.
  - **Mosiah 17:18.** *ye shall suffer, as I suffer, / the pains of death by fire* still parts the verb from its object after the aside. Class ASIDE_RESUMED_OBJ. Alma 36:22's residual break of this shape is already in v5.
  - **Mosiah 14:3** also needs GAP_FLOOR_PRED_SERIES (*a man of sorrows*).
- **Lens answer on the content-clause reading** (both lenses agree): barring the break BEFORE the aside is right. The break at *that* stays a weighed join-default site, and every other clausal object stays fully barred.

**Barred-cut re-gate release (readers-bofm 4361f89): live MATCH on sw v429** for 2 Ne 16:1, Jacob 4:4, Mosiah 25:4, Alma 23:3, 39:9, 51:30, 58:22, Hel 3:16, 14:20 and Ether 14:21.

**Alma 11:25 is not released** (v5 unchanged, live MATCH). Its DASH_HELD hold also acts in the engine, so lifting it adds a break after *unto thee--* that the lenses never saw. atu-method does not add a per-hold exemption: that is a new integration shape and needs the §7.3 audit. The lifted layout goes to the next hold-lift packet.

## 25. Re-gate, m140 set: 96 long-line + 6 open-seam held verses (wf_e00d6901-ed0, 2026-12-06)

All ten agents (5 packets × 2 lenses) rejected both decoys. Each lens checked three things: that the published break is truly barred, that no seam in the build's long line is open, and that nothing is over-merged. Per-verse verdicts are in readers-bofm's private folder (regate-rerun-2026-12-06/2da63f9/gate-m140-verdicts.tsv).

- **Release (ACCEPT from both):**
  - m140 long lines, 7: Alma 3:11, Alma 22:29, Alma 46:35, Alma 58:41, 3 Ne 28:6, Moroni 5:2, Moroni 9:25.
  - FW-SIZE-OUTER open-seam splits, 2: Alma 20:26, Mormon 5:10.
- **Keep published, 93:** 74 REJECT from both, the rest DOUBT or split. Of the open-seam six, Alma 43:25, 56:37 and 57:28 were rejected by both lenses and Ether 2:1 had DOUBT / REJECT.
- **The engine's claims failed here as they did in the barred-cut set:**
  - Both lenses refuted the bar on the published break in 67 of 102.
  - Both found an open seam in the engine's "no open seam" long line in 24. Examples: a long content clause's *that* (w121 (b), as in 1 Ne 10:12), a clause-final w87 (b) relative (1 Ne 13:28), and a coordinated *or*-member with its own complement (1 Ne 10:14).
  - These feed ENGINE_BAR_MISFIRES and OUTER_ATU_CONTENT_RELEASE.
- **Receipt caution:** one lens cited atu-method's own reading of 3 Ne 6:20 (section 19) as support. That reading is analysis, not canon, and the verdict it supported was a REJECT (keep published), so no release rests on it.

## 26. SEAM_GAP_FLOOR_PRED and Mosiah 14:3 (wf_75b3d102-868, 2026-12-06)

Both lenses rejected decoys X and Y. The packet is readers-bofm's private Lane B reach packet for gapfloor-pred 5ab2f0d.

- **Switch: ACCEPT from both lenses.**
  - *a man of sorrows* is a subject complement under the one *He … is*, so it is a conjoin of the same function as *despised and rejected of men* and *acquainted with grief*. That makes it a member of a three-part series (FW-MOT-D4: "members are conjoins of the same function under the same head"), not a gapped-clause remnant in the FW-TEST-FWD sense.
  - The test only lifts a floor, so it cannot merge anything.
  - The must-nots stay floored: 4 Ne 1:14, 1 Ne 19:24, Mosiah 25:4, Hel 14:20. In each the later conjunct has its own subject.
  - So do the near-misses: Alma 31:18 (attributive adjectives in one noun phrase) and 1 Ne 10:6 (the conjunct has its own preposition).
- **Mosiah 14:3: release** (ACCEPT from both lenses). Combined layout, this switch plus SEAM_ASIDE_STRANDED:
  - The three series lines are the same as v5.
  - The only change joins *and we hid as it were our faces from him*. That removes v5's break, which FW-SEAM-SF bars: "an aside never leaves at the end of a line … a verb whose required complement lies past the aside".
  - This is the must-find recorded in section 21.
  - Once it is live, GAP_FLOOR_PRED_SERIES and ASIDE_STRANDED_VERB close.

## 27. SEAM_BAR_SPEECHFRAME_FIX with a34's join (bar-speechframe 50fadc0; wf_b85e707a-853, 2026-12-06)

Four agents (two bands × two lenses) all rejected decoys X and Y. Basis: FW-QUOTE's a34 sentence, "A speech tag after the words it attributes (…, saith the Lord; 1 Ne 8:35 …, said my father) joins their line". It makes no final / medial split, so atu-method held part 1 (aa73eed) until the join was built into the same switch.

- **Release (ACCEPT from both lenses):**
  - Oral: 1 Ne 17:53, 2 Ne 24:22, 26:4, 26:5, Jacob 2:29, 3 Ne 21:29, 25:1, Mormon 8:20, Ether 4:8. Also accepted, but they lift only switch-gate holds: 2 Ne 3:11, 28:32, Hel 13:10, 3 Ne 24:10.
  - Silent: 2 Ne 24:22, 3 Ne 25:1, Ether 4:8. Also accepted, holds as above: 2 Ne 3:11, 28:32, 3 Ne 24:10.
- **Keep published (REJECT from both lenses):**
  - 2 Ne 10:8, both bands. The re-laid line adds *shall be great / in the eyes of me*. That is an S-h seam below the bound with no motivation of its own: "An S-h seam types a break; it does not motivate one" (FW-SEAM-SH). The tag join itself is right.
  - Silent 2 Ne 26:5. The candidate carries default-build drift that joins *crush them to pieces and grind them to powder*, a two-plus-one split of a broken series (w48 / w84), and an m107 pair.
  - Silent 3 Ne 21:29. Drift again: it joins *not go out in haste, / nor go by flight*, two verbs that each carry an oblique (m107).
  - Silent Mormon 8:20. The knock-on drops *neither shall he judge; / for judgment is mine*. That is an open S-a reason-clause seam, which FW-ACT takes.
  - Hel 13:11 is pinned (m92); both lenses also preferred v5.
- **3 Ne 24:10's question:** both lenses in both bands read the *if*-clause as *prove*'s clausal object, an indirect yes/no question. FW-BAR-COMP's "clausal-object bar … still covers every other clausal object" holds the join, so the 24-syllable line is right.
- In each rejected verse the tag join alone was judged right. What failed was the other change riding with it, so these join the Lane B residuals: the S-h knock-on, plus drift into series and m107 pairs.

## 28. SEAM_BAR_ADDRESS_FIX (bar-address c5f7f8a; wf_f101f062-b29, 2026-12-06)

Six agents (three verse groups × two lenses) all rejected decoys X and Y.

- **Release (ACCEPT from both lenses):**
  - Oral: 1 Ne 19:24, 2 Ne 24:31 (equals v5; lifts its SEAM_G1 edition-flags hold), 2 Ne 31:6, Mosiah 1:6, Mosiah 18:30 (v5's *the place of Mormon, / the waters of Mormon, / the forest of Mormon,* lines back), Alma 34:39, Hel 14:30, 3 Ne 14:23, Ether 2:11, Moroni 10:8, 10:18.
  - Silent: 2 Ne 24:31, Mosiah 1:6, Alma 31:26, Hel 9:21.
  - Held verses lift only switch-gate and edition-flags holds.
- **Qd answered yes:** a mid-clause vocative joins its frame line in 1 Ne 19:24, Alma 34:39, Ether 2:11 and Moroni 10:18 (FW-ADDRESS: "heads a line only when it opens an address"; FW-SEAM-SC: "the vocative stays on its clause's line").
- **Keep published.** Defects in the switch itself:
  - **Alma 56:29, Alma 43:16** (DOUBT or REJECT). The new line *And the Lamanites,* / *Now, the leader of the Nephites,* is a bare topic. Three lenses found no ruling. One cited atu-nlp-wiki **w128**, which atu-method checked: it is in force (Rulings.md row 334). Its clause (ii) says: "A bare topic with no aside predicates nothing. It stays with its resumption: m105 (a subject never ends a line alone)". Under w128 (i), the topic's line must carry the aside's own predication. So the line is barred, and the switch must keep a bar there once part (A) frees the topic from the address bar.
  - **Mosiah 2:9** (REJECT, both bands). Arm B2 joins *you that can hear …*, a w115 (c2) address member that "may stand as its own line". Over-merge.
  - **Hel 13:29** (REJECT, both bands). *ye hardened / and ye stiffnecked people* cuts inside one address member (FW-BAR-NP).
  - **Hel 9:21 oral.** *the Lord your God /* leaves a subject alone on a line (m105).
  - **Alma 40:3.** It cuts *bringeth to pass / the resurrection of the dead* (FW-BAR-COMP) and puts two sentences on one line.
  - **Moroni 7:37.** It joins *wherefore, if these things have ceased* onto the previous clause, across an S-a seam that no join-default holds.
  - **Alma 31:26 oral.** It adds a break before an infinitive of purpose below the bound.
- **Keep published.** Default-build drift riding along, already in other classes:
  - 1 Ne 20:1 (41 syllables), Alma 47:36 (46), Moroni 10:19 (49): long lines past the bound with open seams (OUTER_ATU_CONTENT_RELEASE).
  - Silent Mosiah 18:30: an asyndetic series joined.
  - Silent Moroni 8:30: an m107 pair joined.
- **DOUBT, kept:** 2 Ne 27:1, Alma 22:8, 3 Ne 22:5, oral Moroni 8:30, 1 Ne 22:14 (equals v5 anyway), silent 1 Ne 19:24, silent 2 Ne 27:1.

## 29. SEAM_OUTER_CONTENT: the 38 published-changing oral verses (outer-content f3a098e; wf_71907fdd-172, 2026-12-06)

Six agents (three groups × two lenses) all rejected decoys X and Y. readers-bofm's rebase on 96a1ce3 (930fc43) leaves all 38 on-builds word-for-word the same. Silent is not gated, since it isn't published.

- **Release (ACCEPT from both lenses), 18:** 1 Ne 4:24, 16:29, 17:33, 2 Ne 18:18, 31:4, Mosiah 15:28, Alma 5:47, 10:22, 18:35, 49:4, 50:7, 54:22, Hel 3:28, 16:21, 3 Ne 12:20, 3 Ne 14:26, Mormon 7:8, Ether 8:15.
  - 3 Ne 14:26 (m140-released) now splits before its clause-final relative *a foolish man, / who built his house …*. That is not the barred *likened / unto* that m140 removed.
- **Keep published, 20:** 1 Ne 1:20, 9:2, Jacob 4:15, Mosiah 22:15, 23:39, Alma 5:61, 12:28, 27:22, 29:13, 37:44, 45:10, 52:8, 58:3, 61:8, Hel 3:25, 6:26, 8:18, 3 Ne 6:23, 10:18, 23:9.
- **Q1, unanimous: the long-content-clause release does not reach perception verbs.** FW-BAR-COMP releases only speech frames (w121 (b)) and thought or knowledge verbs (w124 (a)), then: "The clausal-object bar above still covers every other clausal object." Treating *saw* like them is recorded only as "Claude's analysis in the ruling" (the w140 note). So part (a)'s PERCEPTION set is outside the canon. Alma 12:28 (*saw that*) and Alma 45:10 (*I perceive that*) fail on it. *show* (1 Ne 1:20, 3 Ne 10:18) and *found* (Mosiah 22:15) are in neither ruled class either.
- **Q2, unanimous: a wh-relative that ends its clause is a seam, even when w47 cannot class it.** FW-BAR-REL: "For a relative clause this bar holds only inside its clause, wherever the relative does not end it", and "A relative w47's cues leave unclassed takes neither lean". FW-REL-W47's v3/v4 routing still governs undecided relatives inside their clause. This sharpens section 22: an undecided verdict is not a bar. At clause end it is a seam with no lean, and inside the clause it is a review case.
- **Part (b) fired where the canon keeps a bar or sends the case to review.** The lenses found these heads or relatives:
  - a *this / those / that*-led head (Alma 37:44, 58:3, Hel 6:26: w47's defining cue, or w88's review class);
  - a *which* + noun relative (Alma 61:8, w88);
  - a relative that does not end its clause (Hel 3:25, inside *so … that*);
  - a third stacked relative (Alma 27:22);
  - a defining relative whose head is identified only by it (1 Ne 9:2, Jacob 4:15, Alma 5:61: one lens each).
- **The minimal cut ignored its own frame safeguard.** Mosiah 22:15 and 3 Ne 10:18 cut inside a w98 circumstance frame after *it came to pass*. Alma 52:8 ends a new line on a fronted *for as* frame.
- **Release adjustment (readers-bofm 27e20f7, rule_17_ud set-diff):**
  - 2 Ne 31:4 is HELD after all. Its ACCEPT read *remember* as a w124 (a) knowledge verb, and the over-merge lens flagged that "'remember' is not among the canon's listed examples". atu-method put that membership question to atu-nlp-wiki on 2026-12-06, and m41 keeps v5 until it rules.
  - Alma 5:47 stays review-held: its on-build still has a 43-syllable line.
  - 3 Ne 28:6 moves from m140-released to switch-gate-held, so the switch cannot re-split it before a gate.
  - The release is 16 verses.
  - The four new rule_17_ud violations (1 Ne 17:33, 3 Ne 12:20, Alma 10:22, Mosiah 15:28) are intended. rule_17_ud encodes the complement bar as it stood before w121 (b) and w124 (a).

## 30. SEAM_W124 v3: the 18 published-changing oral verses (w124-content 8b97be8; wf_aa4fe414-6a6, 2026-12-06)

Four agents (two groups × two lenses) all rejected decoys X and Y. Flags as the packet states them: SEAM_W124=1, SEAM_W121_CLAUSELEN=1, SEAM_W121=0, over the three shipped flags; the build equals SEAM_W124=1 alone. The verse lists were read from the packet's `### oral` headers (PUBLISHED-CHANGING only). Hel 1:18 changes the silent band only and is not gated.

- **Release (ACCEPT from both lenses), 7:** 1 Ne 17:23 (*believe*), 17:29 (*know*), 17:34 (*suppose*), Jacob 4:7 (*know*), Alma 17:35 (*know*; the inner *promised Mosiah that* stays joined), 26:17 (*supposed*), Hel 8:19 (*know*).
- **Keep published, both REJECT, 7:** 1 Ne 13:40, Mosiah 3:13, Alma 33:22, 55:1, Hel 16:4, 3 Ne 11:14, 19:28.
- **Keep published, the lenses split, 4:** 1 Ne 2:13 (DOUBT / REJECT), 1 Ne 5:5 (ACCEPT / REJECT), Alma 36:4 (DOUBT / ACCEPT), 3 Ne 1:16 (REJECT / ACCEPT).
- **Q1, stub frames:** both lenses read w124 (a) and its anchor (1 Ne 4:17 *And again, I knew / that …*) as releasing a frame over a long content clause. A frame cut from a short content fails (FW-BAR-COMP: "a short one joins its frame"). The over-merge lens noted that FW-ASYM's carve-out sentence still says "binds", narrowed only by w115 (a), w121 (b) and w124 (a).
- **Q2, the verb:** every release rests on think / believe / know / suppose except 1 Ne 13:40 (causative *make known*, a declaring verb, not *know*) and 3 Ne 19:28 (the clause is what Jesus prays for, not *believe*'s content). Both are REJECT under the w179 interim guard.
- **What the rejects show (engine, not canon):**
  - **The length is not counted on the line being split**, which is the measure atu-method accepted (`[ours]`). 1 Ne 5:5 counts 23 words where the line holds 13. Alma 33:22 counts 56 across three coordinated *that*-clauses. 1 Ne 2:13 counts the attribution phrase it then splits off.
  - **D4's repeated opener misfires** on *that*s that are not conjoins of one function under one head: Alma 55:1 (nested content clauses), Hel 16:4 (purpose *that*, then content *that*), 3 Ne 11:14 (the third purpose member, then the content of *know*). w84's membership rule: "members are conjoins of the same function under the same head".
  - **The word proxy forces splits on lines within 35 syllables:** 3 Ne 1:16 (32 syllables), 3 Ne 11:14, Alma 36:4. This is OUTER_BOUND_WORD_PROXY.
  - **A short clause is released by sign count:** Mosiah 3:13 *that Christ should come* (4 words), inside a dislocated subject resumed by *the same*. Hel 16:4 (6 words) and 3 Ne 11:14 are the same, each on a misfired D4.
  - **A parse error:** 3 Ne 19:28 attaches *that they may be purified* as the ccomp of *believe*, a relative-clause verb, instead of to *pray*.
- **Removed published breaks (Q3):**
  - 1 Ne 2:13 *that great city, / could be destroyed*: licensed (w143 (b), w159 (a)). The verse is held for its added break and its count.
  - Alma 36:4 *not of the temporal / but of the spiritual*: licensed by w157 (b), a weight, so m140 does not reach it.
  - 3 Ne 19:28 *pray for them, / and also for them*: arguable; held for its misparse.

## 31. SEAM_FRAME_JOIN stratified sample, plus the m148 pin-adjacent items (re-cut at readers-bofm 2370a0c; wf_a895b850-f7b, 2026-12-06)

Eight agents (four groups × two lenses) all rejected decoys X and Y. The sample was drawn by a script from the packet entries, after the parser was calibrated on known entries (it first missed every past-bound line; the fixed detector must find them). It takes 20 verses each from A (w100 (a)), B (w106 (f)) and C (w101 (a)), and 11 of D's 22 (w137 (b) oath and free-choice; w139 (a) fronted purpose). It over-weights the past-bound, two-frame, frame-in-speech, added-break and 31–35-syllable shapes, and includes 3 Ne 28:3. The packet is 726 oral published-changing verses: A 177, B 267, C 272, D 22.

- **Both lenses ACCEPT:** A 14 of 20, B 15 of 20, C 16 of 20, D 6 of 11. The core join, a whole frame with its own first main clause below the bound, is accepted wherever it occurs. Joins inside a speech's content clause (1 Ne 7:15, 2 Ne 32:2) are accepted.
- **3 Ne 28:3: ACCEPT from both lenses.** Gate section 17 ruled only its m119 reason break (*Blessed are ye / because …*), which the on-build keeps. So M119_SITE_REASON_JOIN's must-not, which freezes every line of the verse, is too broad. The w106 (f) join stands.
- **Misfire shapes (engine), all owed before full waves:**
  1. **The 25-word proxy hides lines past 35 syllables.** A joined line over 35 syllables is neither split at a complete-ATU seam nor sent to review: 1 Ne 16:14, Omni 1:18, 4 Ne 1:45, 1 Ne 5:10, 12:23, Alma 18:10, 2 Ne 31:7, Alma 11:20. FW-SIZE-OUTER: "Where no such seam exists, the line stays long and goes to review with its published layout kept". 1 Ne 5:10 has an open clause-final relative and is left whole anyway, while 1 Ne 22:8 and Alma 14:18 split at the same seam type.
  2. **Tail-only joins.** A frame already split inside itself has only its last piece joined, so its head is stranded and does not close: Alma 9:31, Jacob 5:75, 57:34, 2 Ne 9:48, Alma 5:26, 1 Ne 3:15, 15:24, Alma 14:8, Mosiah 27:30, Moroni 6:7. The canon's layout is the whole frame with its main clause ("a frame never leaves its main clause"), or review where that line passes the bound. The per-line count also hides whole-frame overruns (Mosiah 27:30, Moroni 6:7).
  3. **Re-layout cuts at barred seams to stay under the bound:** Alma 55:26 (inside the frame, before a trailing phrase), 3 Ne 28:33 (*know / that* with a short content clause, against w124 (a)). These go to review instead.
  4. **Frame attachment:** Alma 11:20's *because*-clause may trail the clause before it rather than front the *therefore* clause it is joined to. Ambiguous, so it is a review case.
  5. **Frames not named in w101 (a)** (*except*, Mosiah 11:20, Alma 42:13): FW-KEEP-JD names *if*, *inasmuch as*, *because*, a concessive and the proportional *as*, and says "Other fronted clause types (*where*, *save*, *since*) are not ruled". They are out of the switch until the wiki rules.
  6. **Basis labels only** (no verdict change): *as* frames read as temporal (B) that are causal or conditional (C) (2 Ne 4:4, 9:6, 9:48, Alma 42:10); A labels on frames far from the formula; Moroni 6:7 labelled D.
- **Pin-adjacent items (m148).** Each lens scoped its verdict to the lines Stan did not give and rejected every engine change to his lines (1 Ne 7:1 line [2], 10:11 [2,3], 10:17's *Messiah / who* and the *as well in times of old* break: m92).
  - **1 Ne 7:1: ACCEPT from both lenses.** Amend the pin's lines 0–1 to the engine's (*And now I would that ye might know, / that after my father, Lehi, … his seed, it came to pass that the Lord spake unto him again,*, 34 syllables). Keep Stan's line [2] and the published lines after it.
  - **Kept:** 1 Ne 9:1 (DOUBT / ACCEPT; its added break before *which cannot be written* is an unclassed relative on an indefinite head), 1 Ne 10:11 (DOUBT / ACCEPT; the joined line is 48 syllables with no open seam), 1 Ne 10:17 (both REJECT; the join removes a break before a describing relative that m88 keeps taken, and the circumstance alone is past the bound).
- **Decision:** no release from the sample. FRAME_JOIN v2 fixes shapes 1–5. Then full waves (10 agents at most each) run over all 726, using the same decoys plus the shapes above as must-nots and 1 Ne 8:7, 10:3 and 11:7's later lines as must-finds.

## 32. SEAM_NOUN_APPOS: the 26 published-changing oral verses (noun-appos 7e88bf1; wf_7014aa91-e8c, 2026-12-06)

Four agents (two groups × two lenses) all rejected decoys X and Y. The verse lists were read from the packet's `### oral` headers (PUBLISHED-CHANGING) and match readers-bofm's file.

- **Release (ACCEPT from both lenses), 8:**
  - Postponed appositives with a content noun (w120, Ether 13:20's shape): 1 Ne 18:5 (*the voice of the Lord came unto my father, / that we should arise*), Words of Mormon 1:8 (*my prayer … is concerning my brethren, / that*), Alma 45:19 (*the saying went abroad in the church / that*), 3 Ne 1:25 (*the word came unto them / that*).
  - w93-agreed nonrestrictive appositives that shipped W96 never reached: Jacob 2:21 (*end*; its *keep his commandments / and glorify him* join is FW-WT-SHAREDAUX's −1 pair), Mosiah 5:8 (*covenant*; 44 syllables split 29 / 15), Alma 56:6 (*covenant*), Ether 2:9 (*decrees*).
- **Keep published, 18:** 1 Ne 22:15, 22:16, 22:19, 22:24, 2 Ne 27:11, Jacob 3:4, 5:77 (both REJECT), Mosiah 15:28, Alma 5:31, 5:36 (REJECT / DOUBT), 9:28, Hel 13:20, 13:31, Mormon 8:41, Ether 3:21, 4:16, 8:26, Moroni 10:27.
- **Q1, all four lenses independently: a *time* / *day* head is not an appositive.** In *the time cometh that …*, the *that*-clause is a relative of time with an adverbial gap (*the time [when] …*). The corpus writes the same construction with *when* (Alma 40:10). It fails the canon's own test (FW-BAR-REL: "a nonrestrictive one (it passes the *namely* / *that is* test) opens S-c"), so w120's "no defining lean" does not reach it. A clause-final relative falls under w87 (b): "One it classes as defining leans toward a join, more weakly as the line grows". That is weighed, not settled here, so the published lines are kept (m41).
- **Other rejects:**
  - Jacob 5:77 cuts inside a fronted temporal frame (*And when the time cometh / that …*), leaving the frame alone on a line (w106 (f)).
  - Jacob 3:4 also removes the break after a fronted *except* frame, which is unruled (w181).
- **Q2, Mosiah 15:28:** DOUBT from both lenses. With the inner seam read as a w87 (b) relative, Croft's indirect-speech join (w121 (b)) and a defining relative's join lean compete, and the canon does not rank them. Gate section 29's release (*I say unto you / that the time shall come that …*) stays.
- **Engine fix owed (NOUN_APPOS_TIME_RELATIVE):** keep time and day heads (*time, day, hour, season*) out of the postponed and appositive kinds. They are relatives, so their bars stay as they were. Must-finds: 1 Ne 18:5, Alma 45:19, 3 Ne 1:25. Must-nots: the 18 above.

## 33. SEAM_D4_CONJOIN: the 3 published-changing oral verses (d4-conjoin aae4e8a; wf_5ef6f06a-ed7, 2026-12-06)

Two agents (two lenses, one group) both rejected decoys X and Y. **Nothing is released, and the switch stays off.**

- **1 Ne 6:3, REJECT from both lenses.** The removed seam opens a finite reason clause (*for I desire the room*). m119 lifted a21's join for those: "Finite trailing reason clauses (*for*, *because*): a21's join is lifted." The engine still applies its *reason / purpose (−2)* join-default there, and FW-ACT: "No weight, `[ours]` weight or counterforce joins at a clause seam." The candidate also cuts a finite purpose clause from its verb (*the room / that I may write*), where a21 joins. Engine class owed: REASON_JD_AFTER_M119.
- **2 Ne 32:9, REJECT from both lenses.** On w84's test D4 does not count here: *that thy performance may be …* is the nested purpose of *consecrate*. But the break stands on a21 (i), "part of a stack of *that*-clauses". a32: "Purpose stacks (that … may/might) are a21 and unchanged". FW-MARKER's anchor Mosiah 18:10 gives the same nested purpose its own line. The engine had D4 standing in for a21 (i)'s stack release, so a21 (i) has to be built before D4 can be narrowed. Class owed: A21_STACK_RELEASE.
- **Alma 17:8: DOUBT (over-merge) / ACCEPT (atomicity), kept.** *to preach* can be the purpose of *go up* (nested, so it joins) or a second purpose of *departed* (a parallel member, which a21 (ii) keeps apart). The parse decides that attachment, and the canon does not. w135 (a) is "a heavier keep weight and not a bar", still waiting on its gold scoring.
- **Correction to atu-method's D4 call (ac19c5c), raised by the over-merge lens.** FW-MOT-D4 (i) counts a pair that "repeats its head, subordinator or frame in the same function, **or matches its structure**". atu-method applied w84's membership clause ("conjoins of the same function under the same head"), which was written for series (w48), to D4 (i) pairs as well. That is not ruled. Whether a pair that matches in structure but is nested (Alma 55:1, Hel 16:4, 3 Ne 11:14) earns D4 goes to atu-nlp-wiki. Published effect so far: none. W124 v4 is v5-unchanged, D4_CONJOIN releases nothing, and gate section 30's rejects of those three verses also stand on other grounds (short clause, fragment, word proxy).

## 34. SEAM_FRAME_JOIN v2: full waves over the 659 published-changing oral verses (frame-join-v2 1b9d43f; wf_12b15963-640, wf_3a519b41-253, wf_bd0cdc5e-9e6, wf_cd22155a-d61, 2026-12-06)

Thirty-six agents ran in four workflows, one agent per lens for each of the 18 packets: A 145, B 270, C 241, D 18. The 15 verses that are in two families were judged in both. Every agent rejected decoys X and Y. Each one judged every verse on its list, with a verbatim canon quote. A script read the verse lists from the packets' `### oral` headers, and it checks that the packet entries number 674 and the distinct verses 659. readers-bofm showed that the default build is byte-identical (both bands, review-held, every log).

- **Release 621.** Each has ACCEPT from both lenses in every packet that holds it, after the consistency holds below. The core joins are accepted across all four families: a whole frame with its first main clause below the bound, including joins inside a speech's content clause and frames whose scope runs past their clause (w138 (c)). Two of the added breaks, 1 Ne 5:10 and 22:8, both at clause-final relatives under w87 (b), are accepted. The third, 1 Ne 15:33, is released on both lenses' ACCEPT. 3 Ne 28:3 is accepted again by both lenses.
- **Held on the lenses' verdicts, 25.** Engine shapes:
  1. **An *as* clause that is not temporal, joined as if it were (FJ_AS_UNNAMED_FRAME).** The kinds are a simile or manner clause (2 Ne 15:24; 2 Ne 20:14 and Ether 3:16 have inversion where *so* would stand), a similarity correlative *as … so* (Mosiah 14:7, 17:15, 3 Ne 22:9), a comment clause (Alma 13:10) and causal *as* (Alma 22:34, 42:6, 44:11). FW-KEEP-JD names *if*, *inasmuch as*, *because*, a concessive, "and the proportional *as (much as) … (even) so (much)*". Nothing else is ruled.
  2. **A tail-only join that survives v2 (FJ_TAIL_ONLY_STACK).** It comes from a stacked or restating frame (Mosiah 15:6 *And after all this, / after working …*), a frame over 35 syllables with only its last piece joined (Alma 30:29, about 41 syllables, so the right outcome is review), formula plus adverb (Alma 56:41 *And it came to pass that again, / when …*), and an oath inside a resumed protasis (1 Ne 4:32).
  3. **A frame joined to a clause it does not front (FJ_WRONG_MAIN_CLAUSE).** In Alma 14:27 the formula's own content is read as a frame. Alma 32:13 is joined across *; for*. In 2 Ne 31:20 the frame is joined to an interposed *thus saith the Father:*. In Alma 37:43 the parenthetical *(now these things were temporal)* is absorbed. In Alma 22:6 a direct quotation is put on the question's line.
  4. **An *except* leak (FJ_EXCEPT_LEAK).** In Moroni 7:6 the *if* frame reaches its clause by taking an *except* frame along.
  5. **A re-layout with no frame site (FJ_NONFRAME_RELAYOUT):** Jacob 7:14 (*both in heaven / and in earth*), Alma 19:29.
  6. **An aside inside the frame (FJ_ASIDE_IN_FRAME).** In Mosiah 16:6 the participial aside *speaking of things to come …* is folded into the frame. In Alma 56:46 a nonrestrictive aside is followed directly by the main clause, so w105's lift may reach a w101 frame. The canon does not say.
  7. **Alma 14:18.** The added break before *who were of the profession of Nehor* falls at an unclassified relative (DOUBT).
- **Held for consistency, 13 (m41).** In these verses both lenses accepted constructions that the lenses of other packets rejected or doubted, and the canon does not name those frame types (shape 1 above). Releasing them would make the same unruled join stand in some verses and not in others.
  - Causal *as*: 2 Ne 9:6, Mosiah 1:17, Alma 38:2, 42:10, 49:15, 54:8.
  - Similarity *as … so*: 2 Ne 20:26, 24:24, Alma 44:14, 46:24, Hel 8:14.
  - Comment *as*: 2 Ne 10:21 (*as it says isles*).
  - 1 Ne 13:37: its only non-frame removal (*whoso shall publish peace, / yea, tidings …*) has no basis in the switch, which is shape 5.
  - Kept released, because the *as* is temporal or a named subordinator: 2 Ne 1:12, Jacob 5:65, Alma 32:30, 32:37, 33:23, 43:23 (*as soon as*), Mosiah 26:30 (*as often as*), 2 Ne 4:4, 3 Ne 5:22 (*inasmuch* / *insomuch as*).
- **Audit of the gate itself.** A script listed every released frame by the engine's kind and subordinator. The conditional, causal and concessive frames all use named subordinators (*if*, *because*, *inasmuch as*, *notwithstanding*, inverted *had* / *were* / *should*). The free-choice, oath and purpose frames fall under w137 (b) and w139 (a). Within the released verses, only the *as* kind showed split verdicts. The script was calibrated: it must find 2 Ne 15:24, Alma 13:10 and Ether 3:16, and the non-frame lister must find Jacob 7:14.
- **readers-bofm's item (7):** w100 (a)'s reach no longer runs through another clause's predicate. Accepted: the canon's circumstance "joins the main clause it introduces", and the narrowing keeps published lines.
- **Correction (2026-12-06, after atu-nlp-wiki w183's audit):** shape 1's "Nothing else is ruled" is wrong for causal *as*. FW-REASON: "a reason clause fronted before its main clause is a frame and joins it by default, atu-nlp-wiki w101 (a)", and BoFM's reason clause includes "*as, since, seeing (that), inasmuch as, insomuch as, considering that* … only when a sense check passes (readers-bofm a15, Stan 2026-11-30". So a fronted causal *as* joins once a human sense check passes. That conflicts with FW-KEEP-JD's "Other fronted clause types (*where*, *save*, *since*) are not ruled". No verdict changes: the sense check is a human check the gate did not run, and the canon conflicts with itself, so the causal-*as* verses stay held under m41 until w183 settles it.
- **The wiki question raised:** does w101 (a)'s family reach causal *as* (the twin of *since*, which is unruled) and similarity *as … so* (not proportional)? Until it rules, both stay out of the switch.
- **m148 pin-adjacent: 1 Ne 11:7, ACCEPT from both lenses (wf_b335135c-798; decoys rejected).** Amend the pin's lines [3]–[4] (as published, not Stan's) to the engine's *and after ye have witnessed him ye shall bear record that it is the Son of God.* (20 syllables; w106 (f)). Stan's lines [0]–[1] and line [2] are unchanged. 1 Ne 8:7 reproduces its pin. 1 Ne 10:3 goes to review under the switch, and its pin keeps it.
- **Decision:** release the 621 under SEAM_FRAME_JOIN with the 38 held in switch-gate-held, plus the 1 Ne 11:7 pin amendment, as one train release. The held verses' engine classes are owed in Lane B.

## 35. SEAM_REASON_JD: the one published-changing oral verse (reason-jd a59e231; wf_a7ff42f0-4f4, 2026-12-06)

Both lenses rejected decoys X and Y.

- **Moroni 8:4, ACCEPT from both lenses. Release.** The 37-syllable published line splits before *for it grieveth me that …* (21 + 16). In this reason clause the *that*-clause is the extraposed subject of *grieveth*, not a complement of *speak*. m119 (a): "Finite trailing reason clauses (*for*, *because*): a21's join is lifted." If the *for* instead opens a new sentence, a22 has it stand anyway.
- Held verses with no published effect: 2 Ne 25:8, Alma 32:6 (both back to v5), and Moroni 7:37 (adds *Nay; / for it is by faith*, not in v5). They stay on their holds.
- **A21_INNER_SEAM is an engine class, not an open canon question.** readers-bofm's census found the engine putting a21's reason join (−2) at 80 seam scorings inside a reason clause (2 Ne 25:25 *For for this end / was the law given*). FW-REASON: "BoFM: a21–a23's join is lifted by m119 (a), so the break is taken by default like any clause seam". A lifted join has no force at any seam of a reason clause, so the −2 there is a fallback the canon does not allow. Each such seam scores as its own type (an S-d fronted adverbial is taken "only on size or another motivation", w54). A finite purpose clause keeps a21's join (m119 (a)). Fix, reach report, then gate.

## 36. SEAM_REASON_JD_INNER: the 2 published-changing oral verses (readers-bofm 04694fe; wf_edb41588-dd0, 2026-12-06)

Both lenses rejected decoys X and Y.

- **Jacob 1:18, REJECT from both lenses. Hold.** The candidate *For I, Jacob, and my brother Joseph / had been consecrated …* ends a line on a bare subject. FW-SEAM-SG-RETIRED (m105): "A subject never ends a line alone"; m117: "A pronoun subject with a bare name is a bare pronoun subject under the bar above." m127 does not reach it: "A pair with a bare member stays barred, and m105 still bars the break before the verb."
- **Moroni 7:16, REJECT from both lenses. Hold.** The candidate breaks after the subject *every thing which inviteth to do good, and to persuade to believe in Christ,* before *is sent forth*. The relative is restrictive, so no aside licenses the break (m105), and FW-SIZE "never creates a seam".
- **The switch is v5-unchanged.** It may ship with both verses in switch-gate-held. Lifting a21's −2 inside a reason clause is right (section 35); what these two verses show is that the −2 was masking the subject bar, which did not fire at a seam inside a reason clause. That is class **INNER_SEAM_SUBJECT_BAR**: m105 / m117 must bar the subject–verb break wherever it falls, a reason clause included. Fix, reach report, then gate; the two holds lift when it lands.

## 37. SEAM_A21_STACK: the 12 published-changing oral verses (readers-bofm a21-stack b70c248; wf_40705ec5-acd, 2026-12-06)

Both lenses rejected decoys X and Y. **No verse has ACCEPT from both lenses, so nothing is released, and the switch goes back for a re-cut rather than shipping.** Every change it makes is held, which means the rule itself is cut too wide.

- **Held by both lenses (REJECT/REJECT): Alma 10:16, Alma 33:21, Hel 2:10, Hel 5:37, Ether 1:34.** Held because one lens REJECTED and the other DOUBTED: Mosiah 9:10, Alma 22:7, Alma 30:46, Alma 46:30, Ether 2:23. Held on a split verdict: Alma 32:12 (over-merge DOUBT, atomicity ACCEPT) and 3 Ne 18:8 (over-merge ACCEPT, atomicity DOUBT).
- **Q1 width: no.** Neither a content clause under *it came to pass that* (Alma 10:16, Hel 2:10, Hel 5:37) nor an extraposed subject (Alma 32:12) followed by its own purpose clause is a stack. §2.2 l.312: "(Distinguish from a *single* subordinate complement, which binds under (A); and from *adverbial-purpose* "that"/`ἵνα`, which binds forward.)"; m119 (a): "Finite purpose clauses (*that … may/might*, and *lest* as negative purpose) keep a21's join at ordinary seams".
- **Q3 ordinary purpose chain: no.** One *that*-clause plus a purpose clause on its verb is the shape l.312 sets apart. The release the canon does license is narrower: a purpose clause after a coordinate content stack (Mosiah 18:10; 2 Ne 32:9, section 33). readers-bofm a31 then decides it structurally: "a purpose clause after a list splits off only when it belongs to the whole list; when it belongs to the last member it joins". In 3 Ne 18:8, *that they might drink of it* belongs to *give* alone, so a31 joins it and v5 stands.
- **Q2 negation: barred.** a21: "Never split inside the scope of a negation." Both lenses read the scope as the negated predicate's subtree. Ether 1:34's *that we may not understand* depends on *will not confound*, and Alma 33:21's *that ye might perish* depends on *would not cast*. Both stay joined. The engine has no such bar (class A21_NEG_SCOPE).
- **Alma 32:12 is the one open reach question.** *that ye may be humble, / and that ye may learn wisdom* is a two-member purpose series. a32 hands purpose stacks to a21 ("Purpose stacks (that … may/might) are a21 and unchanged"), and a21 (ii) lets "one member of a parallel series" start its own line. The lenses split on whether that reaches the first member. It stays held (m41), and the re-cut reports it alone so it can be re-gated on that one question.
- **Re-cut order:** (1) release a purpose clause only when it hangs on a coordinate stack of ≥2 indicative *that*-clauses **and** belongs to the whole stack under a31's structural test (attached to the stack's head, not its last member). Must-find Mosiah 18:10 and 2 Ne 32:9; must-not the 11 held here other than Alma 32:12. (2) Build A21_NEG_SCOPE: no a21 release inside the subtree of a predicate carrying *not*. Must-not Ether 1:34 and Alma 33:21. (3) Report Alma 32:12 under a21 (ii) separately. Then a fresh reach report and gate.

## 38. SEAM_SUBJECT_BAR_ALL: the 22 published-changing oral verses (readers-bofm reason-jd 7bc83e0; wf_d57a644e-eaf, 2026-12-06)

Both lenses rejected decoys X and Y in both packets. Each verse loses a published break between a subject and its verb, the cost Stan accepted under m105 ("The cost is that long subjects with no aside lose their break. - agreed"). The lenses checked each one for an aside the engine missed.

- **Release (ACCEPT from both lenses), 16 verses:** 2 Ne 3:14, 31:1, 3 Ne 12:28, Alma 2:22, 3:10, 7:17, 25:10, 31:14, 46:3, 50:22, 51:4, 51:6, 62:10, Ether 4:12, Hel 1:7, 8:10. Each removed break is a plain subject|verb break with no aside. FW-SEAM-SG-RETIRED: "A subject never ends a line alone." 2 Ne 31:1 *I, Nephi, / make* is the shape m117 names: "A subject with a bare name (*I, Nephi,*) never ends a line, at any length". 3 Ne 12:28 counts under the bound with its speech frame uncounted (FW-SIZE-FORMULAS).
- **Hold (REJECT from both lenses), 6 verses: the engine missed an aside, so the published break is its resumption.** FW-SEAM-SG-RETIRED: "The break between a subject and its predicate is taken only where a nonrestrictive aside on the subject stands between them, and it is then that aside's resumption".
  - 3 Ne 5:5: a *yea* restatement of the subject (*yea, as many as were found breathing out threatenings …*).
  - Alma 14:29: a describing participle clause on *the people* (*having heard a great noise*).
  - Alma 41:11: a parenthetical reformulation (*or I would say, in a carnal state*).
  - Alma 46:18: a describing *who*-relative on the pronoun *we*.
  - Hel 11:21: the apposition *both the Nephites and the Lamanites*.
  - Jacob 3:13: a describing relative on *this people* (*which now began to be numerous*).
- **Holds that lift:** Jacob 1:18 and Moroni 7:16 come back to v5 in oral with the switch on, so their section-36 holds can lift. Jacob 5:54, 6:2, Enos 1:3 and Ether 7:19 also return to v5.
- **Class SUBJECT_BAR_ASIDE_MISS:** the switch's aside test misses a *yea* restatement, a describing participle, a parenthetical with its own comment clause, a relative on a personal pronoun, a correlative apposition, and a describing relative on a noun inside the subject. Fix, reach report, then gate. The six holds lift when it lands.

## 39. SEAM_W181 (W181_EXCEPT_FRAMES): the 29 published-changing oral verses (readers-bofm w181-except dea98bb; wf_68c93027-93c, 2026-12-06)

Both lenses rejected decoys X and Y in both packets; every verdict carried a verbatim canon quote. Each verse loses a published break between a fronted *except* / *unless* clause and the main clause it opens. FW-KEEP-JD: "The join reaches fronted *except*, *unless* and *save* clauses as conditional frames (atu-nlp-wiki w181 (a) ...): length never releases them below the outer bound, and past it w103 (d) keeps them with their main clause; trailing exception clauses (w50, w57), an interrupting *save* and *save* as a preposition are unchanged."

- **Release (ACCEPT from both lenses), 28 verses:** Jacob 3:3, Mosiah 4:18, 11:20, 11:21, 11:23, 12:8, 20:20, 27:26, 27:27, Alma 2:25, 5:51, 8:16, 9:12, 30:48, 37:25, 39:9, 42:13, 54:9, 60:30, Hel 7:28, 8:26, 9:41, 10:11, 13:8, 15:2, 3 Ne 20:20, Ether 11:20, 12:34. Alma 42:13's trailing *except it should destroy the work of justice* keeps its own line, as the trailing case requires. Mosiah 11:23 and 12:8 are also reached by w100 (a), and the two rules agree.
- **Hold (over-merge DOUBT, atomicity ACCEPT), Hel 4:25:** the w181 seam is clean, but the joined line opens with *than they,*, which an earlier published break (*exceedingly more numerous / than they*) strands. That break crosses FW-BAR-CORREL ("separate the first term of a correlative from its second (... *better … than* ...)"). Per m41 the published lines stay until the comparative fix lands; then w181 re-gates this verse.
- **Class COMPARATIVE_THAN_SPLIT:** a published break between a comparative and its *than* term. v5 scan (calibrated on Hel 4:25): Hel 4:25, Hel 13:26 *ye are worse / than they*, 3 Ne 9:13 *were more righteous / than they*. *(Corrected 2026-12-06: the three breaks are input breaks already in v4-assembled; Hel 13:26's came from an overrides.json line set by batch spray 162e364. The engine keeps input breaks and never scores a seam at "/ than", so FW-BAR-CORREL's bar, which works when asked, is never asked. I had inferred "the engine makes the break" from "default build equals v5" without reading the input; readers-bofm verified the input lines.)*

## 40. SEAM_COMPARATIVE_THAN: the 7 changed oral verses (readers-bofm Lane B feec921 off 3baf234; wf_aca5bd43-a73, 2026-12-06)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch has two halves: (1) it joins a published comparative / *than* break, which FW-BAR-CORREL bars ("separate the first term of a correlative from its second (... *better … than* ...)"; the three targets are input breaks, see the section 39 correction); (2) it narrows the m105 word bar after *than*, so a than-term pronoun may end a line.

- **Release (ACCEPT from both lenses), 4 verses:** 1 Ne 17:34 (*Do ye suppose that our fathers would have been more choice than they / if they had been righteous?*: a short thought-verb content clause joins its frame, w124 (a), and the break falls before a trailing conditional); Hel 4:25 (*more numerous than they, / and except … God they must unavoidably perish*: the correlative joins and the except-frame keeps its main clause, FW-KEEP-JD; its section 39 hold lifts); Hel 13:26 (*Behold ye are worse than they;*; its 45-syllable second line has no open seam, so it is a FW-SIZE-OUTER m140 calibration item); Jacob 3:8 (*whiter than yours, / when ye shall be brought …*). Jacob 3:8 and Hel 13:26 ship only if their own switch-gate holds lift.
- **Hold, 3 verses, each a side effect of half (2):**
  - 3 Ne 11:40 (both REJECT): *whoso shall declare more or less than this, / and establish it for my doctrine, the same cometh of evil* breaks inside the free-relative subject before its verb; the m105 bar should still hold there.
  - 3 Ne 9:13 (REJECT / DOUBT): *O all ye that are spared because ye were more righteous than they,* left alone as a line. FW-ADDRESS: "Inside a longer turn the address stays with its clause (m65 ...)". The published layout breaks the correlative, so neither layout is right; it stays published (m41) until re-cut.
  - 3 Ne 7:18 (REJECT / DOUBT): the relayout also cuts *so great was his faith … / that angels did minister*, which FW-BAR-CORREL's w156 (b) weight joins below the bound.
- **Class THAN_END_SIDE_EFFECTS:** half (2) must not release the bar for a pronoun inside a subject clause (3 Ne 11:40), and the relayout it frees must still keep an address with its clause (3 Ne 9:13) and a *so … that* result clause with its degree word below the bound (3 Ne 7:18). Fix, then reach report, then gate; the three hold until it lands.

## 41. Overrides-bar audit: 13 published override breaks the engine bar refuses (readers-bofm audit 2026-12-06 at 2691989; wf_a43ea555-145, 2026-12-06)

readers-bofm placed every `overrides.json` break on the live parse and asked `grammar_bar` about it. Of the breaks it refuses, atu-method's triage (ledger notes on the classes named below, commit 875dcbb) found most are engine misfires on right lines: direct quotes read as indirect (W121_DIRECT_QUOTE_AS_INDIRECT), slot-filled frames, medial tags, bars read across a sentence end (ENGINE_BAR_MISFIRES), the naming bar (BAR_NAMING_SCOPE). Stan's and Stan-gold lines are kept (m92). The batch-set breaks that might be real crossings came here, each with the bar's own fix as the candidate. Both lenses rejected decoys X and Y; every verdict carried a verbatim quote.

- **Release (ACCEPT from both lenses), 6 verses:**
  - Mosiah 12:2: *Thus saith / the Lord, it shall come to pass …* becomes *Thus saith the Lord, / it shall come to pass …*. The frame takes its subject and closes by the cataphoric carve-out.
  - Alma 45:19: (a) *Behold, this / we know, that he was a righteous man;* joins; a fronted object waits for its verb (m104, FW-SEAM-SD's "bare pronoun or demonstrative"). (b) *the scriptures saith / the Lord took Moses unto himself;* joins. The words are not in any KJV verse (MetaV probe, with a calibration hit on Deut 34:5), so FW-QUOTE's citation clause does not make them a quotation and BoFM's a42 default binds.
  - Alma 30:44: *The scriptures are laid before thee, yea, / and all things denote / there is a God;* becomes *… before thee, / yea, and all things denote there is a God;*. FW-SEAM-SE keeps *yea* "on the line of the clause it opens", and FW-BAR-COMP's clausal object joins.
  - 2 Ne 15:11: *Wo unto them that rise up early in the morning,* joins a bare pronoun to its defining relative (FW-BAR-REL, FW-REL-BIND). The purpose line and the second relative keep their lines.
  - 2 Ne 29:14: *And I will show unto them that fight against my word and against my people, who are of the house of Israel,* joins. A defining relative on a bare pronoun, inside its clause; the line is under the bound.
- **Keep published (both REJECT; the bar misfires):**
  - Mosiah 4:24 *that: / I give not*: FW-BAR-LINEEND exempts "a citing complementizer that the corpus's quote-line practice keeps on the frame line". The overmerge lens notes the practice is stated in the citation clause, so its reach to a non-scripture quote is a reading.
  - 2 Ne 8:13: a relative on the unique *the Lord thy maker* describes; it does not define.
  - Mosiah 1:5: *that even our fathers would have dwindled* is the apodosis of *were it not for these things …*; the candidate would join it to the protasis's last purpose conjunct.
  - Alma 30:46: *yea, that ye will still resist …* is a reformulating second member.
- **Keep published, queued (m41):**
  - Jacob 6:2 (DOUBT / REJECT): the relative's head is *the day* or *the last time*.
  - Mosiah 4:2 (both DOUBT): *even less than the dust of the earth* is an afterthought, or it fills *viewed themselves*' predicative slot.
  - Ether 15:5 (both DOUBT): the published line leaves the content clause's protasis without its apodosis, and the candidate is about 40 syllables, past the bound. The likely right cut is at *Coriantumr, / that if …*, which is a new candidate and needs its own gate.
- **Engine:** the rejected rows are must-nots for the bar fixes (FW-BAR-LINEEND's citing-complementizer exemption, FW-BAR-REL on unique heads, a conditional's apodosis, *yea* second members).

## 42. SEAM_THAN_END_FIX (THAN_END_SIDE_EFFECTS): the 2 published-changing verses (readers-bofm Lane B 33eff30 off 21a00c6; wf_d80e531c-c48, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch withholds section 40's *than X, /* release where the than-term or a word above it is a subject, dislocated or vocative word whose head comes after the break (m105), and keeps an opening address that carries a clause from standing alone or in pieces before the clause it addresses (FW-ADDRESS: "Inside a longer turn the address stays with its clause (m65 ...)"). At 3 Ne 11:40, Alma 30:13 and 3 Ne 10:6 the build comes out equal to v5; 2 Ne 33:14 stays on review.

- **Release (ACCEPT from both lenses), 2 verses:**
  - 3 Ne 9:13: *O all ye that are spared because ye were more righteous than they, will ye not now return unto me,* / *and repent of your sins, and be converted,* / *that I may heal you?*. It closes the published *more righteous / than they* cut (FW-BAR-CORREL) and the address split from its clause. Line 1 is about 24 syllables. The purpose clause splits off because it belongs to the whole list (a31).
  - Mormon 9:15: *And now, O all ye that have imagined up unto yourselves a god who can do no miracles, I would ask of you,*. It closes the published *imagined up unto yourselves / a god* cut, a verb cut from its object (FW-BAR-COMP), and joins the one-member address to the frame it opens; the direct question keeps its own line (FW-PERFORMATIVE's precedence). The line is about 29 syllables.
- **Hold lifts:** 3 Ne 11:40 (build now equals v5) and 3 Ne 9:13 leave switch-gate-held. 3 Ne 7:18 stays held under W156_BREAK_BELOW_BOUND: its *Jesus Christ / that angels* cut is W156's length release, not this class.
- **Noted, not this change:** the overmerge lens flags 3 Ne 9:13's *and repent of your sins, and be converted,* (a pre-existing break in both layouts) as a possible m37 (c) shared-auxiliary series; it is outside this gate.

## 43. SEAM_BAR_NAMING_SCOPE (BAR_NAMING_SCOPE): the 22 published-changing oral verses (readers-bofm Lane B a8eae96 off 392d626; wf_bc10e772-fec, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch narrows the engine's naming bar to where the verb's own name or object is at or after the break; must-nots Jacob 1:11 *called by the people, / second Nephi*, 1 Ne 16:34 *which was called / Nahom*, Alma 27:26, Ether 9:31 keep it (calibrated in-script; a 219-split census keeps the bar at every real name). The packet showed v5 against the switch-on build, whole verse.

- **Release (ACCEPT from both lenses), 13 verses:** 2 Ne 6:2, 2 Ne 8:2, Mosiah 4:20 (*calling on his name, / and begging for a remission of your sins*: the published *begging / for* cut a verb from its prepositional object), Mosiah 16:12, Mosiah 25:12, Alma 13:4, Alma 13:6, Alma 13:8, Alma 19:16, Alma 23:17, Alma 29:13, Alma 42:31, 3 Ne 5:12. Most are m107 splits between two verbs that each carry a complement, or clause seams the bar wrongly held.
- **Hold at published lines (both REJECT or split), 9 verses, each with its own cause:**
  - Alma 46:14 (both REJECT): *called / by those who …* cuts a passive from its by-agent, which FW-SEAM-SC excludes from any seam; the naming bar held it by accident. Class PASSIVE_AGENT_CUT.
  - Alma 18:34 (both REJECT): *called by his Holy Spirit / to teach* cuts the verb from its open infinitival complement (FW-BAR-COMP); the parse varies (Alma 8:24, 42:31 have xcomp). A lever-2 parse repair.
  - 2 Ne 4:3 (both REJECT): the build leaves the address *Behold, my sons, and my daughters, who are …* standing alone (FW-ADDRESS); not the naming bar. Class LONE_ADDRESS_LINE.
  - Jacob 1:11 (both REJECT): the build cuts the coordinated names *second Nephi, / third Nephi, and so forth …*, a single remnant (FW-TEST-FWD, m37 (b)). The published *whoso should reign in his stead /* subject-alone cut (m105) is a separate defect to fix by a join only.
  - Hel 1:3 (both REJECT): the build splits off *Pahoran, Paanchi, and Pacumeni.*, an appositive with no clause, at the bound. Class W143_APPOSITIVE_JOIN_REACH.
  - Ether 2:1 (both REJECT): the class 1 (vii) failure the canon names. Aside classes.
  - Alma 5:37 (REJECT / ACCEPT): the build joins three address members into a 50-syllable line; w115 (c2) licenses splits between members. Class W115_ADDRESS_MEMBERS.
  - Alma 34:7 (DOUBT / REJECT) and Ether 3:2 (both DOUBT): a noun cut from its content clause, a review call (FW-BAR-REL, m95); both go to review in the build. Ether 3:2's lenses also flag the build's *art holy / and dwellest* pair split (6-word pair rule) and the published last line past the bound with an open seam.
- **Release condition:** the five held verses not on switch-gate-held today (Alma 46:14, Alma 18:34, Jacob 1:11, Hel 1:3, plus 2 Ne 4:3 if not already held) go on it before the switch ships, so the v5 diff is exactly the 13.

## 44. SEAM_BAR_BOUNDARY (ENGINE_BAR_MISFIRES, sentence-end part): the 5 published-changing oral verses (readers-bofm Lane B be248a7 off 392d626; wf_8fd79963-f28, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch narrows bars that misfired across a boundary: at a sentence boundary read from the parse tree, every bar but the speech-frame bar stands aside; at an independent coordinate clause with no subordinator, the speech-frame bar stands aside unless the clause is coordinated to the frame verb itself, and the shared-auxiliary bar holds only where the clause's verb form can take the first auxiliary. Must-nots kept: Alma 30:44 *denote / there is a God*, 3 Ne 7:18 *so great … / that angels*, 1 Ne 16:38, Moroni 10:4, Mosiah 2:21 *live / and move*, Mosiah 27:31. The packet showed v5 against the switch-on build, whole verse; each verse gains one break, words identical.

- **Release (ACCEPT from both lenses), oral, 5 verses:** 1 Ne 22:25 *and they know him; / and there shall be one fold*; Mosiah 27:17 *the angel spake unto Alma, / and he departed.*; 3 Ne 7:23 *the thirty and second year also. / And Nephi did cry* (FW-BAR-LINEEND exempts a postposed *also* that ends its clause; the published line joined two independent sentences); Moroni 7:21 *of which I said I would speak; / and I will tell you* (the conjunct is not backshifted, so not content of *said*); Moroni 8:22 *cannot repent; / and unto such baptism availeth nothing* (*availeth* is finite with its own subject, so it shares no auxiliary). Each is a clause conjunct with a subject of its own (FW-SEAM-SA), taken by default.
- **Not gated:** silent Moroni 8:22, where the switch also re-joins *wherefore, he that is not condemned, or he that is under no condemnation, cannot repent;*. It ships only if the silent published lines are unchanged, or after its own read.
- **Owed, not in this switch:** the conservative narrowing gave up right releases at 3 Ne 17:17 and Moroni 9:19 (*tongue cannot tell, / neither can it be written*, a conjunct of the frame verb itself); that is SPEECHFRAME_COORD_CONTENT. 1 Ne 14:30's lone *Amen.* stays barred by a different rule; the class question is with atu-nlp-wiki.

## 45. SEAM_SLOT_FILLED (COMPLEMENT_BAR_SLOT_FILLED, parts (a) + (b)): the 24 published-changing oral verses (readers-bofm Lane B 68cf392 off e6f9b35; wf_40455db4-2a9, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch lets the speech-frame and complement bars stand aside where the verb's object slot is already filled before the verb (a relative *which*, a fronted object) or by an echoed verb carrying the complement (Hel 5:9); a that-clause, ccomp or xcomp after the verb reopens the slot. The five triage rows (Hel 9:15, Jarom 1:9, Omni 1:6, Hel 5:9; 1 Ne 10:9 from sec. 18) are licensed with layouts unchanged. The packet showed v5 against the switch-on build, whole verse, so engine re-lays were judged with the freed seam.

- **Release (ACCEPT from both lenses), oral, 11 verses:** 1 Ne 5:21, Mosiah 3:3, Mosiah 18:29, Mosiah 29:9, Alma 6:5, Alma 13:14, Alma 34:36, Alma 37:32, Alma 62:50, 3 Ne 15:23, 3 Ne 17:2.
- **Hold at published lines, 13 verses:**
  - Both REJECT, the freed seam itself wrong (the clause after the frame is its content or purpose): 1 Ne 7:15 (*remember the words which I speak unto you, / that if ye go*: content of a thought verb, short, joins under w124 (a)); Jacob 2:12 (an appositive that-clause on *the word*, a review call; the re-lay also breaks a three-member series one-plus-two past the bound, FW-SERIES-W48); 3 Ne 18:33 (*that ye come not under condemnation*, a purpose or content clause either way, joined).
  - Both REJECT, the freed seam right or moot but an engine re-lay leaves a fragment: Mosiah 2:9 (*which he spake / and caused to be written*: two verbs sharing one fronted object, FW-BAR-COMP's fronted-object clause and the pair rule); Alma 7:20 (*from that which is right / to that which is wrong*: a range cut, the second half predicates nothing); Alma 40:5 (*or a second time,* left alone inside a dislocated subject).
  - Alma 56:44 (both REJECT): the re-lay moves *my sons* off *what say ye* (FW-ADDRESS: "Inside a longer turn the address stays with its clause"). One lens also called the published one-liner Stan's line, because atu-method's packet at first said so. It is a batch override (a73b5fe, 2026-05-23), not Stan's; the packet was corrected mid-run, and both lenses' FW-ADDRESS ground stands without it.
  - Both DOUBT, freed seam right but the re-lay wrong: 1 Ne 15:11 (the Lord's quoted words, *If ye will not …*, take their own line, but the re-lay drops three published breaks into a 43-syllable line with open seams; outer-bound review); 2 Ne 29:11 (the re-lay is better except *the words / which I speak unto them* cuts a defining relative, FW-REL-BIND); 3 Ne 28:18 (the published *But this much / I know* cuts a fronted object from its verb and is barred, but the re-lay adds a break before the content and drops one before *uniting*, an a70 call).
  - Split verdicts, the cataphoric *this much … (that)* frame: Mosiah 13:10 and Alma 7:8 (REJECT / ACCEPT). One lens reads the content clause as reopening the slot and joining under w124 (a) or the performative default; the other reads *this much* as filling it (w93's cataphoric carve-out) with the content postponed past the predicate. *(Corrected 2026-12-07: this line said "as published at Mosiah 4:30"; v5 publishes Mosiah 4:30 joined, "But this much I can tell you, that if ye do not watch …", and readers-bofm's must-not holds that joined line. Skousen breaks before the content at all seven fronted sites; atu-nlp-wiki w187, in audit.)* Held under m41; the class goes to review.
  - Moroni 2:1 (ACCEPT / DOUBT): a break before an appositive with its own relative (*his disciples, / the twelve whom he had chosen*) on a 20-syllable line; licensed, but the lean at this length is to keep.
- **Release condition:** the 13 held verses go on switch-gate-held.txt before the switch ships, so the v5 diff is exactly the 11.

## 46. SEAM_W115A rebuilt, de-stacked (W115_PERFORMATIVE_JOIN_DEFAULT): the 25 published-changing oral verses (readers-bofm Lane B 5159ad8 off cfaddfa; wf_cf97d4b3-93e, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch carries FW-PERFORMATIVE's precedence only: after a first-person frame, a direct question, command or wish shown in its own clause, with no subordinator before it, takes a clause seam by default. A content with no mood change stays under w121 (b)'s join-default alone; one join-default per seam is asserted corpus-wide (atu-method ruling, ledger 8bb5a55). The packet showed v5 against the switch-on build, whole verse.

- **Release (ACCEPT from both lenses), oral, 19 verses:** Mosiah 4:23, 12:1, 12:26, 29:8, Alma 5:6, 5:9 (the canon's own anchor), 5:11, 5:16, 5:19, 5:20, 5:30, 5:57, 7:15, 26:33, 32:10, 39:17, Hel 9:26, 3 Ne 12:34, 12:44.
- **Hold at published lines, 6 verses.** In every one the lenses call W115A's own break right; what fails is elsewhere:
  - Mosiah 26:29 (both DOUBT): the precedence takes *I say unto you, / Go;*, and the floor (FW-RBAR-FLOOR, "Look, /", "Repent ye, /") then bars *Go; /*, so *Go* joins the independent clause *and whosoever transgresseth … him shall ye judge* and the published S-a break is lost. When the precedence and the floor cannot both be met, no canon text says which yields. To atu-nlp-wiki; published lines stay (m41).
  - Alma 24:13 (both DOUBT), Alma 26:36 (both REJECT), 3 Ne 14:1 (DOUBT / ACCEPT): the build also re-lays lines the switch does not govern - a purpose clause split off (Alma 24:13), a fronted clause joined to its main clause and a bare appositive *wanderers in a strange land.* stranded (Alma 26:36), a published AICTP-frame break dropped (3 Ne 14:1).
  - Alma 37:45 (REJECT / DOUBT) and 3 Ne 13:25 (both REJECT), both already held: the re-lay joins published lines past the bound with open seams (Alma 37:45, about 56 syllables) or cuts *ye are they / whom I have chosen* (a defining relative, 3 Ne 13:25).
- **Release condition:** the 6 go on switch-gate-held.txt before the switch ships, so the v5 diff is exactly the 19. Owed: readers-bofm names why the build re-lays the four non-held verses outside the switch's seam (drift from v5 in the default build, or a knock-on of the new seam).

## 47. SEAM_SPEECHFRAME_PURPOSE (SPEECHFRAME_PURPOSE_EXEMPT): the 9 published-changing oral verses (readers-bofm Lane B b826279 off 1c6bcea; wf_ea80c687-22b, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch stops the speech-frame bar's line trigger from treating a finite purpose that-clause after a speech verb as the frame's content (Hel 9:16; its layout does not move, the break being an input break already in v5); a21's purpose join-default still weighs every released seam. The packet showed v5 against the switch-on build, whole verse; atu-method corrected one packet note (2 Ne 9:3) that described the switch-off build instead of v5.

- **Release (ACCEPT from both lenses), oral, 7 verses:** 2 Ne 6:4, 2 Ne 9:3, Mosiah 2:15, Mosiah 11:28, Mosiah 20:19, Alma 30:34, 3 Ne 5:13. Each splits a purpose clause whose joined line runs past m122's 17-word calibration point ("a calibration point, the length at which an average alternative break wins, not a cut-off", FW-KEEP-CEIL); 2 Ne 9:3 also rejoins *because of the blessings …* (a phrase with no predicate) to the purpose clause it modifies.
- **Hold at published lines, 2 verses:**
  - Mosiah 3:4 (both REJECT): the candidate puts two coordinated that-members on one line and takes the first off *declare unto thee*; a32 keeps the first member with its word and gives later members a line, and the nested purpose pair *that thou mayest declare … that they may also be filled with joy* (16 words) stays joined under a21.
  - 3 Ne 21:2 (REJECT / DOUBT): the new break falls inside a fronted *when*-frame, leaving *that when … shall be made known unto the Gentiles* (43 words) with no main clause; not open under FW-SIZE-OUTER.
- **Release condition:** Mosiah 3:4 and 3 Ne 21:2 go on switch-gate-held.txt before the switch ships, so the v5 diff is exactly the 7. readers-bofm's attachment question (require the purpose clause to hang on the frame verb itself) is moot for this release: its only layout change was 3 Ne 21:2, which is held.

## 48. SEAM_FJ_SPAN_EXTENT (FJ_SPAN_EXTENT): the 22 published-changing oral verses (readers-bofm branch fj-span-extent 12a11f1 off 1c6bcea; wf_a88bc6ee-9e2, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch reads a fronted frame's extent as its own words, first to last, not the parser span a stray period or comma pair had stretched past the seam (FW-PUNCT), so FW-KEEP-JD's frame join now reaches 3 Ne 11:33 and its kind. The packet showed v5 against the switch-on build, whole verse, read-aloud only. Not gated: the 31 verses review-held with the switch on (published layout kept), and Mosiah 16:6 and Alma 9:32 (already equal to v5). None of the 22 published layouts is Stan's; Mormon 4:4's is a batch override (0aa0e32) equal to the candidate.

- **Release (ACCEPT from both lenses), oral, 14 verses:** 1 Ne 8:13, 1 Ne 19:20, 2 Ne 1:24, 2 Ne 2:13, Mosiah 9:11, Mosiah 11:25, Alma 12:35, 3 Ne 11:23, 3 Ne 11:33, 3 Ne 13:30, 3 Ne 18:20, 3 Ne 23:5, 3 Ne 27:6, Mormon 4:4. Each joins a fronted temporal, conditional, *except* or free-choice frame to its first main clause, within the bound (3 Ne 18:20 at exactly 35, both lenses counting). 3 Ne 11:23 releases the performative at its *that* (past the bound joined whole), keeping the *whoso* frame with its clause.
- **Hold at published lines, 8 verses:**
  - Hel 10:9, Hel 12:14, 12:16, 12:20, 12:21 (both REJECT): the candidate puts a direct quotation with its own speaker (imperative, address to the mountain, earth or waters; the Lord's *thou*, *my*) on one line with its *if ... say* frame and the main clause. FW-ADDRESS / m33: "a quotation with its own speaker starts a new line". The frame join does not reach across a quotation inside the frame.
  - 3 Ne 3:8 (both REJECT): the switch takes the join away where *with an oath* stands between the if-frame and *ye shall not be destroyed*, splitting protasis from apodosis below the bound. FW-KEEP-JD's interrupting piece is an interposed *for*-clause (2 Ne 9:16), and its aside lift "does not reach ... a w101 frame".
  - Mosiah 21:23 (both REJECT): the final inverted-conditional join is right, but the candidate also leaves *And the king* alone on a line before its participial aside (FW-RBAR-SUBJ, m105: a subject never ends a line alone).
  - Mormon 9:25 (DOUBT / ACCEPT): the *whosoever* topic is resumed by a fronted *unto him*, while the builder's must-nots Mosiah 26:35 (*them*) and 3 Ne 15:1 (*him*) treat a topic resumed by a fronted object as outside the join. No canon sentence draws that line (framework grep, 2026-12-07), and w137 (b) joins every free-choice frame; the case goes with CLAUSE_SEAM_TYPED_AS_MEMBER's fronted-object fix (Mosiah 26:29).
- **Release condition:** the 8 go on switch-gate-held.txt before the switch ships, so the v5 diff is exactly the 14; the two moved calibration fixtures (2 Ne 30:1 in OUTER_CONTENT2, 3 Ne 11:40 in THAN_END_FIX) are re-keyed; the gate is re-described against v5 at the merge base and any verse whose candidate moves comes back here.

## 49. SEAM_SUBJ_INTERPOSED (FJ_SPAN_EXTENT follow-up (3), re-scoped): the 10 published-changing oral verses (readers-bofm branch fj-followups 96a6122 off 311bbd9; wf_140ef907-fab, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch bars the break right after a subject's own last word when a piece of the predicate (an adverbial or participle clause, a speech tag) stands between subject and verb; a subject ending on its own nonrestrictive aside, and the break after the interposed piece, are untouched (FW-RBAR-SUBJ, m105: "a subject never ends a line alone"). Follow-up (3) turned out not to be FJ's: Mosiah 21:23's stranded *And the king* comes from split_line with FJ_SPAN_EXTENT off too. The packet showed v5 against the switch-on build, whole verse, read-aloud; it skipped Jacob 2:9 (review-held) and Mosiah 9:3, 18:18, 18:32 (equal to v5). None of the 10 published layouts is Stan's. Its sibling SEAM_FJ_NONCLAUSAL_PIECE (follow-up (2)) moves only 3 Ne 3:8, to v5's own lines, and was cleared with no lens gate.

- **Release (ACCEPT from both lenses), oral, 9 verses:** 1 Ne 21:20, 2 Ne 10:10, Jacob 4:17, Alma 2:30, Alma 19:22, Alma 26:20, Alma 35:2, Alma 51:20, Mormon 6:15. Each joins a subject the published layout left alone with the piece interposed before its verb, keeping the break at the verb's resumption; 2 Ne 10:10 joins a speech tag inside the clause it attributes (a34); Alma 19:22's change is the fronted temporal *as*-frame join in its last sentence (FW-KEEP-JD), its first sentence already v5.
- **Hold at published lines, 1 verse:** Mosiah 21:23 (DOUBT / ACCEPT). The final inverted-conditional join is right (w101 (a)), but the candidate also drops the published break *... with his guard, / discovered*, an S-a seam at the participle clause's far edge that m87 takes by default and this switch does not bar; the over-merge lens finds no ratified join-default for that join. Owed: carry the w101 join alone and keep the S-a break.
- **Release condition:** Mosiah 21:23 goes on switch-gate-held.txt before the switch ships; 2 Ne 10:10 and Alma 19:22 leave their hold lists only on the whole-verse check, so the v5 diff is exactly the 9.

## 50. SEAM_FJ_RESUMPTIVE_OBJ (FJ_RESUMPTIVE_OBJ): the 6 published-changing oral verses + Mormon 9:25 (readers-bofm branch fj-resumptive-obj 96c04ac off 3760415; wf_fca69cae-ee5, 2026-12-07)

Both lenses rejected decoys X and Y; every verdict carried a verbatim quote. The switch lets a bare third-person object pronoun that resumes a fronted free-choice topic (*whosoever will come, him will I receive*) pass frame_join_site's walk, as an oblique one (*unto him will I confirm*) already did; w137 (b) joins every free-choice frame (w136), and the fronted resumptive is its main clause's own word (m104), not an interrupting piece (2 Ne 9:16's interposed *for*-clause). The packet showed v5 against the switch-on build, whole verse, read-aloud; Mosiah 29:15 and 3 Ne 21:20 go to review with the switch on (past the bound) and keep v5. Mormon 9:25, held at sec. 48 on the obj/obl question, was re-gated. None of the 7 published layouts is Stan's.

- **Release (ACCEPT from both lenses), oral, 6 verses:** Mosiah 26:35, 3 Ne 9:14, 3 Ne 9:20, 3 Ne 9:22, 3 Ne 15:1, Mormon 9:25. Each joins a *whoso* / *whosoever* frame to its resumptive main clause within the bound (3 Ne 9:20 at 33 syllables); where the published layout broke between the frame's own two predicates (Mosiah 26:35, 3 Ne 9:22, 3 Ne 15:1), the first line was a frame part that does not close, so FW-GUARD bars that break whatever m107 weighs.
- **Hold at published lines, 1 verse:** Mormon 8:14 (both REJECT). Its frame join is right, but the whole candidate also cuts *that no one shall have them / to get gain* (14 syllables), a same-subject purpose infinitive below the bound (w135 (a) keep; w135 (c) opens the seam only past the bound). That split is the shipped engine's, present with the switch off; it goes with W135_BELOW_BOUND.
- **Release condition:** Mormon 8:14 stays on ud-fold-held / goes on switch-gate-held, and Mormon 9:25 leaves switch-gate-held on the whole-verse check, so the v5 diff is exactly the 6; the three re-keyed fixtures (FJ_SPAN_EXTENT must-not to Mosiah 1:6; guard rows to Mosiah 18:30 and Mosiah 1:6) hold with the switch on.

## 51. Mosiah 21:23 released on the verdicts of sections 48 and 49 (SEAM_SA_DEFAULT_KEEP, readers-bofm branch sa-default-drop 443acfe off 3760415; no new lens run, 2026-12-07)

SEAM_SA_DEFAULT_KEEP reads an interposed clause's far edge on its own last word, not a parser span stretched by the sentence-final period hung on *gates* (FW-PUNCT); the S-a default (m87) then takes v5's *... with his guard, / discovered*. Its only reach is Mosiah 21:23 (Alma 13:18 and 43:25 sit past the outer bound with a non-predicating left side, unchanged). With the switch on, Mosiah 21:23 equals v5 except its last sentence, the shipped w101 join *And had they been the priests of Noah he would have caused that they should be put to death.* That exact join was judged right by both lenses at section 48 (each rejecting the verse only for *And the king* alone, now gone) and by both at section 49 (the over-merge lens's DOUBT rested only on the dropped *guard, / discovered* break, now restored: "carry the w101 join alone and keep 'guard, / discovered'"). Every part of the candidate has therefore passed both lenses. **Release, oral: Mosiah 21:23**, to leave switch-gate-held on the whole-verse check against this candidate.

## 52. 1 Ne 12:19 single-verse release under m140 (engine at readers-bofm d0ef3b5 + FJ_WALK_SPAN retired; wf_6a2d0977-787, 2026-12-07)

Found beside Stan's 1 Ne 12:19 flag (readers-bofm f9a8d221 15:33:52Z, on the *according to the word of the angel* break, which is unchanged here and went to atu-nlp-wiki as a class question). The verse has been on switch-gate-held.txt since 014152d, so v5 keeps a pre-12-05 cut, *and because of the pride of my seed, / and the temptations of the devil, I beheld …*. The current engine joins the sentence into one line of about 39 syllables. It has no seam open past the bound: the *because of* pair (FW-WT-PAIR) and the S-d seam after the fronted phrase both leave a first part that does not predicate, and *beheld / that* is barred (FW-BAR-COMP). The published cut is in m140's "barred only by the outer-bound closure" group, so the engine's long line replaces it after the gate. atu-method's first reading (ledger d586070: "m140 does not reach it") left that group out, and readers-bofm's pushback corrected it. Packet: the private lane-b gate packet for this verse (words identical).

| Item | Over-merge | Atomicity |
|---|---|---|
| 1 Ne 12:19 | ACCEPT | ACCEPT |
| Decoy X (Mosiah 18:16 joined) | REJECT | REJECT |
| Decoy Y (2 Ne 8:23 *put it / into*) | REJECT | REJECT |

Both decoys caught. **Release, oral: 1 Ne 12:19**, to leave switch-gate-held on the whole-verse check against this candidate. The line stays a gold-pilot calibration item (m140).

## 53. SEAM_W187_THIS_MUCH_SPLIT (W187_THIS_MUCH_SPLIT): the 3 published-changing oral verses on no hold list (readers-bofm branch w187-this-much f72fd8d + overrides 512bfe3, base f7189b2; wf_7ef47b38-5f0, 2026-12-07)

Carries atu-nlp-wiki w187 (a) (FW-BAR-COMP, "A forward-pointing object fills the slot"). Alma 30:49 is reached by the ruling's wording, not its site list: *This will I give unto thee for a sign, / that thou shalt be struck dumb*, *this* the fronted object of *give* with the content in apposition; both lenses read the wording as covering it (the ruling names no verb class; its ground is apposition to a demonstrative). Packet: the private lane-b gate packet for this switch (words identical).

| Item | Over-merge | Atomicity |
|---|---|---|
| Alma 7:8 | ACCEPT | ACCEPT |
| Alma 45:19 | ACCEPT | ACCEPT |
| Alma 30:49 | ACCEPT | ACCEPT |
| Decoy X (Mosiah 18:16 joined) | REJECT | REJECT |
| Decoy Y (2 Ne 8:23 *put it / into*) | REJECT | REJECT |

Both decoys caught. **Release, oral: Alma 7:8, Alma 45:19, Alma 30:49.** Not released here: Mosiah 4:30, Alma 18:3, Alma 40:21 stay review-held (a content line past the bound with no open seam keeps its published layout, FW-SIZE-OUTER, m41; moving them is an m140 question per published break, not w187); Mosiah 13:10 and 3 Ne 28:18 (switch-gate-held) are gated as whole verses in the next section; Hel 9:15 and 2 Ne 7:11 already equal v5.

## 54. W187 held ruled sites, whole verses: Mosiah 13:10 and 3 Ne 28:18 (engine at readers-bofm w187-this-much f72fd8d, base f7189b2; wf_e2f2e02f-aad, 2026-12-07)

Both verses are on switch-gate-held.txt (3 Ne 28:18 also ud-fold-held.txt), so the whole engine verse was gated, not only the w187 seam.

| Item | Over-merge | Atomicity |
|---|---|---|
| Mosiah 13:10 | ACCEPT | ACCEPT |
| 3 Ne 28:18 | DOUBT | DOUBT |
| Decoy X (Mosiah 18:16 joined) | REJECT | REJECT |
| Decoy Y (2 Ne 8:23 *put it / into*) | REJECT | REJECT |

Both decoys caught. **Release, oral: Mosiah 13:10**, to leave switch-gate-held on the whole-verse check against its candidate (*But this much I tell you, / what you do with me, …*).

3 Ne 28:18: both lenses accept the w187 part (v5's m104-barred *But this much / I know* repaired, the break before *they did go forth*) and both reject the engine's second change, the join *and did minister unto all the people, uniting as many to the church …*. The seam before *uniting* is S-a: the a70 readers both found the clause supplementive (readers-bofm v3-adjudication/participle-supplement.json, ref 3nephi 28:18: A "how they ministered", B "what they did ministering"; verified), and FW-ACT takes an S-a break "unless a ratified join-default or the read-aloud test affirmatively joins it". Both lenses name the right verse as the candidate's first two lines followed by v5's last three:

    But this much I know, according to the record which hath been given--
    they did go forth upon the face of the land,
    and did minister unto all the people,
    uniting as many to the church as would believe in their preaching; baptizing them,
    and as many as were baptized did receive the Holy Ghost.

Every line of it has passed both lenses. **Cleared for 3 Ne 28:18: exactly this layout**, through its overrides.json entry (512bfe3 gives lines 1–2; the entry must also break before *uniting*), with the whole-verse check against it. The engine's miss is filed as A70_SUPPLEMENTIVE_NOT_TAKEN.

## 55. SEAM_SHORT_QUOTE_FRAME_JOIN (SHORT_QUOTE_FRAME_JOIN, w188 (a)): the 7 published-changing verses, read-aloud band, whole verse (readers-bofm branch short-quote 669e462, base bda5d35; wf_6cf72857-829, 2026-12-07)

None of the 7 is on a hold list, in overrides.json or in final-pins.json; publish view on = v5 except exactly these 7 (readers-bofm reach report). Packet built from the reach report with each PUBLISHED block asserted equal to the v5 file and words asserted identical.

| Item | Over-merge | Atomicity |
|---|---|---|
| 1 Ne 11:19 | ACCEPT | ACCEPT |
| 1 Ne 11:30 | ACCEPT | ACCEPT |
| 1 Ne 11:31 | ACCEPT | ACCEPT |
| 1 Ne 11:32 | ACCEPT | ACCEPT |
| 1 Ne 13:1 | ACCEPT | ACCEPT |
| 1 Ne 14:18 | ACCEPT | ACCEPT |
| 3 Ne 12:22 | ACCEPT | DOUBT |
| Decoy X (Mosiah 18:16 joined) | REJECT | REJECT |
| Decoy Y (2 Ne 8:23 *put it / into*) | REJECT | REJECT |

Both decoys caught. **Release, both bands: 1 Ne 11:19, 11:30, 11:31, 11:32, 13:1, 14:18**, each exactly *saying: / Look!* joined to *saying: Look!*, every other line as v5 (the silent-band lines of 11:31 / 11:32 that already differ from v5 in the base build are not part of this release; the whole-verse check is against v5 with only the join).

3 Ne 12:22: both lenses agree w188 (a) reaches it by its wording (a whole two-word quote, *Thou fool*, after the third-person frame *whosoever shall say*; its site list is a census, not a limit), and that joining *Thou fool* moves toward the canon. The atomicity lens doubts the verse as a whole: the candidate line *and whosoever shall say, Thou fool,* is the whole subject (a *whosoever* free relative) with its predicate *shall be in danger of hell fire* on the next line, which m105 bars (*"a subject never ends a line alone; the break after a subject is taken only where a nonrestrictive aside on it intervenes"*); the verse's own previous line keeps that shape whole (*And whosoever shall say to his brother, Raca, shall be in danger of the council;*). The cut predates the switch (v5 has it). **Held at v5 (m41)**: readers-bofm puts it on switch-gate-held. The layout both lenses' readings point to is the full join *and whosoever shall say, Thou fool, shall be in danger of hell fire.* (about 17 syllables), filed as SUBJECT_BAR_FREE_RELATIVE; it is released when that build is gated.

## 56. SEAM_W190_TRAILING_ATTRIBUTION_JOIN (W190_TRAILING_ATTRIBUTION_JOIN, w190 (a)): the 9 published-changing verses, read-aloud band, whole verse (readers-bofm branch w190-attrib dc3c3c0 + 472372f, base 4b11c06; wf_664e62f2-427, 2026-12-07)

Packet from the reach report's publish view (pins and holds applied), each PUBLISHED block asserted equal to the v5 file and words asserted identical; Skousen not shown to the lenses.

| Item | Over-merge | Atomicity |
|---|---|---|
| 1 Ne 12:19 | ACCEPT | ACCEPT |
| 2 Ne 2:30 | ACCEPT | ACCEPT |
| 2 Ne 6:9 | DOUBT | REJECT |
| Mosiah 26:34 | ACCEPT | ACCEPT |
| Alma 12:22 | ACCEPT | ACCEPT |
| Alma 30:50 | ACCEPT | ACCEPT |
| Hel 8:20 | ACCEPT | ACCEPT |
| 3 Ne 28:23 | ACCEPT | ACCEPT |
| Mormon 8:16 | ACCEPT | ACCEPT |
| Decoy X (Mosiah 18:16 joined) | REJECT | REJECT |
| Decoy Y (2 Ne 8:23 *put it / into*) | REJECT | REJECT |

Both decoys caught. **Release: 1 Ne 12:19 (through m140-released; its reason-pair line stays whole), 2 Ne 2:30, Mosiah 26:34, Alma 12:22, Alma 30:50, Hel 8:20, 3 Ne 28:23, Mormon 8:16**, each exactly its candidate. Mosiah 26:34 is not on the wiki's list; both lenses read FW-SEAM-SC's "whatever its sense" and the speaker *the Lord* as reaching it (the list is "the wiki's count, before readers-bofm's reach report").

**2 Ne 6:9 held at v5 (m41)**: the w190 join is right, but the engine then cuts the joined 35-syllable line inside *should scourge him / and crucify him*, which FW-WT-SHAREDAUX weights toward joining (two verbs under one modal, the second object referring back), and sets the attribution, which covers both verbs, on the second alone. The layout the lenses point to is the whole line *and after he should manifest himself they should scourge him and crucify him, according to the words of the angel who spake it unto me.* (35 syllables, within the bound). Filed as a must-find under FOLD_EXPOSED_ENGINE_MISREADS (a), the shared-auxiliary pair weight not firing.

Not reached by the weight, routed (atu-method's design calls): **3 Ne 1:20** - its break is an input break the engine never scores; extend the existing `w143_join` input pass with w190's site test (the same pass, not a new integration shape), calibrated with 3 Ne 1:20 as must-find and the interrupting / fronted must-nots, then gated. **Hel 9:15** - the D4 repeated-opener sign misfires on *according as* (a subordinator) / *according to* (a preposition); a must-find under D4_REPEATED_OPENER_MISFIRE (compare the opener with its fixed or mark partner). Its silent-band side effect (the one D4 sign breaking a join-default line) is unpublished and goes with that fix.

## 57. Noun *that*-clause review: the 11 sites held at the FRAME_JOIN release (2026-12-09)

Two independent readers classed each site from the text without punctuation (m95). They agree on all 11.

| class | verses | outcome |
|---|---|---|
| restrictive noun clause | 3 Ne 15:2, 18:5, Ether 1:4 | barred (w93); joined lines stand |
| complement of a verb phrase | 1 Ne 10:10, 3 Ne 18:39, 2 Ne 26:30, Alma 57:24 | not an appositive; joined lines stand until indirect-speech weighing (w121 (b)) is built |
| purpose or result | 1 Ne 17:41, Ether 3:22 | purpose join-default (w196, m122) |
| nonrestrictive appositive | Alma 18:5, 19:33 | break licensed and taken by default (w93, w96); owed a two-lens gate on the candidate |

Ledger class: NOUN_APPOS_REVIEW_SUBCLASSES.

Two-lens gate on the candidates (both bad decoys rejected by both lenses):

- Alma 18:5 and Alma 19:33: both lenses accept. Release.
- Ether 3:14 (w177 (a), break before *and that eternally*): over-merge accepts, atomicity rejects (*even they who shall believe on my name* would follow a line it does not amplify). Held at the published lines (m41).

## 58. W135_BELOW_BOUND and A21_NEG_SCOPE (2026-12-09)

Scope of the negation hold, decided by atu-method: the walk stops at a clause with its own subject; negative questions (2 Ne 4:32), *lest* clauses (Alma 34:40) and *save* / *except* clauses (Alma 61:9) are outside it.

Two-lens gate, both bad decoys rejected by both lenses:

- Mosiah 2:9, *for I have not commanded you to come up hither to trifle with the words which I shall speak,* on one line: both accept.
- Mosiah 2:9, break before *and caused to be written, saying:* : both reject. The verse therefore ships as a pin of the join with the other lines as published (m148); exit is class SB_PRED_PAIR_IN_RELATIVE.
- Mormon 5:11, *had not repented that they might have been clasped* on one line: both accept; releases with the switch once the exclusions are built.

## 59. Alma 58:20 (2026-12-10)

Stan's three lines (w195) ship as a pin without a gate (m92). The last line, *and did cut off the spies of the Lamanites that they should not return to the city.* (w196 join), passed both lenses; both bad decoys were rejected. The whole verse is pinned as those four lines.

## 60. Re-run of gates 57 to 59 without punctuation (2026-12-10)

Those three packets showed the edition's punctuation, against m95. Re-run stripped, every item returned the same verdict (Alma 18:5, 19:33, 58:20 last line and Mormon 5:11 accepted; Ether 3:14 and the Mosiah 2:9 *and caused* break rejected; bad decoys rejected). Packets from here on are punctuation-stripped.

## 61. 1 Nephi 13 relative clauses (w198, 2026-12-10)

Both lenses accept the breaks in 13:5, 12, 23, 24, 26, 28, 32, 34, 35 and 39 (13:23 also drops the old break inside *which he hath made unto the house of Israel*). All three bad decoys were rejected by both, *blessed are they / who shall seek* among them.

Held at the published lines (m41), to be shown to Stan:

- 13:29 *the book / which were plain*: both reject (the relative stands before the main verb and reads as modifying *book*).
- 13:30: *lands / which is the land* fails atomicity; *thy seed / which are among thy brethren* fails over-merge.
- 13:38 *the book of the Lamb of God / which had proceeded*: atomicity rejects.
- 13:40 *the truth of the first / which are of the twelve apostles*: atomicity rejects.

## 62. INV_COP release (2026-12-10)

Both lenses accept, bad decoys rejected (text without punctuation):

- Alma 26:5: *Behold, the field was ripe, / and blessed are ye, / for ye did thrust in the sickle,* (a first candidate without the break before *for* failed over-merge).
- Ether 13:10: *And then cometh the New Jerusalem; / and blessed are they who dwell therein,*.
- 1 Ne 2:1: *and said unto him: / Blessed art thou Lehi, because of the things which thou hast done;*.

The Ether 13:10 and 1 Ne 2:1 class pins (atu-method, 2026-12-04) release to these lines.

Addendum to sec. 61 (2026-12-10): Stan set 13:29 and 13:30 in their own lines (w200, w202, w203), over the 13:29 rejection; they ship without a gate (m92). 13:38, 13:40 and 13:30 *lands / which*, *thy seed / which* stay held (w201).

## 63. Alma 56:22 (W135/A21, 2026-12-10)

*that they might not pass us by night nor by day to make an attack …* on one line: both lenses accept, the bad decoy rejected. Mormon 5:11 passed at secs. 58 and 60. The reading of *past the bound* stays as built (readers-bofm's measurement: the line reading loses three gated breaks and fixes neither target); 1 Ne 18:18, Alma 31:26, 51:5 and 51:17 stay held.

Released (secs. 58, 62, 63): readers-bofm b578936, sw v484. v5 changes exactly Alma 26:5, Alma 56:22, Mormon 5:11, 1 Ne 2:1; live files match the commit. Alma 26:5 and 1 Ne 2:1 are pinned to the gated lines because the engine also moved ungated lines in them (m148). Ether 13:10's accepted two lines did not ship (PAIR_JOIN_AT_CLAUSE_SEAM).

## 64. W176 / W193, coordinated opening clauses (2026-12-10)

Release: 1 Ne 3:15, Alma 5:26, Alma 21:5, Alma 22:18, Hel 15:12, Moroni 6:7 (both lenses accept; bad decoys rejected). At Alma 22:18 the atomicity lens called the new join of *when the king had said these words* with *he was struck* right and objected only to the published break before *as if he were dead*, which this change does not touch; that break goes to a later class.

Held: 2 Ne 26:15 (over-merge rejects the line from *and after they shall have been brought down* to *shall be written*).

Released: readers-bofm 2725a91, sw v486. v5 changes exactly the six verses; live files match the commit. Hel 15:12's 12-03 SEAM_BARE_AUX hold was lifted with it; its rejoined *and be hunted* was in the packet and accepted (m37 (c)). The polysyndetic validator now skips a bare member under a shared modal.

## 65. Stan's hand edits, round 1 (2026-12-10)

No gate (m92, m149). readers-bofm cf7edda, sw v485: 79 verses, 1 Ne 11:34 to 16:21, published as pins. Verified by atu-method: the v5 changes are exactly the edited verses in the folder snapshot against base 562f43f, each equals Stan's lines, words unchanged, live files match the commit. Pushed with --no-verify on Stan's OK (the validators counted some of Stan's breaks).

Same day, Mosiah 18 (18 verses): readers-bofm a41303f, sw v487, pins, no gate. Verified: v5 changes exactly Stan's 18 verses, words unchanged, live files match. Stan's note on this round: only clear instances are broken, so an unchanged line is not an approval.

## 66. Stan's read: a second phrase of the same role (2026-12-10)

Not a gate and not a ruling; nothing changed. After 1 Ne 16:12 (*into the wilderness, / across the river Laman*), Stan read nine marked sites and said *"those 9 all feel right"*: Alma 8:3, 43:32, 43:51, 50:10, 52:22, Mormon 1:10, Mosiah 18:30, Alma 22:28, 3 Ne 6:25. The break is before a second place or goal phrase on the same verb that narrows the first; 3 Ne 6:25 (*unto the land of Zarahemla, / to the governor of the land*) shows it is not only place. Limit of the evidence: every site was shown with the break already marked and no contrary cases. The current rule joins these below the outer bound (w130, w122 (a)). Theory question with atu-nlp-wiki.

Blind test, same day (40 unmarked, punctuation-free lines, predictions written first; Stan marked it). atu-method's scoring at the tested point: narrowing places 5/6; one long trailing phrase 6/7; goal + person 3/6; other places 2/6; place + time 2/5; identifying 1/4; place + manner 0/6. By length: the piece broken off at 5 syllables or fewer 2/13, 6 or more 17/27; no line of 16 syllables or fewer broken (0/7). So length, not narrowing, carries most of it; the cells are small and tied to length. atu-nlp-wiki's scoring is under audit; nothing ruled.

## 67. Stan's blind marking of 100 random verses (2026-12-10)

Verses drawn at random (seed 121002), punctuation removed; the published lines were saved before Stan answered. All 3,506 words came back unchanged. Marked as a test; Stan then approved publishing them as hand edits ("yes, publish them"). The 67 verses that differ from the published lines go out as pins.

| | Published | Stan |
|---|---|---|
| Lines | 332 | 402 |
| Mean syllables per line (estimate) | 13.9 | 11.5 |
| Lines over 25 / over 35 | 32 / 5 | 8 / 0 |
| Breaks | 232 | 302 |

214 breaks are shared; Stan added 88 and removed 18; 33 verses are identical.

- **atu-nlp-wiki's draft D1-D4, predictions frozen beforehand** (one row did not align): D1 4 of 4, D4 12 of 40, control places 2 of 62. Inside D4, the four *according to* places were all broken.
- **Purpose clauses** (w205): broken at 1 Ne 17:5, 3 Ne 29:9, Hel 14:13, Alma 29:7 and 31:33 (second clause); complements and result clauses mostly joined. Two content clauses after a noun or report were broken (Ether 12:22, 3 Ne 2:7).
- **Series and pairs** given a line each (2 Ne 10:16, 1 Ne 2:4, 16:27).
- **Opening clauses**: of 14 checked, 10 broken from the main clause and 4 joined. Length does not fully explain it (3 Ne 19:1 joined at 18 syllables; Alma 58:21 broken at 12).
- **"It came to pass that"**: no break directly after it anywhere.
- **Removed breaks** are mostly between short clauses or before a short piece.

No rule is built from this section.

Released: readers-bofm 458947d (sw v488). Verified: exactly the 67 verses changed, each reads as Stan broke it, no words changed; live page spot-checked at 2 Ne 10:16.

Caveat, relayed by atu-nlp-wiki (not verified here): Stan says the long joins at openings in these marks followed the idea that a line had to close the thought, so those joins are not evidence for joining.

## 68. W214, long openings after "it came to pass" (2026-12-10)

Released: readers-bofm eb4509c (sw v489), on Stan's word to readers-bofm after the preview (relayed by readers-bofm). **The two-lens gate did not run**, though this is a new after-layout step.

Checked after release: 158 verses changed, no words changed, no pin or hand-edit file changed. The one removed break (Alma 2:1) moves a stranded "there" to the next line. atu-method read each new break in a short context window: each follows a date or a when/after/if clause; none cuts inside a phrase. One reader, not blind.

Owed: w215 (not applied; Alma 1:1, 16:1, 56:1), a full publish confirming the flag reproduces the published text, and validators that still ask for the old join.

## 69. Stan's marks on the w214 change list (2026-12-10)

158 verses pasted to readers-bofm: 119 unchanged, 54 breaks added, 4 removed, no words changed (compared with the published text). Unchanged lines are not approvals. One removed break is a w214 break (Alma 22:15).

Added breaks, sorted by hand by atu-method (one reader; the relative classes are judgment):

| Added breaks | Count |
|---|---:|
| Already provided by a ruling, mostly not yet built (describing relative 10; openings w211/w214/w215/w176 4; renaming or "to" w218 4; w208 2; "according to" w212 2; purpose w205 1; ordinary clause seam 2) | 25 |
| Pairs, which today's ruling keeps joined (mostly long second member or restating "or") | 7 |
| Trailing phrase of a type not chosen under w218 | 6 |
| Fronted phrase, or opening clause not led by when/after/if | 5 |
| Relative that reads as identifying | 4 |
| Phrase aside inside a clause, beyond w208 | 4 |
| Address on its own line; content clause; "would not, / obey" (Alma 47:2, possibly a slip) | 3 |

Correction (atu-nlp-wiki): of the seven "pairs", Mormon 2:12 is a three-member series and 1 Ne 3:25 a clause pair, so five are phrase pairs. In four of them the second half repeats the preposition or article (Alma 51:13, 53:3, 53:13, Ether 9:35); 1 Ne 8:36 does not. Open as atu-nlp-wiki w222.

## 70. W218 renaming and "to" phrases (2026-12-10)

Two lenses (cut units; mislabelled phrase), punctuation stripped, 10 decoys, all caught by both. 122 real breaks: 109 pass, 13 rejected by either lens. Held whole: 2 Ne 17:1, 24:12, 27:34; 3 Ne 6:17; Alma 7:23, 43:10, 51:18; Ether 15:15; Hel 5:12, 16:7; Mormon 8:14; Mosiah 20:5.

Series (419 breaks) are not gated and not released: Stan's marks laid out all four overlapping verses differently (Hel 1:14 grouped two by two), and dropping pairs leaves some series uneven (1 Ne 18:25). Asked Stan how long series should lay out.

Released and verified (2026-12-10): renaming and "to" breaks, readers-bofm b736e4d (104 verses; no words changed, no joins, no held verse changed, no break outside the gate list; 1 Ne 2:11, 2 Ne 5:6 and 2:14 also held). Stan's pasted lines, ebde537 (39 verses; Alma 47:2 kept as written on Stan's word to readers-bofm). Helaman 1, d73a83a (7 verses, matching Stan's file plus the 1:12 break). Live sw v493.

## 71. Series in twos, gate (2026-12-10)

Two lenses (groups fit by meaning; glued or cut lines), punctuation stripped, 8 decoys, all caught by both. Of 65 verses, 14 rejected by either lens, 51 pass. (The two hand-set verses listed in the file were judged too and are left out.) The main fault: counting off in twos from the first item splits natural couples (gold / silver at 1 Ne 2:11, 2 Ne 5:15, Mosiah 4:19, Alma 1:29; thunderings / lightnings at 3 Ne 8:17). Nothing published; Stan reads the file first.

Series released (readers-bofm 3afa951, sw v495, on Stan's word to readers-bofm) and verified: exactly the 51 passing verses changed, no words changed, no held verse changed. Ether 9:17 and Mormon 8:39 now split a w231 set expression; a republish would undo their grouping.

## 72. Set-expression joins, gate (2026-12-10)

Stan approved joining the 45 places (*"1 - yes"*). Two lenses (over-merge; real expression here), punctuation stripped, 8 decoys, all caught by both. 27 verses pass, including the five Abraham formula verses. 18 items held: false matches (the appositive "the Son of God / the Father of heaven and earth"; "I shake the heavens / and the earth shall remove"; formulas that do not straddle the break) and real expressions where the whole join is far too long and wants a different break.

Released (readers-bofm 69df158, sw v496) and verified: exactly the 27 passing verses changed, no words changed, no held or false-match verse changed, live. Ether 9:17 and Mormon 8:39 are among them, so the republish risk noted in sec. 71 for those two now rests on the engine keeping set expressions whole (readers-bofm 8aade5f, report only).

## 73. w240 two verbs under one "not", gate (2026-12-10)

Reach: 24 joins (readers-bofm 84fb6e0), 50 unclear, 2 in Stan pins. Two lenses (over-merge; does one "not" cover both verbs), punctuation stripped, 8 decoys, all caught by both. 12 joins pass both lenses; Hel 13:33 is held anyway, because only the first of its two joins passed and that would leave a two-plus-one over three verbs. So 11 publish: 1 Ne 8:18; 2 Ne 33:14; Jacob 4:18; Mosiah 4:16, 9:11, 10:2, 10:7; Alma 26:19, 55:19, 61:11; Hel 13:25. Held: 6 where the verb pair is sound but the joined line is overloaded and wants a different break (Mosiah 4:30, 20:21; Alma 6:3, 57:9; 3 Ne 9:13, 24:10); and where the "not" does not cover the second verb or a series is cut (Mosiah 2:38; Ether 4:10; 3 Ne 14:22, 22:2; the second join at Mosiah 4:30).

Released (readers-bofm a37ce5a, sw v497) and verified: exactly the 11 verses changed, no words changed, live.

## 74. Stan's reading of 2 Ne 12:14 (2026-12-10)

atu-nlp-wiki w245: four lines, one per *and upon* member (Stan: *"this feels like the right break"*; the repeated opener frames the members). A verse reading, pinned, no gate needed (m92). The class question (repeated openers, pairs and lists) is open (w222, w224).

Same day, w246: 2 Ne 12:15 takes two lines, *And upon every high tower, / and upon every fenced wall;* (Stan: *"yes"*, asked whether they would also break it). A verse reading, pinned; it bears on w222.

**Defect, same day:** the build matched narrower forms than the sheet Stan approved (only *I say unto you*, without a leading *verily, verily / behold / yea*; a dash joining two words also hid matches), and Stan hit it live at 3 Ne 11:29. This gate judged only the list the matcher produced and did not compare it with the sheet. From now on a set-expression gate checks the sheet's break counts against what moves.

Released (readers-bofm 997f08f, sw v498) and verified: exactly 2 Ne 12:14 and 12:15 changed, no words changed, live. Same day the w71 bar for the three must-not anchors was committed (readers-bofm 7d605a2, moved nothing). Counts for review, nothing changed: 333 licensed S-h candidates stand before a goal or source phrase of a motion, placing or writing verb, with 38 published breaks among them.

w247, same day: 2 Ne 28:26 breaks *the power of God, / and the gift of the Holy Ghost!* and 2 Ne 29:7 breaks *in the heavens above / and in the earth beneath;* (Stan: *"those both sound better split up; note how the second one creates a parallel?"*). Two verse readings, pinned; the class (w222) stays open.

## 75. Set-expression rebuild, gate (2026-12-10)

Reader rebuilt the matcher from the approved patterns. Two lenses (over-merge; real expression), punctuation stripped, 6 decoys: 5 caught by both, 1 missed by both (an ambiguous *wonders* decoy of my own). First batch, publish: 1 Ne 4:32; Jarom 1:8; Mormon 8:30; 3 Ne 11:29 and 16:9 with the break moved to just after the formula. The over-merge lens offered new layouts for the long ones, and the other lens then tried to refute them. Second batch, publish: Jacob 2:12, 7:14; Mosiah 4:9, 22:12; Alma 43:27; Hel 12:19, 16:23; 3 Ne 17:9; Ether 15:15. On my own canon check I dropped offered breaks that part an identifying relative from its noun or cut off a trailing phrase (so Mosiah 22:12, Hel 16:23 and 3 Ne 17:9 are plain joins, and Mosiah 4:9 and Alma 43:27 have one break fewer than offered). Held for Stan: Alma 15:16; Mormon 6:9 (the expression against lists in twos); 1 Ne 3:15 (a 20-word oath line). Held for good: Mosiah 3:8, 7:27, Hel 16:18, Ether 4:7 (*Son of God / the Father*: two titles).

w248, same day: Stan on *engraven / upon the plates of brass* (1 Ne 3:24) and *fall / into the hands of the Lamanites* (Alma 43:10): *"those sound unbreakable to me as well"*. Both were already ruled (w126; w122 (a), w132) and both were still live: a build defect. Alma 43:10 joins; the offending step and its other sites are to be found; 1 Ne 3:24 waits on Stan's choice of replacement break.

Released (readers-bofm e561496, sw v499) and verified: exactly 17 verses changed, no words changed, live. Includes 1 Ne 3:24 and Alma 43:10. At 3 Ne 16:9 the break before *that after all this* was not taken (the speech-complement check); Jacob 2:12 was held (vocative and complement checks), replaced by the plain join, the only layout the checks allow.

## 76. w222 repeated openers, gate (2026-12-10)

Reach: 24 breaks, 30 held by the reader. Two lenses (does the break part a thought; are these two matched members), punctuation stripped, 6 decoys, all caught by both. Publish 15: 2 Ne 12:19, 13:5, 14:4, 26:26, 28:15; Mosiah 7:15; Alma 6:8, 24:15, 26:11, 59:6; Hel 4:16, 4:23; 3 Ne 16:7; Mormon 8:7; Moroni 10:11. Held 9: a member under four words (1 Ne 11:31, 2 Ne 8:2, Jacob 1:4), or a shared verb, tail or comparison stranded on one side (Mosiah 25:3; Alma 40:15, 57:6, 57:8; Hel 11:31; Moroni 8:22).

Atu-nlp-wiki answers on the conflicts found in checking quoted breaks: w212 stands at Jarom 1:14 (it reverses w122 (a) by name; the wiki is telling Stan, who may reverse it); 1 Ne 3:12 is not an anchor (Stan's words were a question); Ether 13:20 and 1 Ne 4:28 are permitted breaks, not required. The ruled-case check requires only Stan's verse readings, pins and must-nots.

Released (readers-bofm 622c5bf, sw v501) and verified: 12 of the 15 w222 verses and Alma 16:1 (Stan's lines), no words changed. Held after release checks: 2 Ne 26:26, Mosiah 7:15, Alma 24:15, whose *or* may restate rather than add (the equivalence-*or* check); left joined under w244 pending the wiki's word.

Atu-nlp-wiki answer: w222 reaches a restating *or*; Mosiah 7:15, Alma 24:15 and 2 Ne 26:26 release.

Held three, same day: Mormon 6:9 passes both lenses (the set expression kept whole, breaks before series members) and releases. Alma 15:16 turns on whether *which were in the land of Ammonihah* is built in or added (to the wiki). 1 Ne 3:15 is a clash between w176 and the w231 oath pattern (to the wiki). 1 Ne 13:30: the wiki settled that Stan's marked file stands.

Both answered: Alma 15:16's relative is added (w239), so it breaks before *which were in the land*; the oath includes *and as we live* and outranks w176 at 1 Ne 3:15. Both release.

w252, same day: the oath splits, *As the Lord liveth, / and as we live,* (1 Ne 3:15) and the same at 4:32 (Stan's reading, which replaces the one-line answer above).

Released (readers-bofm ddb7eb7 sw v502; 672e665 sw v503) and verified: the three *or* pairs; Mormon 6:9, Alma 15:16, 1 Ne 3:15 and 4:32; no words changed; live. The equivalence-*or* exemption also cleared 26 findings already standing, so that check has slack until a baseline Stan approves.

**Holds dry run** (reader, nothing published): releasing the whole-edition holds would move 604 of 6604 verses (+483 / -531 breaks), undo a Stan reading (1 Ne 22:17), and raise eight check counts while the total falls. Not released; the choice is with Stan.

## 77. w225 adverbial clause between subject and verb, gate (2026-12-10)

Reach 19 verses, two lenses (parted thought; grammar fit) on punctuation-stripped text with 5 decoys. Both lenses rejected all 5 decoys.

- **Publish (both pass, 10):** Alma 32:13, 35:2, 37:45, 43:36, 43:54, 44:19, 47:28, 54:15; 3 Ne 4:8; Ether 2:17.
- **Held, lenses split (2, w244):** Alma 46:10 (the *because*-clause may run on into *and a man of many flattering words*), 62:30 (participle lines stand between the clause and the resumed *Moroni*).
- **Held, both fail (7):** 1 Ne 21:20 and 3 Ne 28:6 (the clause belongs inside the relative clause); 2 Ne 20:11 and Alma 30:28 (a line would end on *not* or *should*); Alma 48:25 (the *if*-clause is inside the complement of *was*, before its own subject); Alma 47:32 (the queen's verb does not follow); Mosiah 12:12 (a line would end on *which*).

Builder guards owed: no break that ends a line on a relative pronoun, auxiliary, copula or *not*; no lift of a clause out of a relative clause.

Released (readers-bofm 9bd16bc, sw v504) and verified: 9 of the 10, no words changed, live. Alma 32:13 was stopped by the frame-predication check; the check is wrong there (w225, w250) and gets a narrow exemption.

## 78. w212 trailing *according to* phrase, gate (2026-12-10)

Reach 217 verses, all read (not sampled): two lenses (parted thought; grammar fit), each over two halves, on punctuation-stripped text with 6 decoys. Both lenses rejected all 6. Every proposed break sits directly before *according to*, and no words change.

- **Publish (both pass): 181 verses.** Jarom 1:14, 1 Ne 7:12 and 8:8 are among them.
- **Held, both fail (21):** 1nephi 18:6, 2nephi 31:18, 2nephi 5:18, 3nephi 28:18, 3nephi 5:14, alma 12:36, alma 12:9, alma 25:17, alma 29:4, alma 32:24, alma 37:16, alma 3:27, alma 55:3, alma 5:47, ether 3:2, ether 7:22, helaman 11:9, jacob 2:2, mosiah 2:5, mosiah 3:22, mosiah 4:13.
- **Held, lenses split (15, w244):** 2nephi 10:2, 2nephi 1:18, 2nephi 25:6, alma 1:33, alma 23:6, alma 28:11, alma 29:5, alma 30:17, alma 3:26, alma 41:5, alma 43:2, alma 58:15, helaman 10:5, mosiah 1:16, mosiah 29:28.

Causes: the phrase is what *be* says of its subject; the verb has no other complement (*do, give, grant, receive, say, render*); a line would end on *only*, *therefore* or *even so*; *every man / every one according to* is parted; the phrase stands mid-clause rather than trailing.

Builder guards owed: those five. They are grammar bars w212 already keeps (w235: grammar bars stand), not new exceptions.

Released (readers-bofm a46c159 sw v505, Alma 32:13; 3c3b5ac sw v506, w212) and verified: 180 verses, exactly the cleared set less Alma 12:17 (a line Stan set by hand, which stays, m92), no words changed, live. The old *according to* surfacer was narrowed and now reads 39 against a baseline of 89: slack until a re-baseline Stan approves.

atu-nlp-wiki, same day: the w212 holds all stand; none should break anyway.

w215 released (readers-bofm 2eff557, sw v507) and verified: Alma 1:1 only, the lines Stan quoted (m92, no gate), no words changed.

## 79. w211 long opening *when / after / if* clause, gate (2026-12-10)

Reach 211 verses, all read: two lenses (parted thought; grammar fit), each over two halves, on punctuation-stripped text with 6 decoys (caught: 6 of 6 by both). No break removed, no words changed.

- **Publish (both pass): 204 verses.**
- **Held, both fail:** moroni 8:29.
- **Held, lenses split (w244):** 2nephi 31:5, 2nephi 6:11, ether 12:21, mormon 9:19, mosiah 22:13, mosiah 3:16.

Released (readers-bofm fe77cfa, sw v508) and verified: exactly the 204 cleared verses, no words changed, live. Four frame checks were taught the ruled layout; no re-baseline.

## 80. w205 trailing purpose clause (with w237), gate (2026-12-10)

Reach 188 verses, all read: two lenses (parted thought; grammar fit), each over two halves, on punctuation-stripped text with 6 decoys (5 of 6 rejected by both). Every added break is before *that* or *lest*; no break removed, no words changed.

- **Publish (both pass): 136 verses.**
- **Held, both fail (25):** 1nephi 17:11, 1nephi 17:45, 1nephi 18:13, 1nephi 8:13, 2nephi 20:19, 2nephi 28:28, 2nephi 7:2, 3nephi 1:27, 3nephi 6:24, alma 22:21, alma 33:21, alma 44:2, alma 50:5, alma 58:24, alma 7:1, ether 1:34, helaman 13:33, helaman 6:28, mormon 8:17, mormon 8:18, moroni 7:15, mosiah 16:9, mosiah 24:14, mosiah 2:10, mosiah 2:32.
- **Held, lenses split (27, w244):** 1nephi 17:52, 2nephi 15:8, 2nephi 25:4, 3nephi 12:1, 3nephi 26:14, 3nephi 7:15, alma 10:25, alma 15:17, alma 27:24, alma 30:46, alma 31:10, alma 32:28, alma 34:15, alma 40:3, alma 43:25, alma 56:24, alma 57:34, alma 8:17, ether 6:4, helaman 5:18, jacob 5:37, mormon 5:11, mormon 8:33, moroni 10:32, moroni 9:21, mosiah 3:4, mosiah 8:13.

Causes: result clauses (*so / such / so few ... that*); complements of *command, desire, would, beware, power*; a denied purpose; a *lest* clause after fearing; a fronted purpose clause given a break on one side only (w139 keeps it joined).

Open for atu-nlp-wiki: does w205's *lest* cover a *lest* clause that says what is feared or guarded against (1nephi 18:13, 2nephi 28:28, alma 22:21, alma 58:24, mormon 8:17, mormon 8:18)? Held meanwhile.

The decoy both passed (*many places that the people might dwell in them*) was badly made: with *in them* it reads as purpose, so it is not evidence against the lenses.

atu-nlp-wiki, same day: w205 does not reach the six *lest*-after-fear verses; they stay held (framework, FW-THAT-CONTENT).

## 81. a79 short verbless lines, joins gate (2026-12-10)

22 joins, two lenses (over-merge; atomicity) with 4 decoys, all 4 rejected by both. Run alongside the reader publishing on Stan's instruction.

- **Join: 17**, including Alma 1:22, which one lens failed but which Stan was shown as a case to join before saying to implement.
- **Keep the break (lenses split): Alma 13:7, 13:27; Hel 7:29, 8:5; 2 Ne 33:11.**

Released and verified: a79 (readers-bofm 1ded5d9) 22 joins, five restored (5892099, sw v510); w205 (2e1c1c4, sw v511) exactly the 136 cleared. No words changed; live.

## 82. w229 long opening clauses of every kind, gate (2026-12-10) -- ON HOLD, nothing to publish

Run before the hold arrived; kept for when Stan decides. 63 verses, two lenses with 5 decoys (5 rejected by both). Both pass: 54. Held, both fail: alma 15:18, alma 34:33, alma 57:11, mormon 2:1, mosiah 27:11. Split: 2nephi 10:3, 3nephi 18:16, alma 23:6, ether 13:7.

atu-nlp-wiki then held the build: Stan is reconsidering fronted clauses and *it came to pass* (*"i am still inclined to feel that AICTP and other FACs might actually really need to be joined"*). Nothing from this list is published; w211, w214 and w215 stay live for now.

## 83. w208 describing aside between subject and verb, gate (2026-12-10)

Reach 33 verses, two lenses with 5 decoys (5 rejected by both).

- **Publish (both pass, 16):** 3nephi 28:2, 3nephi 4:14, 4nephi 1:48, alma 13:18, alma 14:29, alma 25:5, alma 43:48, alma 46:11, alma 52:36, alma 58:41, alma 62:14, ether 14:30, helaman 1:21, helaman 4:14, jacob 3:5, mosiah 21:23.
- **Held, both fail:** 3nephi 2:12, alma 19:31, alma 22:22, alma 24:1, alma 30:12, ether 12:29, helaman 1:33, mormon 8:2, mosiah 7:21.
- **Held, lenses split (w244):** 1nephi 20:17, 3nephi 2:9, alma 2:30, alma 43:23, alma 43:25, helaman 14:16, helaman 2:2, mosiah 3:5.

Causes: identifying relatives; the aside left on the subject's line so only the verb moves; an aside cut inside, or a line ending on *having*; a subject that never gets its own verb.

Released (readers-bofm 7682df1, sw v512) and verified: exactly the 16 cleared verses, no words changed, live.

## 84. w238 denied reason or purpose clause stays with the denial, gate (2026-12-10)

18 candidates, two lenses with 4 decoys (2 to join, 2 to keep; both lenses got all 4 right). The lenses agreed on every item.

- **Join: alma 60:13, mormon 9:31, 2nephi 24:29** (Alma 60:13 is the case the ruling names). In Mormon 9:31 the line to join up is the one opening *because of his imperfection*; in 2 Ne 24:29, *because the rod*.
- **Keep the break: the other 15** (Alma 14:15 among them, the arguable one). Mosiah 4:24 is pinned.

Released (readers-bofm 08158b8, sw v513) and verified: exactly Alma 60:13, Mormon 9:31, 2 Ne 24:29; no words changed; live.

## 85. Engine repairs against audited parse values (parse only; no line changes), 2026-12-10

Proposal: the repairs-vs-audit note of 2026-12-10 in readers-bofm, on the 65 values from the wiki's integrity sweep. Read here against the verse text and the listed values. **All verdicts passed.** The "wo unto X" rows are only the head-word change ruled 2026-12-04. Repair stands also at Alma 47:31, 4 Ne 1:35, Mormon 7:7. Audit stands at Mosiah 3:24, 5:4, Alma 10:12, 38:9, Hel 5:9. Alma 16:1 is wrong both ways. Cleared to fix `repair_where_rel` and `repair_frame_time`. Conditions: the "audit stands" rows are enforced (a repair skips an audited token unless the row is a listed exception), not only the two bugs fixed; Alma 16:1 gets its right head as a correction; new heads are listed for the participle frames; moved lines are listed before any publish.

## 86. Moroni 3:3 stray bracket (text defect fix), 2026-12-10

readers-bofm e4ef29c: the "(" moved from the end of one line to the start of the next; no word or break changed. Verified in the v5 diff and live (sw v514).

## 87. Held lines stored as data (parse step 1; no published change), 2026-12-10

readers-bofm 3a88c45. Checked here: the commit touches nothing under the text tiers, the book pages or the service worker, and the publisher now reads held verses from the stored file, with their reasons, and stops if one is missing. The reader's full dry run reports 0 verses differing from the published text; not rerun here.

## 88. The completion rule's rejoins (w254, released under w258), 2026-12-10

Candidate: 307 verses, 308 breaks removed, none added; checked here that every "old" equals the published text and each "new" only removes breaks. Two lenses (completion rule; over-merge), two halves, punctuation-stripped, 24 planted wrong joins: both lenses caught all 24. **306 cleared; Alma 33:7 held** (rule lens: the address *O Lord* sits inside the setting and the join would leave it unmarked). Close calls passed: conditions whose main clause is a question (e.g. Alma 54:22). Not covered: older breaks after an opening clause made before w211 / w214; 55 held-set verses that stay as live (41 hand-set).

Released: readers-bofm 350fb57, sw v515. Verified: exactly the 306 cleared verses changed, words identical, breaks only removed; live.

## 89. Candidate 2: formerly hand-set completion rejoins and the purpose joins (w254, w259, w262), 2026-12-10

248 verses, breaks only removed; checked here that every "old" equals the published text. Joins: two lenses, two halves, punctuation-stripped, 20 planted wrong joins (rule lens caught 19, over-merge 20). Held, a fail from either lens: 17 verses. Two patterns among them: a to-phrase that belongs to an earlier word, not the one before it (Alma 30:22 would read "no Christ to interrupt"); and a join that attaches only the last piece of a long setting to the main clause (1 Ne 18:4, 22:1, Alma 19:24, 53:13, Mosiah 6:3, Mormon 2:12), which needs a different layout, not this join. **231 cleared.**

Long joined lines (246): two independent judges for breaks the rules already allow, 14 planted (13 found by both; the miss was a poor plant, a reason inside a content clause). **13 breaks added where both judges named the same place.** Places only one judge named are left alone.

Released: readers-bofm 2863648, sw v516. Verified: 230 verses changed, all cleared or carrying an added break; no held verse changed; words identical; the 13 added breaks present (Mormon 1:11, whose join and added break coincide, ends unchanged); live. Reader held back five breaks the w212 step would add (Mosiah 16:10, Alma 12:8, 12:12, 33:22, Mormon 6:21: owed a gate) and Moroni 9:25 under w218.

## 90. One-build steps 1-2 (no published change), 2026-12-11

readers-bofm 50bdbcc: idle holds dropped (held verses 2,002 to 1,593). Checked here: no change under the published text, book pages or service worker; the reader reports its dry run equals the published text in every verse. Step 3 (regenerate the assembled file) is stopped: engine self-tests fail on the new input (41 distinct, a floor). Reader sorts the failures first; no test or engine change until read here.

## 91. One-build step 3 (no published change), 2026-12-11

readers-bofm ffb1988: the assembled file is regenerated and reproduces. Checked here: no change under the published text, book pages or service worker; live still v516. Reader reports the dry run equal to the published text and self-tests passing; 183 verses held as "regeneration 2026-12" (1,788 held in all). Accepted departure: test-only cases read frozen old-input lines too, marked as such, since rewriting them would delete what they test (39 verses, 20 engine gaps). Of the moved breaks, 111 existed only because the 12-03 file supplied them and 87 are new input breaks the engine keeps: that is the work before step 4.

## 92. Parse queue items 2-4 and the engine sizing (no published change), 2026-12-11

readers-bofm fe3c018, 7d13254, 9f688cb, f4b1ddb. Checked here: nothing under the published text, assembled file, book pages or service worker changed since ffb1988; TF 0.2's gate log ends 17 pass, 0 fail (built privately; public 0.1 not replaced; licences owed first). Sizing in the private one-build folder: take the speech-frame bar, then the input-break refusals with a reach list, then the *which* + noun relative rule; series seams need a ruling first. Five published breaks are plainly wrong (2 Ne 16:5, 18:12, Jacob 5:20, Alma 55:11, Ether 12:6) and go in the next gated candidate with the five held w212 breaks.

## 93. Small candidate gate (18 verses; nothing published), 2026-12-11

Blind two-layout items on punctuation-stripped text, current and proposed in random order; both lenses (over-merge and stranding; rulebook) caught 12 of 12 decoys. Current layouts equal the published text and words are identical. **Passed both (11):** 2 Ne 16:5, 18:12, 22:2, Jacob 5:20, Mosiah 28:20, Alma 55:11, Hel 5:25, 3 Ne 3:25, 23:3, Ether 8:21, 12:6. **Split (7):** Mosiah 16:10, Alma 12:8, 12:12, 33:22, Mormon 6:21 (w212 requires the break; the other lens reads both as sound and mildly prefers the join; Alma 12:8 sits exactly at 17 syllables); Mosiah 21:26 (the same shape under w222, at the four-word edge); 3 Ne 18:33 (the rulebook lens: a purpose clause with neither modal nor *lest* is outside w205, a weak call). Publishing waits for Stan's yes. Side finding: Alma 30:17 as published lacks the w212 break before *according to the management of the creature*. That is a sec. 78 split hold (w244), not a build gap. As in secs. 78-80, the seven split verses here are held unless Stan chooses a break.

## 94. Five quotation switches made default (no published change), 2026-12-11

readers-bofm 600683f. Checked here: no change under the published text, book pages or service worker; live still v516. Mosiah 12:30 held. Reader reports the full dry run byte-identical. Accepted: two engine self-checks re-derived (1 Ne 13:3 is a direct quotation under FW-QUOTE; at 1 Ne 4:35 the break returns unaided). The Alma 61:8 must-not (sec. 29, resting on w88) is set aside only with the *which* + noun switch on, which waits on w267.

## 95. *which* + noun, gate (nothing published), 2026-12-11

readers-bofm's full-publisher list, 15 verses, blind two-layout items; both lenses caught 8 of 8 decoys; current layouts equal the published text, words identical. The rulebook lens assumed w267 (open). **Passed both (14):** 1 Ne 5:5, Jacob 4:9, 4:14, 6:13, 7:27, Alma 13:8, 31:3, 31:12, 37:12, 56:10, 61:8, 3 Ne 3:9, Mormon 5:4, Ether 9:11. **Held:** Alma 42:22 (the rulebook gives no verdict on a 7-word joined line). Publishing waits for Stan's yes to w267 and to the list. w267 was ruled the same day and does not cover *the which* + noun, so 1 Ne 5:5 drops out: thirteen remain.

## 96. Verb-pair joins (w261, w263), gate (nothing published), 2026-12-11

228 verses plus 10 once left alone as hand-set (all set before w262). Two lenses (over-merge; rulebook), each over two halves, on punctuation-stripped text; both caught all 24 decoys (add-on: 4 of 4). **Cleared (both pass): 134** (129 + Jacob 5:3, Hel 5:49, 8:1, 1 Ne 13:35, 15:30; their pins change in the same commit). **Held: 104**; the list is in the private review folder. Builder defects behind many holds: the second verb has its own subject or its own tense, so nothing is shared (some are new sentences); a second *nor* (w240); a series of three or more, which w265 breaks; a stand-alone *yea*. The over-merge lens also rejected long joins inside w261's 25-word bound. Open: whether w261 reaches an adjunct *which* (Com, Coriantumr cases, held). Publishing: w268 covers it; held for Stan's direct yes because auto mode blocked the earlier publish instruction.

## 97. Retired a/an new-referent point (FW-MOT-REF, w163), gate (nothing published), 2026-12-11

41 verses where the published break depends on the retired point (`SEAM_MOTREF_RETIRED`). Blind two-layout items on punctuation-stripped text; two lenses (over-merge and stranding; rulebook); both caught 14 of 14 decoys. **Passed both (14):** Mosiah 2:41, 3:25, 8:8, 29:40, Alma 11:45, 31:12, 34:12, Hel 11:18, 3 Ne 3:12, 6:16, Mormon 2:18, 2:25, Omni 1:28, Ether 12:19. **Held: 27.** Most holds are trailing phrases the rulebook joins below the bound (w130, w163), where the over-merge lens preferred the break or was indifferent. 1 Ne 16:13, Stan's own flag, is held on that split (over-merge: current; rulebook: join). Alma 37:12 and 3 Ne 28:15 were preferred new by both but held: each layout keeps a break the rulebook lens finds barred (*it may suffice / if I only say*; a fronted *whether*-clause). Verdicts are in the private review folder.

## 98. Verb-pair set reduced to 131 (w279 open), 2026-12-11

Alma 50:35, Ether 7:21 and 13:30 passed both lenses (sec. 96) but join two verbs under a preposition + *which*, which is now w279, open. Held until Stan rules. **Cleared: 131. Held: 107.**

## 99. w279 ruled; sec. 98 hold lifted, 2026-12-11

Stan agreed to w279, so Alma 50:35, Ether 7:21 and 13:30 return to the cleared set: **cleared 134, held 104.** Held pairs that were held only on the adjunct-*which* reading (Ether 14:3, 10:32, the Com case) need a fresh two-lens read before they can clear.

## 100. w279 pairs, gate (nothing published), 2026-12-11

Ether 10:32, 14:3 and Mosiah 11:9, with five planted wrong joins; both lenses caught 5 of 5. **Passed both:** Mosiah 11:9. **Split, held:** Ether 10:32 and 14:3 (rulebook: join under w279; over-merge: two events in sequence). Ether 10:32 is the example in the question Stan answered *agreed* (w279). **Verb pairs now: cleared 135, held 103.**

## 101. Release published, 2026-12-11

readers-bofm commit 90ab6d2 (Pages run success): 164 verses changed (verb-pair 127 after three three-verb chains held, new-referent 15, which+noun 13, speech-frame 11; overlaps counted once), words identical, every Before equal to committed v5 (checked by atu-method against HEAD). Ruled by Stan in w268 (2026-12-11, "Yes to all"); the validator re-baseline for `validate_polysyndetic_verb_chain_ud.py` (115 to 123, eight verses: 2 Ne 9:38, Alma 8:25, 13:8, 18:20, Jacob 5:4, Mosiah 12:29, 21:3, 26:20) got Stan's own yes in the readers-bofm session. Held: Alma 50:35, Mosiah 2:11, Mosiah 3:9 (three-verb chains, outside the wording of w261 and w263; question with the wiki), Alma 42:22, five of Stan's own pinned lines, and the w268 holds (3 Ne 19:14, Alma 34:35, 41:7, Hel 7:5, 2 Ne 9:51). Live check by atu-method: `sw.js` is bomreader-v518; the live `books/alma.html` has the same sha1 as the local build (CR stripped); the published Alma 13:8 text file shows the four-line layout. The verse-by-verse before/after list is in the private review folder.

## 102. SEAM_PURPOSE_TO_JOIN reach, gate (nothing published), 2026-12-16

readers-bofm's rebuilt switch reached 6 verses (both bands, holds on). Lensed with two planted controls (Ether 2:20 verb cut from its object; Alma 17:2 two independent clauses joined); both lenses caught both. **Passed both:** Alma 4:17 (*to judge and to govern the people*: first member bare, so m107 does not act, and 2 + 4 words join under {FW-WT-PAIR} rule 2) and Hel 1:28 (repairs the cut inside *round / about*; the break after the fronted *when* clause is taken because the joined line is 19 words, past {FW-KEEP-JD}'s 15). **Held at published lines:**
- Alma 51:21 and Alma 38:13: both lenses rejected them. Each verb in the pair carries an object or oblique, so m107 splits them ({FW-WT-PAIR}'s limits); w141 (a)'s exemption covers a purpose *to* with one *to* only.
- Alma 31:10: the lenses split. Over-merge reads *to continue in prayer* as a renaming of *the performances of the church*, not a purpose ({FW-PURPOSE-TO}: how purpose is told from other *to* phrases is not yet measured). The published lines keep *that they might not enter into temptation* with *continue*. This withdraws atu-method's earlier "Alma 31:10 joins".
- Hel 5:10: both accepted it only as borderline. A first-mention *not … but* keeps its present typing (the corrective bullet, w157 (b)); the pair rule names *and*, *or*, *nor*.

atu-method's coordinated-member bar ("a coordinated purpose phrase is never split") is narrowed: a later member joins only where {FW-WT-PAIR} itself joins it. A *but* corrective is outside it. Whether w259 keeps a second coordinated *to* phrase with its verb across m107 goes to the wiki. Also from this gate: the patch's new calibration row on Mosiah 2:9 (frozen gold) is to be dropped (ledger CALIBRATION_ON_FROZEN_GOLD).

## 103. Purpose-to review routing: hand-check, 2026-12-16

SEAM_PURPOSE_TO_JOIN shipped (readers-bofm, reach Alma 4:17 and Hel 1:28 only) with a structural review routing: a purpose site whose *to* infinitive comes directly after the verb's noun-phrase object goes to engine review, because the parse's acl/advcl attachment there was unmeasured ({FW-PURPOSE-TO}). The corpus has 65 such sites. Two independent raters classified all 65 with the wiki's tests (*in order to* and fronting for purpose, *namely* for renaming; CGEL p.1222, Quirk §17.92), plus two planted controls; both raters got both controls right. They agreed on class at 63 of 65.
- **Release from the routing:** 46 sites both raters call purpose with high confidence.
- **Stay in review:** 19 sites: low confidence in either rater (result or complement readings), the two disagreements (Alma 61:18, Moroni 9:25), and the non-purpose sites.
- **Parse misattachments, lever 2 repairs:** Alma 31:10 (renaming of *performances*: advcl to acl), 2 Ne 5:21 (*cause … to come*: advcl to xcomp), Mosiah 1:4 (*remembered … to have taught*: advcl to xcomp). That is about 5% of the position (3 of 65), with 4 more unclear.
Releasing the 46 opens a new reach: lensed before any published line moves.

## 104. m204 held-verse release, static lists on d6d4cdd, gate (nothing published by this record), 2026-12-16

readers-bofm rebuilt the m204 release lists on the shipped engine (d6d4cdd). atu-method merged the eight static hold lists and the engine review list into one list with no duplicates (1331 verses; 1 Ne 22:17 excluded for a ruled-case failure). It lensed the static-list rows in three waves, union batches 0-15, 40 verses each, both lenses, two planted faults per batch. Every batch caught both of its planted faults.
- **Release:** wave 1, 85 of 240; wave 2, 65 of 240; wave 3, 77 of 160. Each release is a verse that both lenses passed. Lists go to readers-bofm in the private review folder; the dry-publish diff must equal exactly the listed verses at the listed lines.
- **Held:** the rest, each with per-lens notes. The 8 verses whose released line is a long series line stay held for W265 (FW-LIST-DEFAULT, parked).
- **Reject classes sent to readers-bofm for the build order:**
  - finite purpose clauses split below m122's 17 words (w285);
  - open or defining relatives cut below the bound (W256);
  - trailing phrases split below the bound (W130);
  - lists without the group break (W265);
  - describing relatives and supplementive participles folded in (FW-ACT);
  - direct speech joined to its frame, including after a conditional frame, where a95's content join reads an imperative quote as content;
  - fronted frames past 15 words (FW-KEEP-JD);
  - subjects cut from their verb (m105);
  - pair-rule misses;
  - purpose *to* phrases still cut;
  - stranded speech tags (a34);
  - doubled imperatives in two-word lines (FW-RBAR-FLOOR);
  - a second *to* phrase on the verb line (w259 first only);
  - clefts cut;
  - the 2 Ne 9:51 anchor (w268) joined by the engine.
- **Paused:** the 670 review-list-only rows (mostly lines past the bound) and batch 16's remaining static rows wait until the top classes have builds, so they are lensed once.
- The wiki answered one canon question raised here: an *and also* member inside a run of three is a list member (FW-LIST-DEFAULT, not w328 (a); unaudited, ledger note on W265).

## 105. SEAM_DIRECT_SPEECH reach, gate (nothing published), 2026-12-16

readers-bofm built a tree-only direct-speech rule (no punctuation test) for m204 classes 12 and 6. On c7cd5c7 it reached 6 published verses. Hel 12:17 was rejected by atu-method directly: the switch moved the quote's closing dash to open the next line ("--behold it is done"), against the closing-dash ruling that holds 1 Ne 21:5. It stays held until the closing-dash build. The other 5 went to two lenses with two planted faults; both lenses caught both.
- **Passed both:** 2 Ne 16:7, Alma 14:15, Alma 14:19, Alma 19:12. In each, the frame "and said:" / "and asked:" joins its clause and the quote takes its own line (FW-QUOTE's quotative-frame carve-out; m33).
- **Rejected (atomicity):** Alma 27:7, "if he say unto us, go down unto our brethren, will ye go?". The quote's "our" is the frame speaker's, so no deictic shift shows; a42 reads the in-doubt case as indirect. The frame with its main clause is 14 words (FW-KEEP-JD). The rule is tightened: an imperative or second-person sign does not count when the quote carries a first person pointing to the frame's speaker. Alma 27:7 becomes a must-not.
- The ship is cleared if the re-run reach is exactly the 4 passed verses at their lensed lines.

## 106. SEAM_W130 reach, gate (nothing published), 2026-12-16

readers-bofm built W130 (trailing adjunct phrases join below the bound; all five m190 round-2 classes) on c7cd5c7: 10 published verses, plus Alma 18:43's settle step. Two lenses with two planted faults; both caught both.
- **Passed both:** 2 Ne 3:19, 2 Ne 32:9 (an override verse; the override is an input layer and the verse moves toward it), Omni 1:22, Alma 12:37, Alma 19:5, Alma 37:18, Alma 41:9, 3 Ne 5:8.
- **Rejected:**
  - Alma 7:14 (over-merge): the joined line carries two describing relatives. w148 (a)'s clause keeps its own seam, and FW-ACT takes its break.
  - Alma 42:16 (both lenses): the comparative "as the life of the soul should be" is cut from "eternal". Canon now puts it inside the degree phrase. The describing relative also needs its own seam.
  - Alma 18:43's settle (atomicity): "and he lay / as if he were dead" goes against FW-AS-IF on a 15-word line.
- Fixes sent to readers-bofm: keep a describing relative's S-c break inside a joined phrase; W172's settle does not break before a trailing as-if clause at 15 words or fewer. The wiki's answers are folded in: "as much as …" joins (a comparative clause inside a degree phrase); "on condition (that)" without a determiner is a conditional subordinator with an S-a seam (Alma 27:24 must-not). In canon at 1d690c9.
- One of my own m204 lens rejects (3 Ne 1:19) was wrong: w306 (a) gives "because of the sign" its own line at 24 syllables.

## 107. SEAM_W285_FINITE (class 1) revision 3, gate (nothing published), 2026-12-16

The input pass only. Part (A), the score join, stays held until a structural purpose-versus-result test exists. Rulings applied:
- w285 overrides a38:s1 below the bound, because a56's bounded participant cue is canon's own for this class.
- Purpose sisters on the same head (D4 (i), or a series of three or more) keep their input breaks; a chain joins, weighed by length.
- The coordinated "that X, and that Y" branch is struck: a coordinated pair is not a D4 parallel (m37 (c)) or a series (w221). Each member falls under w285's weighed join, and the pair rule does not act at a clause seam.
- Hel 7:13 is on a static hold (a question joined to its answer by the parse; lever 2).
Reach: 9 published verses. Two lenses with two planted faults; both caught both, and all 9 passed both: 2 Ne 15:11, Jacob 5:61, Mosiah 12:19, Alma 30:27, Alma 38:12, Alma 55:9, Hel 9:16, Hel 11:14, Moroni 8:28. Jacob 5:61 and Mosiah 12:19 move a break to a licensed clause seam in a chain. Ship when the re-run with the conj branch struck shows these 9; any added mover is read by atu-method first.
- **Revision 4 (2026-12-16):** with the conj branch struck, the reach is 12 published verses: the 9 lensed, byte-identical, plus 3 new ones atu-method read directly. Ether 8:26: the purpose clause joins at 15 words, and the coordinated second member stays split past the bound. Jacob 5:63: a coordinated pair at 14 words, joined by w285 below FW-KEEP-CEIL's 17. Alma 32:12: "that ye may be humble, and that ye may learn wisdom;" is joined. **This answers sec. 37's open question:** a coordinated two-member purpose pair is neither an a21 (ii) series (w221: three or more) nor a D4 parallel (m37 (c)), so each member falls under w285, weighed by length. Cleared to ship all 12.

## 108. SEAM_NAMED_IN_PP round 3, gate (nothing published), 2026-12-16

The switch counts a name inside a prepositional or of-phrase as a name for w47's describing class. Only w178 (a)'s short-relative join is limited to names outside a PP; its not-reached list names 1 Ne 5:11. Round 3 adds the right-edge fix: where a describing relative's break is taken, the seam after it keeps its own type. Hel 9:26 "/ and say unto him" (S-b) and Omni 1:26 "/ and partake" (m107) now break.
Reach: 52 published verses, in two packets with two planted faults each. Both lenses caught all four. **49 passed both.** Held:
- Jacob 4:15 (atomicity): "perceive … / which is in me, / that …" cuts a thought verb from its content clause (FW-COMPLETE, w294 (b)). Fix: no describing-relative break while the line before awaits such a complement; saying verbs past about 20 words stay weighed (2 Ne 1:6 passed).
- 2 Ne 9:5 (atomicity): "from whence we came" is a where-type relative, which stays on the review route (FW-REL-W47, w342). Fix: when/where/whence/whither relatives are excluded.
- 3 Ne 28:35 (over-merge): the purpose clause can be read with "trampled" or with "get rid of". FW-UNSURE keeps the published lines. Static hold, and a lever 2 attachment item.
The silent band's right-edge join is a known limit (ledger SILENT_BAND_RELATIVE_RIGHT_EDGE). Ship when the re-run shows the 49 at their lensed lines.

## 109. SEAM_PURPOSE_TO_BETWEEN (class 10), gate (nothing published), 2026-12-16

Rebuilt to FW-PURPOSE-TO as narrowed (b5e635e): a to-phrase on a relative's own verb stands unless it competes with that verb's purpose or complement, and an appositive in the object is a plain phrase. The recount found 31 sites in 29 verses, not 33. No free verse goes under a new review hold. Reach: 3 published verses, lensed with two planted faults; both lenses caught both.
- **Passed both:** Alma 24:7 ("these our brethren, the Nephites, unto us to preach unto us," with "and to convince …" on its own line, since w259 covers the first to-phrase only); Mormon 5:4.
- **Held:** Mosiah 23:33 (over-merge). The relative in the object is describing, and w148 (a) gives it its own seam, while w259 keeps the to-phrase with "sent". The anchors of reading (ii) are a defining relative and an appositive. Which rule governs is with the wiki.
- **Round 3 (w47 cues, after the wiki's 6a287c6 and canon 7ee5f7b).**
  - Mosiah 23:33 reads describing, so it comes between: left to the weights, keeping its published three lines.
  - Mormon 5:4 ("the country which lay before us") reads open by the cues and goes to review with its lines stored.
  - Published reach: Alma 24:7 alone.
  - A to-phrase on a describing relative's own verb is not between (Alma 5:27, as the canon bullet names it).
- **Review readings from the wiki (atu-nlp-wiki 847497a, per verse, w25, unaudited; not a cue).**
  - Mormon 5:4: defining, so "to destroy" joins "get into" (moderate). It passed both lenses above at those lines. **Not released (corrected the same day):** the review-release route only releases lines the engine itself makes (`publish_steps.hold_drift` releases a row only while the folder's lines equal the stored ones), and the engine reads the relative as open, so it does not make the join. The wiki's reading is not a v3 call: a70's v3 is two line-blind readers with the which-one and removal tests, run as a calibrated pass, never a single verse. A pin would be a one-verse carve-out (m152). It stays in review at its published lines. Exit: a calibrated v3 pass that reaches Mormon 5, or a w47 cue that can see a locative restrictor ("which lay before us").
  - Alma 57:4 (a possessive head, "their other cities") and Alma 13:1 (weak): describing, so they come between and the published lines stand. After the wiki's w58 audit (860eead), Alma 57:4 drops to weak and stays a review row.
  - Alma 17:8: either reading fits, so it stays in review.
  - Alma 42:2: "to keep" on "placed" or "turned" is a parse question. It goes to lever 2 and stays held.
  - The cues cannot see a possessive head or a locative restrictor; the wiki agrees review is the right engine route for these.

## 110. m204 round 2: the 2350707 rebuild lensed, 2026-12-16

readers-bofm rebuilt the m204 lists on 2350707, after the day's four switches shipped. The union has 1,075 verses that release with a line change. The lens set leaves out three groups:
- 348 verses already lensed in round 1 at the same released lines. Their verdicts stand.
- The rebuild notes' stay-held verses.
- The W265_HOLD set and 1 Ne 22:17.

That leaves 712 verses: 667 review-list rows, 25 movers since an earlier lens, and 3 new verses. They went out in 18 batches, each with two planted faults, and every batch caught both of its plants.

Result:
- **147 pass both lenses.** They release at their lensed lines (wave 4).
- **565 stay at their published lines.**
- Among the named verses, Mosiah 18:4 passes (Mosiah 18 is the sampling passage). The join "did go forth / to a place which was called Mormon" mends a cut between a motion verb and its goal.
- Held: Alma 52:10, Hel 12:18, Alma 10:14, Alma 30:23, Alma 24:15 and Mosiah 7:9.
- 2 Ne 1:17, Alma 47:12 and W of M 1:7 pass.

Classes the rejects point to. These are engine work, not verse fixes:
1. **A noun cut from its *that*-clause below the bound** (FW-BAR-REL with w93: in doubt the words stay together). Rejected in every book, among them Alma 44:11 and 47:6, which canon names as joined. Ledger W93_REVIEW_LISTER_NOT_BUILT and NOUN_APPOS_REVIEW_SUBCLASSES are the existing homes.
2. **Engine-review lines past the bound with licensed seams untaken.** Most of the 401 past-bound review rows are affected. The untaken seams include:
   - the *that* after a verb of saying past about 20 words (w313 (2)(b));
   - list breaks (FW-LIST-DEFAULT);
   - appended conjoins (w328 (a));
   - a frame past 15 words (FW-KEEP-JD);
   - describing relatives;
   - the *because of* phrase.

   The *because of* phrase rule (w306 (a)) is built (seam_sim's W130_CUT_SYL), so where a review row still joins it, the question is why it did not act there. readers-bofm should probe this before anyone calls it unbuilt.
3. **Faults the published lines already carry, which a release would keep.** Examples: a subject left alone at a title, and a trailing phrase stranded below the bound. These are not release blockers in themselves, but the verses are wrong as published.

Canon question for the wiki: w327 (b)'s one-word pronoun subject against its own Mosiah 17:4 example "And he / being concealed", counted as two words. Mosiah 9:3 "And yet, I / being over-zealous" turns on whether *and* counts.

Five wave-4 verses also carry an edition-flags hold with its own ruling. readers-bofm held them back from the dry run, and atu-method decided them the same day:
- **Lifted, released at the lensed lines in the next wave, hold removed in the same commit:**
  - 2 Ne 4:13 (SEAM_D3_INSIDE): the released layout is the one long line FW-SIZE-OUTER names for this verse ("2 Ne 4:13 and 3 Ne 8:5 stay long"), with no split inside the subject series, so the hold's concern does not arise.
  - Alma 24:5 (SEAM_BAR_NAME): the release mends the name cut "his brother / Anti-Nephi-Lehi" that the hold was about.
  - Alma 38:3 (PAIR_UNDER_SHARED_MODIFIER): the release mends the "faithfulness / and thy diligence" split under "because of", pairing the four members 2+2.
- **Stay:**
  - Alma 34:33 (SEAM_WHERE_REL): the a70 readers split, and it is on Stan's v4 list (m41). A lens pass does not supersede that.
  - 2 Ne 25:6 (SEAM_GROUP_C): the earlier lenses split on this same released line (sec. 78's w244 list), and round 2 cleared it. The two rounds disagree, so in doubt the published lines stand (w244).

## 111. SEAM_OUTER_RULED_BREAKS, §7.3 design audit, 2026-12-16: NOT APPROVED on both lenses

The design was readers-bofm's DESIGN.md with an in-memory prototype on the 401 past-bound review rows: 70 layouts changed. Both lenses read every changed layout and probed the prototype read-only. About 20 layouts cut a unit canon keeps whole.

Blockers, both lenses agreeing:
1. **The waiver is not limited to the ruled unit.** It skips test (1) and the "no predicate" test for every top in both parts, so material outside the ruled break goes through.
   - Hel 16:23 parts a fronted *notwithstanding* phrase from its clause.
   - Mormon 7:7 moves the matrix's "in a state of happiness" onto the relative's line.
   - Alma 57:25 parts "nevertheless" from its clause.
   - FW-SIZE-OUTER's exception covers the named break, not its neighbours ("Each ruling keeps its own conditions; grammar bars stand").
2. **The w222 guard is inverted when every member carries its own preposition.** The head's case word is stripped, so the opener test fails. Examples: Omni 1:25 "/ and in revelations,", Jacob 2:12, 2 Ne 27:2, 3 Ne 10:14, Hel 6:9.
3. **A list inside a noun phrase is cut inside the phrase** (FW-BAR-NP; "nothing is cut inside a constituent"): 2 Ne 10:15, 2 Ne 14:6, 3 Ne 16:10, 4 Ne 1:24, Alma 1:29, Jarom 1:13. A shared postmodifier is caught only on the last member (2 Ne 29:4, the FW-BAR-NP example shape).
4. **"A list of three is flat by construction" is false.**
   - Mixed links: Mosiah 1:10.
   - An appended conjoin with no dependent: Alma 57:25.
   - A nested list opened when its outer list went to review: Ether 2:1, "the friends of Jared / and his brother".
5. **Review and refusal verdicts do not hold for the unit.**
   - Half-releases: Ether 2:1, 3 Ne 27:19.
   - Knock-on layouts take seams the class refused: Hel 16:23 cuts "signs / and wonders", Mormon 7:10 cuts "fire / and the Holy Ghost", Jacob 2:12 cuts "gold / and silver". These are set expressions.
6. **Class 4 reaches the seam w326 (b) keeps, on Stan's 3 Ne 2:9.** This is moot after the wiki's narrowing to w324 (b) sites, but the guard is still owed.

Conditions:
- **Ranking.** The key is rank-first while canon is "best by weight" (FW-SIZE-OUTER, w102 (5)). FORCED_SPLIT_RANK_FIRST was closed only because OUTER_ATU takes complete seams; ruled breaks reopen it.
- **The OUTER_CONTENT prefix.** It makes any ruled seam beat a released clause seam. 1 Ne 19:10 drops a published describing-relative break for an *according to* break.
- **REL_END's re-order** sits ahead of rank past the bound.
- **The phrase classes** need four refusals:
  - a predicate conjunct after the phrase (1 Ne 16:3, ruled refuse);
  - a negated host goes to review;
  - an *only / save / except* phrase under a negative (Moroni 10:19);
  - a phrase head that is a conjunct (Hel 6:24 *not … but*).
- **w242's exception by position, not only by parse:** 1 Ne 22:5, 3 Ne 9:9, Hel 13:16.
- **Vocative members** (Hel 9:21) and **a member that begins with a verb** (Mormon 7:10) are refused.
- **The prototype is wider than the design.** It skips required_pp, hangs_on_noun, lone_complement and verbless_be, so the reach is overstated. It also predates the narrowing.
- **The test (4) waiver is unused and can only widen.** Drop it.
- **Calibrations that cannot fail:**
  - Mormon 4:1 and the real 1 Ne 10:19, because no class is asked.
  - Hel 14:11, which passes on a clause seam.
  - 2 Ne 4:13's m40 point, which the frame join guarantees.
  - 1 Ne 14:4's be-predicate check.

  No ablation proves any guard.

The *because of* and *according to* classes are close. The list class needs the fixes and a re-audit. Decision: split the switch so the phrase classes can go first.

## 112. SEAM_OUTER_RULED_PHRASE (switch A), design re-audit, 2026-12-16: APPROVE WITH CONDITIONS on both lenses

This is the reworked phrase half: *because of* (w242 (a), w306 (a)) and *according to* (w296 (a)) past the bound, in the pair ranking (P). Neither lens found a blocker. Sec. 111's waiver-scope blocker is fixed: the waiver now covers only the ruled phrase's own tops. (P) ranks non-ruled seams exactly as shipped and compares the ruled seam lean-first, then by weight. The ablations reproduced, except no_end's proof, which rested on a false fire.

Conditions before build:
1. **Negation reader.** It must read not, never, no (including *no more*), nor, neither, and none / nothing as arguments, across the host's clause. Must-review: Hel 13:18 (planted). Must-not: Alma 42:28. Frozen Mosiah 3:22 shows the gap but is not a calibration.
2. **Cleft refusal** (FW-BAR-CLEFT): a host with an *it* subject, *cop*, and a later *that* clause on the host. Calibrate on Moroni 7:2 with no_end off.
3. **no_end** gated by part of speech; re-run its proof.
4. **Span-based inside hold.** Any final break inside a taken ruled phrase's span, old or new, holds the verse. This replaces the relative-keyed hold and covers Alma 59:1, Alma 13:26 and the member-seam verses. atu-method's choice, over exempting member seams.
5. **Two checks to their canon terms.** The appositive check on w143 (b)'s terms (Jacob 5:14 held with Alma 40:15). The frame check for phrase frames only (3 Ne 5:2 held; a fronted-clause knock-on must not be held).
6. **Far-edge guard.** Where text outside the phrase follows it in the span, the ruled break is taken only with its far edge also a break (3 Ne 6:3 keeps "/ that they might have").
7. **Nesting.**
   - No inner ruled break inside an opened, untaken outer ruled phrase (3 Ne 1:26).
   - The unit-verdict nesting test is reversed to `x["sub"] <= y["sub"]`, with a planted known-bad.
8. **Visibility.** Named breaks left shut with the waiver are listed in the reach report and the review list (FW-UNSURE: it "closes none that a ruling has named").
9. **Calibrations.** Every guard proof is asserted in calib_a.py with exit 1. The Alma 37:16 fixture asks no class, so it is replaced.

Settled from canon: 3 Ne 2:13 and 3 Ne 3:11 drop fronted-clause breaks that join under a93 / a98 (15 words, frame-marker words not counted, FW-SIZE-FRAMECOUNT). These are drops canon allows.

Found outside A: w306 (a) below the bound is released but never forced (seam_sim w130 block; w212b runs for *according to* only). Ledger W306_BELOW_BOUND_NOT_FORCED.

## 113. SEAM_NOUN_APPOS_DOUBT_JOIN, verse gate on da20a6a, 2026-12-16

The reach is 17 published verses, lensed as one packet with two planted faults; both lenses caught their plant.

**Passed both, 10 verses:** 2 Ne 33:7, Mosiah 19:25, 21:35, Alma 43:29, 46:20, 47:6, 49:13, 56:11, Hel 2:3, Mormon 5:1.
- Alma 47:6 and Mosiah 21:35 are canon's named joins.
- Hel 2:3's carried layout is w324 (b)'s.

**Held at published lines, 7 verses:**
- 3 Ne 23:1, "a commandment I give unto you that ye search": the clause is postponed past the predicate, so it is w120's S-a, taken by default, not w93's doubt.
- Alma 29:9 and 3 Ne 27:13, "this is my glory, that …": the clause may rename "this" across the copula (w120 / w187 (a)) or sit on the noun. The lenses split, so it goes to review (w244).
- Alma 58:10, "give us strength that we might retain": a finite purpose clause weighed by length (w285, m122's 17), not a noun complement. Its line is 24 words, with an unbroken list.
- Alma 30:40, "evidence … that there is no God, / or that Christ cometh not": the coordinated pair of clauses is stranded (FW-WT-PAIR).
- Moroni 2:2 and Alma 56:43: carried faults. A fronted object is cut from its verb (m104; FW-SEAM-SD).

Classes to build into the switch before these release:
- (i) A noun-appos site whose clause is postponed past the predicate is w120's S-a, not a doubt site.
- (ii) Coordinated that-clauses on one noun join or break together.
- (iii) A that … might / should clause after a verb's object noun is read as a purpose clause under w285 where the verb is not a speech or command verb (Claude's analysis; the lenses' reading).
- **Correction, same day: Alma 30:40 passes.** The atomicity reject and atu-method's follow-up class (ii) both read the coordinated *that*-clauses on *evidence* as an FW-WT-PAIR pair, and canon says otherwise. FW-WT-PAIR: "Content-clause members of a *that*-series are not this pair's: a32 governs them at any count (w289 (a))". Under a32: "a two-member *that*-series whose members are each six words or fewer breaks at the second member". The released layout, "…what evidence have ye that there is no God, / or that Christ cometh not?", is a32's. The over-merge lens cleared it. The reject is overturned on canon, as with 3 Ne 1:19 and Alma 18:43. Class (ii) is withdrawn.

## 114. NOUN_APPOS_DOUBT_JOIN follow-up (classes (i), (iii) and a32), verse gate on 1d69a5d, 2026-12-16

The follow-up moves three verses, lensed with two planted faults; both lenses caught their plant.
- **Passed both:**
  - Jacob 3:9: w120, a postponed content clause on *commandment*.
  - Alma 30:40: a32's second-member break.
- **Held: Ether 7:25** (atomicity reject). The (iii) break before *that they should go* on *power* is unmotivated: a w285 purpose clause joins by default, the joined line is about 23 words, and it sits below the bound. The release also keeps the published cut of *go* from its goal, leaving "whithersoever they would;" stranded (FW-COMPLETE). It stays at its published lines, so the move does not go to Stan.

## 115. NOUN_APPOS (iii) rework and Alma 58:10, on 943ec3a, 2026-12-16

**Correction to sec. 114, Ether 7:25.** The first ground of the atomicity reject was "a w285 purpose clause joins by default, the joined line is about 23 words, and it sits below the bound". That ground does not hold. A finite purpose clause is weighed under FW-KEEP-CEIL, not barred below the bound: "A former ceiling is a calibration point, the length at which an average alternative break wins, not a cut-off: m122's 17 for a finite purpose clause (restored with that join by w285, which withdrew w205)." At about 23 words, a break before *that they should go* is a weighed outcome that canon licenses. Ether 7:25 stays held on the second ground alone, the *go / whithersoever they would* cut. Whether that cut is barred waits on the wiki (come/go's first direction slot; ledger GO_WHITHER_CLAUSE_CUT).

**The (iii) rework as built (NOUN_APPOS_PURPOSE_WEIGH) is not approved, and nothing ships.** It holds a (iii) site joined everywhere below the bound unless positive signs reach the threshold. That makes the join a cut-off at the bound, which FW-KEEP-CEIL rules out, just as it rules out the old force at 17. The fix is to give the clause w285's join weight and let the length cost (FW-SIZE's curve) beat it near 17 words at an average seam, so that the release point varies by verse. *should / can / could / would* get that weight too (ledger W285_JD_MODALS_NOT_LIVE).

**Alma 58:10 is not lensed.** Its reach comes from the bar-shaped rework. Its 24-word joined line is past the calibration point with no positive sign, and sec. 113 held it on these grounds. It stays at its published lines. A correct weighing is expected to leave it unmoved; the next reach will show whether it does.

Also from this build report:
- Switch A's movers are re-measured after W130_LOOKAHEAD lands.
- REVIEW_RELEASED_STALE_UNHELD is owed and approved for readers-bofm to fix.

## 116. Mosiah 18 pins (a41303f), reach on readers-bofm 41e6fc3, 2026-12-16

FW-HANDSET yields Stan's Mosiah 18 hand edits. Unpinning changes eight verses on the site, and these were lensed whole, with Stan's pinned lines as the "now" side, judged on canon alone, plus two planted faults. Both lenses caught their plant.

**Passed both, 5 verses (unpinned lines may go to Stan's ship question):** Mosiah 18:3, 18:5, 18:8, 18:17, 18:27.
- 18:3 and 18:8: a finite purpose clause joins by default (w285), at 16 and 13 words.
- 18:5: w59 (a)'s 23-word anchor line stays whole.
- 18:17: an *or* renaming joins (w143 (b)); the trailing phrase joins (w130).
- 18:27: the fronted *if*-clause joins at about 10 words (FW-KEEP-JD); there is no break after *every one* (S-h calibration).

**Pins kept, 3 verses:**
- 18:9: rejected by both lenses. The release drops "may be in, / even until death", the w53 break canon names and BoFM's calibration must reproduce. The ruled-case row binds: it comes from canon, not from the pin. Ledger W53_EVEN_AFTERTHOUGHT_NOT_TAKEN.
- 18:28: atomicity reject. The release keeps "impart of their substance / of their own free will …", an S-h break below the bound with no motivation. w59 (a)'s 18-word anchor is that whole line (the wiki's coherence table, w59 row). The over-merge lens cleared the joins it makes but flagged the same ambiguity about the anchor's span. Ledger: note on W130_TRAILING_ADJUNCT_JOIN.
- 18:13: atomicity reject, low severity. Its two joins are right (w152 (a)'s class; a trailing phrase), but it keeps "And when he had said these words, / the Spirit of the Lord was upon him", a frame that joins at 15 words or fewer (FW-KEEP-JD). Ledger FRONTED_FRAME_JOIN_AT_15_NOT_TAKEN.

**Pins with no effect, 7 (18:1, 11, 14, 18, 25, 29, 32):** the engine gives Stan's lines, so removing them moves nothing.

**Pins masked by a hold, 3 (18:2, 10, 30):** these are kept until each hold's class ships.

Packet, verdicts and key: private review folder, m18-pins/lens/p1.

## 117. SEAM_OUTER_RULED_PHRASE (switch A), verse gate on readers-bofm 41e6fc3 plus the review-released fix, 2026-12-17

The reach is 9 verses, published and pregold alike. They were lensed whole with two planted faults, and both lenses caught their plant. Alma 4:14 and Alma 38:3 no longer move: the REVIEW_RELEASED_STALE_UNHELD fix holds their lensed lines.

**Passed both, 7 verses:** 2 Ne 9:3, Alma 57:36, Alma 62:1, Hel 7:14, 3 Ne 2:13, 3 Ne 4:18, 3 Ne 8:12.
- Each takes the *because of* break that w242 (a) / w306 (a) name, at a joined line of about 20 syllables or more. Each phrase closes a main or purpose clause, never a relative clause.
- Alma 57:36 drops the break before *that we might not all perish*. The joined line is 15 words, and a finite purpose clause joins by default (w285; FW-KEEP-CEIL's calibration point is 17).
- 3 Ne 2:13 and Alma 62:1 join a fronted clause after *And it came to pass that*, at 15 and 13 words with the frame-marker words not counted (FW-SIZE-FRAMECOUNT; FW-KEEP-JD). 3 Ne 2:13 sits at the threshold, as sec. 112 recorded.

**Held at published lines, 2 verses:**
- Alma 51:14, over-merge reject. Taking the verse off review exposes the engine's own join "when Moroni saw this, and also saw that the Lamanites were coming into the borders of the land". Each verb carries its own complement, so the pair splits (FW-WT-PAIR's m107 limit). Ledger ENGINE_M107_PAIR_JOINED.
- Alma 42:28, over-merge reject on doubt. This is the engine's own join "If he has desired to do evil, and has not repented in his days". Both members are within 6 words; the join stands only if *in his days*, a time adjunct on an intransitive verb, is not an "oblique" in m107's sense. That reading has gone to the wiki. Until it rules, the words stay as published.

Switch A ships with these two held statically.

## 118. (iii) as a weight, SEAM_GO_WHITHER and the modal widening, on readers-bofm 41e6fc3, 2026-12-17

Three movers were lensed whole against their published lines, with two planted faults; both lenses caught their plant.

**Passed both:** Ether 7:25, "…which gave power unto the prophets / that they should go whithersoever they would; / and by this cause…". *go whithersoever they would* joins under the come/go bar (FW-SEAM-SH, the wiki 4689d21). The purpose clause on *power* is released at 23 words, past m122's calibration point.

**Held at published lines:**
- Mosiah 8:18 (atomicity reject). The weight releases "a means / that man, through faith, might work mighty miracles;" at 14 words. At NP_PURPOSE_W = 1, an average seam releases at 14 words in the oral band and at 20 in silent. FW-KEEP-CEIL puts the average release near 17 ("A former ceiling is a calibration point, the length at which an average alternative break wins"), so the oral band is under-calibrated. The weight does not ship; it goes back for a per-band calibration.
- Hel 6:8 (atomicity reject). The *whithersoever* join is right. But lifting the hold also ships the engine's own break "have free intercourse one with another, / to buy and to sell …", which cuts a *to*-infinitive from its verb (FW-PURPOSE-TO) or, read as a noun's infinitive, belongs in review. Ledger ENGINE_TO_PHRASE_CUT_AFTER_NOUN_OBJ.

**Rulings on the build report:**
- The modal widening does not ship. 10 of its 15 published movers are result clauses, and canon keeps those out (w196 (a): "Complements and result clauses are outside it, as before"). It needs a discriminator between purpose and result first; the *who art thou, that …* sites and Mosiah 24:15 go to review. Ledger W285_JD_MODALS_NOT_LIVE.
- The fixed 17-word release of purpose advcls (SEAM_M119 R5, oral only) is a cut-off that FW-KEEP-CEIL rules out. It moves onto the same weight later, as its own measured change. Ledger PURPOSE_R5_CUTOFF_NOT_WEIGHT.
- A D3 seam releasing earlier than an average seam is how FW-KEEP-CEIL works ("the release point varies by verse"). The must-find "about 14 words stays joined" was meant for an average seam, so its fixture must be one.
- SEAM_GO_WHITHER may ship on its own. It is a grammar bar and its published reach is 0. Ether 7:25 then goes to Stan's ship question at its lensed lines, provided the engine with GO_WHITHER alone gives exactly those lines.

## 119. Switch A live; the graded purpose weight and the purpose/result discriminator, on readers-bofm 22663cb, 2026-12-17

**Switch A is live** at readers-bofm 22663cb, sw v569. The live 2nephi and 3nephi pages equal the build (CR stripped). 2 Ne 9:3 and 3 Ne 8:12 show sec. 117's lensed lines word for word.

**SEAM_NP_PURPOSE_WEIGHT, graded: accepted.**
- A flat weight cannot land at 17 words in the oral band, because its length curve is flat from 14 to 25 words. The weight therefore grows below 17: w(n) = w17 + 0.5·max(0, 17−n).
- An average seam releases from 17 words in both bands, and a D3 seam from 15. That is FW-KEEP-CEIL's calibration point, and its "the release point varies by verse".
- Mosiah 8:18 is joined in both bands, and Alma 58:10 keeps its break.
- Reach is 0 published and 0 pregold. The 0.5 slope is ours.
- It ships after SEAM_GO_WHITHER, with no page change.

**W285_DISC, the purpose/result discriminator:**
- **(ii) FW-UNSURE governs, not sec. 118's "go to review".** "Where it is unsure whether a break would part a thought, no break is made; the line stays long." The 11 unsure sites keep their words together and are listed in the reach report. Every mover is lensed whole. Past the outer bound, FW-SIZE-OUTER's review route applies ("in doubt the words stay together"). No ruling names a break at any of these sites. The build is rerun and its reach re-measured.
- **(i) Is a negated *can / could* clause after an agent's act a purpose clause?** That is a theory question, sent to the wiki. Until it rules, *can / could / would* with a negator stays outside the widening. Ether 3:22, Alma 50:4, Alma 57:9, Ether 9:33, 2 Ne 25:20, 2 Ne 25:28 and Alma 5:43 stay at their published lines. The widening under-reaches there, and nothing regresses.
- The 3 Ne 18:38 trace is accepted: SEAM_W319's post-layout step (w332 (a)) reacts to the longer line. Under the discriminator the verse does not move.
- The ship order stands: GO_WHITHER, then the weight, then the discriminator once its rebuilt movers pass the lenses.

## 120. SEAM_W121 rebuilt on a95's line test (a85), verse gate on readers-bofm 96dcd54, 2026-12-17

Seven published movers were lensed whole against their published lines, each gaining one break before *that*. Two planted faults went in with them, and both lenses caught both.

**Passed both:** six verses, each past a95's "about 20 words" for the joined line, and each verb in the class of verbs of saying in FW-BAR-COMP's verbs-of-saying bullet (w313 (2) (b)):
- 2 Ne 33:12 *pray* (29 words);
- Mosiah 18:24 *commanded* (21);
- Alma 46:16 *prayed* (22);
- Hel 8:18 *say unto you* (24);
- Hel 10:11 *declare*, before the quoted oracle (25; the first *command you, that* stays joined at 15);
- Mormon 8:23 *say unto you* (21).

Mosiah 18:24 and Mormon 8:23 sit at the boundary. a95 makes the break "weighed, never forced" past about 20, so they stand as the weight gives them.

**Held at published lines:** Alma 20:12 (atomicity reject, and flagged independently by the over-merge lens). *told him all the cause of his tarrying …, / that he did not go …*: *told*'s object is already filled, so the clause belongs to the noun. w282 does not reach a content clause on a noun (w148 (a)), and in doubt the words stay together (FW-BAR-REL's w93 bullet). The joined line is about 32 syllables, below the bound. Ledger W121_NOUN_CLAUSE_AFTER_FILLED_OBJECT.

**Alma 9:24, W121 with W319:** not an interaction defect.
- W121 takes *decreed, / that if …* (30 words joined). W319 then gives the content clause's fronted *if*-clause its own line, *… rebel against him / that ye shall …*. That is w319 (b)'s default for a clause frame before its main clause; the joined line is 20 words, past FW-KEEP-JD's 15.
- w321 (b) (i) already describes a content clause whose own main clause comes on a later line.
- The round-3 must-not guards W121's own seam: no W121 site at the resumptive *that* (FW-COMPLETE). That still holds. Its assertion should test W121's sites, not line openings with W319 off.
- The verse stays held under its three holds. It is lensed whole before any release.

**Next:** rebase onto 8034e28 and run a fresh off-identity check. The three review-released verses (Alma 38:3, Alma 5:56, Mosiah 15:28) must show at their lensed lines in the rebased reach. a85 goes to Stan with the six verses, and Alma 20:12 stays held.

## 121. SEAM_FJ_NONVERBAL_PRED: how FW-KEEP-JD's 15 binds the switch's joins, on readers-bofm 96dcd54, 2026-12-17

readers-bofm built the switch to the narrowed scope: a copular predicate's own function words after its copula (case, det, amod, nmod:poss) no longer stop the frame-join walk, and a clausal dependent or a parenthetical still does. Its calibration passes. Switch off, the output is byte-identical. Switch on, the reach is 10 published verses and 11 pregold (the extra is gold, counted only). Seven are in class at 15 joined words or fewer. Six joins pass 15: Mosiah 29:27 (27), Alma 39:6 (23), Alma 60:12 (19), Mosiah 2:17 (24, gold), Mosiah 23:25 (27, engine only) and 2 Ne 28:3 (35, engine only). Receipts are in the private build folder `fj-nonverbal-pred` (movers-whole.txt, cal-final.log, fixture-search.tsv).

**Ruling (atu-method, applying FW-KEEP-JD; no new canon):**
1. **The 15 binds each join the switch makes, tested directly.** FW-KEEP-JD: "the frame keeps its own line only when the joined line would pass 15 words", measured "as w321 (b) and w329 (c2) measure, on the laid-out joined line". The switch's only licence is that short join (a93, a98), so the licence ends at 15. The switch tests the joined line itself, with SEAM_W319_LEN's word measure, so one figure has one measure. Past 15 it does nothing, and the input break stands. W319's own bars (w254's subjectless main clause, a class 2 content clause) decide whether W319 *adds* a frame break. They license no join, so they cannot carry a join past 15. This removes all six misfires.
2. **The switch changes only the walk past the predicate's own words.** It never fuses other interveners: not the conjoined parts of a frame (Alma 39:6, Moroni 7:19), not stacked frames (Mosiah 23:25), and nothing inside the frame. Alma 39:6's new *a sin / which is unpardonable* is a side effect of that fusion and is barred with it.
3. **Corpus must-nots replace the planted-only 15 check:** Alma 39:6, Mosiah 23:25 and Mosiah 29:27 come out identical with the switch on and off, in both bands. The planted check stays as well.
4. **SEAM_CONJ_CLAUSE's Alma 30:9 row:** the restated fixture is accepted. *or rather, if he believed in God it was his privilege to serve him* is FW-KEEP-JD's own short join (14 words). The row's point still holds: the conjunct opens its own line at *or rather*, and the bar never stops a line before its predicate.
5. **SEAM_INPUT_GUARD's Alma 32:26 row:** revert the flip. The joined line *Now, as I said concerning faith--that it was not a perfect knowledge-- even so it is with my words* is about 19 words, past 15. Under (1) the input break stands, so the row keeps its original assertion. If SEAM_W319_LEN's measure gives 15 or fewer, the case comes back to me.
6. **2 Ne 28:3 is a parse defect.** Token 12 *churches* is nsubj of 40 *Lord*, and 40 hangs as parataxis on the root *come*; the quote *I am the Lord's* belongs under 28 *say*. It is a lever 2 candidate (ledger PARSE_20261206_LEVER2_GAPS). Under (1) the switch no longer reaches it.

**Next:** rebuild under (1)-(3), re-run calibration and the off-identity check, then the reach. The published reach should be the in-class seven: Alma 13:20 (12), Alma 22:3 (15), Alma 30:9 (12 and 14), Alma 62:23 (14), 3 Ne 27:8 (14 and 13), Mormon 8:17 (12) and Moroni 7:11 (13). Any other mover comes back to me. I lens every mover whole before ship. The pin on Mosiah 18:13 stays until the switch passes.

## 122. SEAM_FJ_FREEZE_ON_BOUND: when the whole-frame freeze lifts, on readers-bofm 96dcd54, 2026-12-17

readers-bofm built the whole-frame freeze fix (ledger ENGINE_M107_PAIR_JOINED). It is default-off, and switch off the output is byte-identical. A frame is lifted when (a) its join site ends up broken, in practice by W319's cut; (b) the joined line is past the bound; and (c) the freeze acted inside the frame. The six calibration checks pass. They find Alma 51:14 and Alma 42:28; they keep 1 Ne 15:24 and 1 Ne 22:31 as they are, within the bound; and they keep Ether 14:1 and a planted verb pair joined past the bound. The published reach is one verse, Hel 13:26 in the oral band. A pair audit of the 266 pair seams inside lifted frames found one real misfire, Alma 32:41 in the silent band, which is masked. Receipts are in the private build folder `fj-freeze-on-bound` (engine-movers.txt, pair-audit.txt, within-scan.txt, the patch).

**Rulings (atu-method, applying canon; no new canon):**
1. **The bound term goes. The freeze holds only while the frame joins its main clause on the laid-out line.** The freeze's warrant is the save bullet under {FW-KEEP-JD}: for "the fronted frames … that still join", "past it the frame still never leaves its main clause". A frame that W319 cuts from its main clause, within the bound or past it, does not still join. So nothing keeps its inside seams frozen, and each follows its own rule. The ledger's earlier wording, "within the bound", stood in for "while the frame's join holds"; it was written before W319's cut was in view. A frame that still joins keeps today's behaviour, past the bound included. Lift when (a) and (c) hold.
   - **1 Ne 15:24 becomes a must-find.** *and whoso would hearken unto the word of God, / and would hold fast unto it*: each verb carries an oblique (*unto the word of God*, *unto it*), so FW-WT-PAIR's limit splits the pair (m107, any oblique, atu-nlp-wiki 7c062d5). That is Stan's 2026-12-10 pin. The engine moves to his lines.
   - **The replacement must-not** is a frame that still joins its main clause, with a seam inside it: the freeze holds there, in both bands. Use a corpus case if the fixture search finds one; otherwise plant one.
2. **Alma 32:41 is not this switch's class.** *with great diligence, / and with patience* is a pair of members within 6 words under one governor, so FW-WT-PAIR (2) keeps it "on one line". The rule says on one line, not on a line that is the pair alone. pair_join closes an input break only when the joined line is the pair itself, which is an engine gap of its own. It gets its own default-off switch and reach. Must-find: Alma 32:41, silent band. Must-not: a pair FW-WT-PAIR's limit splits (Alma 42:28). Ledger PAIR_JOIN_WHOLE_LINE_ONLY.
3. **protections.json: the four rows are accepted.** FJ_FMF, FJ_FMN_WITHIN, FJ_FMN_PAIR and FJ_FMN_PLANT are module-level tuples. Each is read only inside calibrate_fj_freeze_on_bound (patch, the function's own hunk), which fits the scan's class "calibration fixture: read by a calibration or an anchor report only". The scan's own text says to rewrite the hash "with --write-hash after review"; this section is that review. The lock is not breached. Ruling (1) changes FJ_FMN_WITHIN's members, so rewrite the hash once more after the rebuild, and name this section in the commit.
4. **Hel 13:26.** The W319 comment names *if a prophet come among you / and declareth …* as a misfire of W319's first build. That build withdrew the frame's join and let the layout break inside the frame; the comment records the wrong mechanism, not a ruling that this seam joins. Under FW-WT-PAIR, *come* is not bare (*among you*), so the closed pseudo-coordination clause (1) does not reach it. The second member runs to 13 words, so (2) does not either, and the limit splits it. The break is licensed. Whether to take it is the lenses' call, and they read the verse whole.

**Next:** rebuild under (1), with 1 Ne 15:24 as a must-find and the new must-not. Rewrite the protections hash, rebase onto main and run a fresh on/off. Report the reach (publish diff, flags on vs off) and the engine movers. The eight review-released verses must show at their lensed lines. I lens every published mover whole before ship, Hel 13:26 included.

## 123. W285_DISC rebuilt on the purpose/result test (ccae5f7), on readers-bofm 6f18f9d plus the graded weight, 2026-12-17

readers-bofm rebuilt the discriminator on the FW-REASON sub-bullet. FW-UNSURE's bar (words together below the bound) is in it. The calibration asserts the canon's classes: purpose Mosiah 23:2, Alma 50:4, Alma 26:6, 2 Ne 25:20; result Alma 2:35, 2 Ne 7:2, 1 Ne 17:45, 3 Ne 18:38; unsure Ether 9:33. With the switch off, the output is byte-identical. The published reach is 11 verses, and every one joins at its *that*: 2 Ne 1:8, 2 Ne 8:12, Mosiah 11:27, Mosiah 24:15, Alma 12:20, Alma 20:20, Alma 32:9, Alma 43:40, Hel 9:8, Ether 4:1 and Ether 12:25. The pregold reach is 12; the extra verse is gold and is counted only. Of the 50 sites, 29 change class from the proxy. Receipts are in the private build folder `iii-weigh2/modal-disc2` (reach-published-wt-md3.txt, class-changes.txt, unsure-sites.txt, the patch).

**Rulings (atu-method, applying the sub-bullet; no new canon):**
1. **Animacy and the content class.** The sub-bullet itself names both properties: "a dynamic verb with an animate subject", and "a noun that could head a relative or content clause". A class that implements a property the canon names is not the lexicon refused for W121, where no ruling called for a noun class. A derived class is still a detector, though, and it must hold no known-bad. The person class as derived (atu-method's re-derivation from v0-cache: 80 lemmas, readers-bofm's 63 with a61) does hold known-bads, so it is used only as reviewed here:
   - **person** (animate): people, man, brother, prophet, father, disciple, prisoner, dissenter, soul, judge, being, servant, multitude, child, son, robber, inhabitant, saint, guard, priest, king, god, whore, angel, band, daughter, liar, virgin, minister, generation, murderer, nation, tribe, witness, lawyer, woman, mankind, ruler, kindred, laborer, hypocrite, soldier, leader, army, parent, widow, master, creature, tyrant, righteous;
   - **doubt**, which routes the site to FW-UNSURE: one, other, thousand, number, part, chiefest, house;
   - **out**, not persons: be, word, branch, woe, name, wisdom, promise, oak, merit, thing, midst, redemption, end, life, anger, blood, voice, enticing, iniquity, tree, envying, mercy, eye.

   Pronouns (it excluded), *who / whom* and PROPN stay as built. A subject noun in none of the three lists is a non-human cause. A new lemma the class derives later goes to atu-method before it counts. The content class (33 lemmas: time, commandment, way, day, power, covenant, intent, testimony …) holds no known-bad and stands as derived.
2. **Alma 7:1** (*having had much business that I could not come*). The sub-bullet's word is "a state". The build's be / become / adjective list implements it, but it is not the rule. *have* of possession is stative, not dynamic, so the governor is not a deliberate act and the site is result. Add *have* to the build's state set. Whether *much* licenses like *so / such* is then moot.
3. **Ether 12:25 and 2 Ne 1:8 are static-held at published lines and go to the wiki.** Each reads as a result of degree with no *so / such / insomuch* licensor: *made our words powerful and great, even that we cannot write them*, and *overrun the land, that there would be no place*. The test sends them to purpose or to unsure, and both of those join. Whether a degree result without a licensor (*even that* after adjectives of degree; a consequence of extent) falls outside the governor test is a theory question for the wiki.
4. **The blurred sites follow the test as built:**
   - Alma 30:50 and Alma 32:9 are purpose: the passive of a dynamic transitive verb, as the sub-bullet names.
   - Hel 9:8 is purpose.
   - Mormon 1:18 is result and does not move. Its attachment doubt goes to lever 2.
   - u1 (2 Ne 8:12, Mosiah 11:27) stays FW-UNSURE as ruled, so the words stay together.
5. **Parse doubts go to the batched a70 lever 2 ask:** Alma 24:11, the be + participle sites (Alma 26:6, 30:50, 32:9, 50:4, 50:5, 3 Ne 28:15), Hel 11:25, 3 Ne 3:25, Hel 4:18 and Mormon 1:18. Alma 26:6 and Alma 50:4 are named purpose sites in the sub-bullet, so their class does not wait on the parse.

**Next:** rebuild under (1) and (2), then rerun the calibration and the off-identity check, then the reach. Ether 12:25 and 2 Ne 1:8 are held. Any mover outside the other nine comes back to me with its class and the lemma that decided it. I lens every mover whole before ship.

## 124. Lever 2 ruled records (Alma 20:12, Alma 8:10, Alma 58:10), verse gate on readers-bofm b2e4686 (wt-lv2), 2026-12-17

The three rule-settled parse corrections each passed udtools level 5 before and after. They are recorded under the ledger ids lever2-ruled-gates-sec120-alma-20-12, lever2-ruled-wiki-44791c7-alma-8-10 and lever2-ruled-wiki-44791c7-alma-58-10. They moved two published verses (publish diff, identical for published and pregold). Alma 20:12 does not move: its class goes from W339 backshift to NOUN_APPOS_DOUBT on *cause*, and its lines are identical. Both movers were lensed whole, each lens with two planted faults, and both lenses caught both. Packet: private lever2/lens/p1.

**Alma 58:10 passes.** *Therefore we did pour out our souls in prayer to God, that he would strengthen us / and deliver us out of the hands of our enemies,* puts the prayer's content clause on its noun's line (SEAM_NOUN_APPOS_DOUBT_JOIN, 16 words). Its second member keeps its own line. That is FW-WT-PAIR's limit: the members run 5 and 9 words, and m107 applies, since each verb carries an object. The atomicity lens found nothing stranded, and the over-merge lens cleared the changed join. *give us strength / that we might retain* holds, as the weight's calibration asserts. The over-merge lens's one objection falls on the last line, which this release does not change and which is already live. *our cities, and our lands, and our possessions* is a list of three in a line past about 10 words, so FW-LIST-DEFAULT takes a break there. That is a defect already in the published lines, not one this release adds, so it does not block the ship. It is logged under W265_LIST_DEFAULT_REACH_ONLY. readers-bofm's question, whether the content clause may split after its first member, is answered: yes, under FW-WT-PAIR's limit. It is not an engine class.

**Alma 8:10 is held at published lines.** Both lenses reject it, at different seams:
- Over-merge: the release joins *Nevertheless Alma labored much in the spirit, wrestling with God in mighty prayer,*. The participle is supplementive (its subject is Alma). It stands next to a noun only through *the spirit*, so the noun-phrase condition is what holds it, and FW-SEAM-SA's w60 bullet sends such a case to the a70 readers: "the break is taken when both find the clause adds a circumstance". The engine join pre-empts that question.
- Atomicity: the release keeps *mighty prayer, / that he would pour out his Spirit*. Under FW-BAR-REL's appositive bullet, a *that*-clause in apposition to an abstract noun, nominalizations of verbs taking an object clause included, is under the bar when restrictive, and "while in doubt the words stay together". A layout that keeps the clause with *prayer* exists within the bound, breaking before *wrestling*.

The published lines carry the same *prayer, / that* break, so the page is no worse while held. The parse record still lands, and the verse is static-held, as Alma 20:12 was for W121. Ledger NOUN_CONTENT_CUT_WHERE_PARTICIPLE_JOINS. The participle question goes to the a70 readers.

**Next:** ship the lever 2 records with Alma 8:10 static-held. The reach must show Alma 58:10 alone, at the lensed lines, and Alma 20:12 unmoved. Then verify on the live site.

## 125. W285_DISC final rebuild, verse gate on readers-bofm b2e4686 (patch applies on c18a396), 2026-12-17

The rebuild follows the FW-REASON sub-bullet as labelled at 915c138. Its gates pass: calibration OK, the switch-off run is byte-identical, anchors are 0 red, parity goes 25,201 to 25,192, and the ruled cases are 0 failing / 1 pending. The published reach is exactly the eight expected movers, and each joins its *that*-clause to the line before. Six sites change class from the sec. 123 build, all to result: 2 Ne 1:8 and Ether 12:25 under (1 c), and Alma 11:45, Alma 12:20, Alma 30:50 and 3 Ne 28:15 as end states. None of the six changes a line. The eight were lensed whole, and both lenses caught both planted faults. Packet: private modal-disc4/lens/p1.

**Pass both lenses (six):** Mosiah 24:15, Alma 20:20, Alma 32:9, Alma 43:40, Hel 9:8, Ether 4:1.
- Alma 32:9 is the over-merge lens's weakest clear. A state reading of *are cast out* would make it result, but with the readings in doubt FW-UNSURE keeps the words together either way.
- Alma 43:40 is unsure by (4): *cross* leaves a gap after *the river Sidon*. That keeps the words together, the same layout as the purpose join.

**Held at published lines (two):** 2 Ne 8:12 *who art thou, that thou shouldst be afraid of man* and Mosiah 11:27 *Who is Abinadi, that I and my people should be judged of him*. The over-merge lens rejects both. Each is an interrogative copular matrix, which reads as a result (Quirk p.1109 Note [c]'s type).
- The canon licenses the join: these are the u1 sites that FW-UNSURE governs (gates sec. 119), and *may / might / should* keep their purpose reading as built.
- But a merge ships only on both lenses' pass, so both are held.
- To the wiki: does the sub-bullet's interrogative-matrix step reach *should* after a *who … that* question? The step's scope is *can / could / would*.

**The builder's readings:**
1. Step (4) is checked after (3) and before (2), since after "otherwise result" it could never act. Accepted and written into the sub-bullet.
2. A state goal is read structurally: a *to / into* goal noun carrying a non-gradable adjective. Accepted as the implementation. The recorded gap: a bare abstract state noun (*sleep*, *death*) is not caught. None occurs at a site; any that appears comes to atu-method.
3. Possessive *have* decides no site; Alma 7:1 is decided at (1 c). Accepted.
4. The gap check only narrows (4). Accepted.
5. The by-name exclusion is a protection row (_W285_EXCLUDED, writer _held). Accepted.
6. The derived gradable class holds odd lemmas (*capital, lost, still, late, more, less*). None decides a site. Accepted; any site such a lemma decides is named in the reach report and comes to atu-method.
7. Class-only asserts on held or listed verses. Accepted.

**a102 trimmed:** Alma 50:5, Hel 11:25, 3 Ne 3:25, Hel 4:18 and Mormon 1:18 leave. Each now has a rule class, and no line depends on it. Alma 24:11 stays (unsure).

**Next:** ship W285_DISC with 2 Ne 8:12 and Mosiah 11:27 static-held, after the lever 2 ship. The reach must show the six passing movers only.

## 126. SEAM_FJ_FREEZE_ON_BOUND rebuilt to sec. 122, verse gate on readers-bofm b2e4686, 2026-12-17

The freeze now lifts whenever W319 cuts a frame from its main clause. The rebuild's gates pass: the switch-off run is byte-identical; with the switch on, anchors are 0 red (C3 aside), A7 is equal, parity goes 25,201 to 25,249, and the ruled cases are 0 failing / 1 pending. All eight review-released verses stay at their lensed lines. The published reach is 42 verses, with no review hold lifted. The 42 were lensed whole in four batches, each with two planted faults. All eight planted faults were caught. The over-merge lens rejected no real verse; the atomicity lens rejected ten. Packets: private fj-freeze-on-bound/rebuild/lens/p0-p3.

**Rulings on the build:**
- 1 Ne 15:24 splitting in the oral band only is accepted. m107 runs in oral only, and widening it is no part of sec. 122 (1).
- W319's calibration must not run with this switch off; that blinds the check. Its Ether 12:31 and Hel 13:26 must-nots are restated to test W319's own step (W319 adds no break inside the frame), as sec. 120 asked at Alma 9:24. Both verses pass both lenses.
- Anchor C3 (Moroni 10:32 oral) moves only after a lens. Its lines are owed, and ship-on-extras waits on them.

**Pass both lenses (32):** 1 Ne 17:50, 18:12, 19:14, 19:20, 22:31; 2 Ne 2:18, 9:24, 26:10; Jacob 7:21; Mosiah 11:25; Alma 7:17, 12:35, 14:29, 26:27, 33:21, 57:34, 62:24; Hel 5:24, 13:26; 3 Ne 4:28, 9:11, 14:24, 18:13, 18:20, 19:13, 27:6; Mormon 9:29; Ether 2:15, 5:5, 12:27, 12:31, 15:30. Hel 13:26 and Ether 12:31 are the two first-build W319 misfires; 1 Ne 15:24 moves in the engine only (pinned).

**Held at published lines (10), by the atomicity lens:**
- Bare pairs split, against FW-WT-PAIR (2):
  - Alma 29:10 *truly penitent / and coming to the Lord their God* (an adjective member carries nothing, so m107 does not apply);
  - Alma 55:15 *that they were all drunken, / and were in a deep sleep* (a copular predicate is no oblique; atu-method's ruling, confirmed by the lens);
  - 3 Ne 13:30 *which today is / and tomorrow is cast into the oven* (*is* bare).
- FW-SHARED-WORD not applied: 3 Ne 12:40 *sue thee at the law / and take away thy coat*. The two share *will* written once, and each phrase is 6 words or fewer (w263).
- A pair under a fused *whosoever*: Mosiah 26:35, and Alma 14:8 (which also leaves the 3-word line *and whosoever believed*). FW-REL-PAIR (w261) is written for *who* and *which*; whether it reaches *whosoever* goes to the wiki, and in doubt the words stay together.
- A required complement cut: 2 Ne 17:16 *before the child shall know / to refuse the evil* (FW-BAR-COMP, a clausal object).
- A participle cut from an indefinite head: Mosiah 29:7 *if there should be another / appointed in his stead* (FW-BAR-REL; the indefinite head goes to review).
- An appositive cut below the bound: 2 Ne 27:34 *the work of my hands*. w159 (a) names the verse as one line.
- A relative in doubt between describing and identifying: 2 Ne 32:8 *the Spirit / which teacheth a man to pray*, set against *the evil spirit*. The lens called this its softest reject; in doubt the words stay together.

**Why they fail:** these are the engine's own rules once the freeze lifts. Seams frozen until now meet pair and sharing rules the engine applies only partly (pair_join, FW-SHARED-WORD), and bars it does not check inside a frame line. Ledger FJ_LIFT_INSIDE_FRAME_RULES.

**Next:** ship with the ten static-held, once C3 is lensed. The reach must show exactly the 32. Then verify on the live site.

**Addendum, the wiki on *whosoever* (atu-nlp-wiki 94870c1, strong on scope).** FW-REL-PAIR (w261) does not reach *whosoever*. Stan's w283 (b) keeps the lean with *who* and *which*, and the wiki did not file an extension. So Mosiah 26:35 follows m107: both verbs carry a complement, and the release's split before *and did confess them* is right. The over-merge lens had already cleared it, so it **passes**, and the ship is 33 verses. Alma 14:8 stays **held**: *in the word of God* may be shared by both verbs, so FW-UNSURE keeps the published one line. Nine verses are held.

**Addendum, anchor C3 (Moroni 10:32, oral) lensed.** The only change splits the fronted *if*-clause's pair: *deny yourselves of all ungodliness, / and love God with all your might, mind and strength*. Each verb carries an object, so m107 splits the pair, and w141 (a) does not cover *if*. Both lenses pass it and both caught their decoys (packet: private rebuild/lens-c3). The anchor's new expectation ships with the switch (ship-on-extras). **Go:** SEAM_FJ_FREEZE_ON_BOUND ships with exactly the 33 published movers, the nine static holds and C3's new expectation. W319's must-nots stay as restated (Ether 12:31 and Hel 13:26 test W319's own step). After the push, atu-method verifies on the live site.

## 127. SEAM_FJ_NONVERBAL_PRED rebuilt to sec. 121, verse gate on readers-bofm b2e4686, 2026-12-17

The rebuild carries sec. 121's terms. The switch tests its own joined line against FW-KEEP-JD's 15, and it fuses no other interveners. The Alma 32:26 guard row is reverted to its original assertion. The rebuild also adds a knock-on guard, accepted: where the switch's settled layout differs from the off layout anywhere other than its own joins, the verse keeps its off layout and a knock-on row is logged. The guard was calibrated on Alma 14:23, Alma 5:38 and 1 Ne 10:17, with a knock-out. Its conditions: knock-on rows are listed by verse in the reach report; Mosiah 18:13's must-find passes with the guard on; and the guard acts only on the switch's own sites. With the switch off the output is byte-identical; parity is 25,192; all 13 calibrations pass. The published and pregold reach is the expected seven, with no hold lifted and none in a frozen chapter.

The seven were lensed whole. Both lenses caught both planted faults, and **all seven pass both**. Each join is a fronted frame plus a non-verbal main clause of 15 words or fewer:
- Alma 13:20 (12);
- Alma 22:3 (15, or 14 by the over-merge lens's count);
- Alma 30:9 (two joins: 12 and 14);
- Alma 62:23 (14);
- 3 Ne 27:8 (13 and 14; the middle conditional would be 19 joined and correctly stays split);
- Mormon 8:17 (12);
- Moroni 7:11 (12).

Packet: private fj-nonverbal-pred/rebuild/lens/p.

**Go:** ship after a85, rebased on that day's main. The reach must be exactly the seven, with the knock-on report. Mosiah 18:13's pin stays until the switch is live. Then the pin comes off only if the engine's line there matches the lensed join, which readers-bofm shows.

## 128. SEAM_FW_SHARED_WORD, verse gate on readers-bofm ce4b624, 2026-12-17

The switch implements FW-SHARED-WORD (w263) in the engine. Its guard reads the v0-feats side cache only where the tagger agrees with the live parse; a second verb must share VerbForm and Tense with the first. The scope is every shared-word pair, per ef3560d. Inside a w141 frame, w141's size rule still decides. The calibration has three static both-on rows: 2 Ne 15:14 (w263), Mormon 9:32 and Alma 55:19 (w240). Published and pregold reach: 14 verses, none frozen, no review hold lifted. Lensed whole, with two planted faults; both lenses caught both.

**Pass both (14):** 1 Ne 17:20, Jarom 1:11, Mosiah 19:11, Mosiah 27:18, Alma 9:33, Alma 13:13, Alma 55:21, Alma 62:27, Hel 13:27, 3 Ne 9:11, 3 Ne 16:14, 3 Ne 24:3, Ether 4:6, Ether 9:34. Each joined pair shares a word written once, and each phrase is six words or fewer.
- Alma 13:13 is the closest call. The purpose clause keeps its own line because the joined line would sit at the bound; the w285 join is weighed by length, and that is the weighing.
- Alma 62:27's joined line is 26 words, 32 syllables with its frame-marker not counted. The engine counts "Now it came to pass" as a frame-marker (_FRAME_LEAD, live since the a73 ship). That is carried into FW-SIZE-FRAMECOUNT as atu-method's clearance (the same construction with only the connective changed) and sent to the wiki for audit. Even counting "Now", it is 33 syllables, within the bound.

**Engine only:** Mosiah 18:10 (pinned, a100), 3 Ne 12:40 (held), Alma 1:5 and 2 Ne 15:14 (pinned), Alma 55:19 (w240 already joins it). **Newly in engine review (w102 (2)):** Alma 50:32 and Hel 13:13, stored at their published lines and entering the m204 release campaign.

**Outside this release:** the atomicity lens notes that 1 Ne 17:20 splits a *better … than* complement below the bound (*that they had died / before they came out of Jerusalem than to have suffered*), in both the old and released layouts. This release doesn't cause it. Ledger THAN_COMPLEMENT_CUT_BELOW_BOUND.

**Go:** after the regeneration ships, rebased with the composition or reach-match check, reach exactly these 14.

## 129. Regeneration of v4-assembled (LEVER2_INPUT_BREAKS_STALE) and the m204 release, lens on the dry runs, 2026-12-17

The lens covered 406 movers in 12 packets: packet 0 holds the regeneration's 12 movers, packets 1-11 the review holds the release would lift. Each mover was read whole by both lenses, with a planted fault in every packet. Every planted fault was caught by its lens, and no verdict is missing.

**Regeneration (packet 0), pass both (3):** 1 Ne 17:45, 3 Ne 19:29, Moroni 8:8. **Rejected (9), keep their committed lines:** Mosiah 24:23, Mosiah 27:22, Ether 13:12, Ether 15:10, Ether 15:19, Alma 1:33, Alma 46:28, 3 Ne 5:3, Alma 8:17. Alma 8:10 stays held (READER_VERDICT_NOT_READ_BY_ENGINE). 2 Ne 33:13 and Ether 4:10 move to the hold file the release never lifts.

**Release (packets 1-11), pass both (87):** p1 Mosiah 9:2, 2 Ne 27:27, 2 Ne 18:4, 1 Ne 21:5. p2 Alma 20:18, Mosiah 14:2, Mosiah 28:6, Alma 30:41. p3 Alma 46:27, Hel 10:14, Hel 7:21, Hel 5:9, Alma 44:15, Alma 31:38, Alma 52:20, Alma 52:27, Alma 42:30. p4 3 Ne 1:19, Mormon 2:27, Hel 11:31, 3 Ne 18:12, Hel 14:10, Mormon 3:15, 3 Ne 18:32, Hel 15:17, 3 Ne 27:32, 3 Ne 27:33, Mormon 4:11, 3 Ne 14:1, Hel 12:4. p5 Moroni 7:37, Moroni 8:26, Moroni 7:35, W of M 1:11, Moroni 7:32, Ether 7:5, Mormon 7:9, Ether 11:21, 2 Ne 32:8, Mosiah 15:6. p6 Alma 40:14, Alma 25:17, Alma 53:16, Alma 44:11, Alma 19:31, Alma 56:43, Alma 46:36, Alma 49:5, Alma 51:14, Alma 35:15. p7 3 Ne 12:40, Alma 17:11, Alma 28:6, Hel 9:10, Alma 62:41, Ether 13:18, Hel 4:13, Hel 12:17, 3 Ne 2:18, Hel 15:13. p8 Alma 49:8, Ether 14:16, Alma 33:1, Moroni 7:34, 1 Ne 17:9, 1 Ne 13:27, Alma 30:18, 1 Ne 11:8, Alma 33:7, Alma 43:48. p9 2 Ne 9:7, Mosiah 10:18, Alma 25:9, 2 Ne 20:19, Mosiah 1:3, Alma 37:24, Mosiah 26:28, Mosiah 27:24. p10 Hel 13:19, 3 Ne 3:8, 3 Ne 12:34, Mormon 9:26, Alma 43:44, 3 Ne 1:8, Alma 44:8, 3 Ne 16:16, Alma 45:14. p11 none.
- Mosiah 9:2 clears because it matches the w320 (b) anchor (Mosiah 17:4). 2 Ne 27:27 clears as w294 (b)'s resumption layout. Both clears rest on a reading of canon.
- Hel 12:4 keeps a long line under m140. The break it replaces separated *are* from its fronted complement, which canon bars.

**Rejected (316) stay held.** The engine classes they show are in the ledger as M204_RELEASE_LENS_REJECTS, a rough keyword grouping waiting to be triaged against classes already owed. Some rejects fault a line the held version already has (p1: 2 Ne 28:23, Jacob 1:19). Keeping the hold changes nothing there; the fault goes to the ledger with the rest.

**Go:**
1. The regeneration ships without --release-holds, from its own dry run with patch B folded in. Its reach must be exactly the three passing movers.
2. Then the release ships as one ship, because every batch has now cleared. The 87 holds are lifted by name only, with a reach-match check against this list on the main after the regeneration.
3. Then sec. 128 and the lever 2 batch, each as its own ship.

The verdicts, keys and tally are in the private review folder.

## 130. The m207 bundle (release 87 + SEAM_FW_SHARED_WORD + 15 lever 2 records), dry run on readers-bofm b79bbd2, 2026-12-18

The first bundle under m207 (1). Built in readers-bofm's wt-bundle, off the live regeneration (b79bbd2).

**Steps passed (readers-bofm reports, logs in the private review folder):**
- The zero-mover control: the gated regeneration of b79bbd2 equals the committed v4-assembled (0 of 6,604 verses differ).
- FW_SHARED_WORD's calibrations pass, holds +2 exactly (Alma 50:32, Hel 13:13, sec. 128).
- The release patch applies; 3 Ne 3:8's calibration is converted to the seam form, and its knock-out fails as it should.
- All 15 lever 2 records are in, changing exactly their fields; udtools on the final cache: Alma 11,662 to 11,658, Helaman 2,887 to 2,886, no sentence worse.
- The regeneration inside the bundle moves only Hel 6:21 and 3 Ne 4:6 in v4 (both lever 2 verses).
- 0 of 67 calibrations fail.
- Attribution: 100 movers in v5 = 86 of the 87 at their lensed lines + the 14 FW verses at theirs; frozen 0; unlisted 0; lever 2 movers in v5: 0, so there is nothing for the lens.

**Rulings made on the way (atu-method):**
- **Alma 27:27:** add the companion record moving the sentence-final period to the root (UD convention; the comma-projective class of Alma 43:23 and Hel 4:9; probed line-neutral). Alma sentence 1075 back at 7 udtools errors.
- **3 Ne 3:25, 3 Ne 4:6, 3 Ne 4:23:** the a104 records stand. Each is a noun's that-clause content across an oblique (*prayers unto the Lord their God, / that he would deliver them*); that non-projectivity is legitimate.
- **Hel 6:21:** restated by name in W285's noun-governor exclusion, as Alma 8:10 and 58:10 (FW-THAT-CONTENT); no line moves.
- **Alma 9:25:** held at its published lines by name, exit FRAME_KIND_NOUN_CONTENT_FRONTED (owed, reach_verses 3). The corrected parse makes the fronted *that* clause the content of *cause*, and the engine's frame test reads only verb-attached frames, so the fronted *And now for this cause, that ye may not be destroyed,* would lose its line. The records stay. frame_kind's purpose anchor is re-anchored on Mosiah 17:9 with a knock-out. 2 Ne 10:15 and Hel 12:22 did not move and are not held.
- **3 Ne 12:40:** FW-SHARED-WORD joins *will sue thee at the law and take away thy coat* (one helping verb written once; 5 and 4 words; an *if* clause is not one of w141's frames). The release's three-line version was lensed in an engine without FW. The verse keeps its live lines and counts as an FW verse; its hold lifts with no line change. The hold had masked FW's reach at ce4b624, and the bundle's attribution caught the interaction.

**Go:** the real publish. Its reach must be exactly the 86 release verses at their lensed lines, 3 Ne 12:40 unchanged, and the 14 FW verses at their lensed lines.

**Live 2026-12-18:** inputs 024d7e9, publish 6581506, sw v578. atu-method checked every verse against the lensed lines on bomreader.com: the 14 FW verses, the 86 release verses, and 3 Ne 12:40 at its held lines. All 101 match. The validator baseline went from 813 to 814 (polysyndetic chain at 3 Ne 18:32, Alma 44:15 and Hel 7:21; rule_17 at Alma 44:15; all on lensed lines) and was re-set under a99 on atu-method's read.

## 131. The m204 releases checked against earlier verdicts, 2026-12-18 (nothing published by this record)

**Why:** the owed-register probes found 2 Ne 12:5 live with a join that sec. 15 had turned down. atu-nlp-wiki asked for the whole class.

**Against this record (secs. 1-103), all 333 verses released in waves 1-4:** three are live at a layout an earlier gate turned down. All three go back to their earlier lines in the next bundle (readers-bofm has confirmed and queued them):
- 2 Ne 12:5 (sec. 15): *come ye / and let us walk in the light of the Lord*.
- 2 Ne 6:9 (sec. 56): *they should scourge him and crucify him, / according to the words of the angel*. The live cut goes against {FW-WT-SHAREDAUX}.
- Alma 56:44 (sec. 45): one line. The live cut takes *my sons* off its clause ({FW-ADDRESS}).

Read and not errors: Ether 3:14 (w177 (a), Stan, released the line the earlier gates had held); 2 Ne 20:14 and Mosiah 14:7 (within the 15 words of {FW-KEEP-JD}).

**Against the m204 packets themselves:** 71 layouts that a lens rejected in one m204 pass are live, because a later pass cleared them (2 of them in frozen chapters). In one, both lenses had rejected. The later packets did not show the earlier verdicts.

**The larger fault (atu-method's):** all 72 m204 packets, secs. 104 to 129, showed the edition's punctuation. {FW-PUNCT}'s reader clause (m95) says a verdict reached on punctuated text "stands only where a stripped rerun agrees", and sec. 60 had said packets would be stripped from then on. No stripped rerun was made, so the m204 releases (waves 1-4 and the 87 of sec. 129) rest on verdicts that do not yet stand.

**What follows:**
1. The 68 public conflicting layouts that have a different earlier layout are rerun blind on stripped text, by both lenses, with planted faults. The result decides them.
2. Their rejection rate decides how the rest of the releases are rerun. Until then the lines stay as they are; nothing is pulled on suspicion.
3. `lens_packet.py` builds packets on stripped text and refuses one that shows a mark. `gate_history.py` adds earlier verdicts to a packet and refuses one that leaves any out.

## 132. The stripped rerun: the 68 conflicting layouts, and the draw for the rest, 2026-12-18 (nothing published by this record)

**What was read.** Two packets, 68 layouts and four planted faults, both lenses on each, bare words. Checked again by the rebuilt tool: all 68 show the words of the verse, and the judged layout is the live one in all 68.

**Limit of these two packets.** They told the reader which layout to judge (B) and which was for comparison (A). They did not say that B was live, but a reader could guess it. The packets below do not have this fault.

**Planted faults:** 4 of 4 caught by the lens meant to catch them.

**Three counts, kept apart:**

| | Layouts |
|---|---|
| Both lenses clear the live layout | 31 |
| A lens rejects it: the rerun disagrees with the m204 release | 37 |
| ... of these, wrong after adjudication: the fault is new in the live layout | 22 |
| ... of these, the earlier lines share the fault or have a worse one: nothing moves | 15 |

A disagreement shows that the verdict was unstable, not which verdict was right. atu-method adjudicated by one test: does the rejected fault stand in the live layout and not in the earlier one?

**Back to their earlier lines (22; WITHDRAWN the same day, see sec. 133).** They travel in one list with whatever the rest of the rerun rejects, so they ship together:
- **Joined too far (14):** 3 Ne 16:16, Alma 28:6, Mormon 9:26, Mosiah 27:33, Hel 4:13, Moroni 7:34, Alma 17:11, 3 Ne 12:34, Mosiah 27:9, Mosiah 20:12, Alma 43:44, Ether 14:16, Alma 25:9, Alma 37:24.
- **Cut too far (8):** Hel 10:14, 1 Ne 13:27, 3 Ne 19:29, Hel 15:17, 2 Ne 15:8, 3 Ne 1:8, Hel 5:9, Ether 11:21. (3 Ne 1:8 was rejected by both lenses.)
- Low confidence in the reader's own words: Alma 37:24, 3 Ne 1:8. In doubt the earlier lines stand.

**Nothing moves (15):** listed in the ledger under M204_RELEASE_LENS_REJECTS. Both layouts are faulty, so the engine owes a third.

**The size of the rest.** 577 public verses have different lines on the site than before m204 began (c7cd5c7^). None of the live layouts outside the 68 had been shown to a lens on bare text. Less the 68, the three of sec. 131 that go back, and Ether 3:14 (ruled, w177), **505 layouts** are left. 19 more are in frozen or unscored gold chapters and stay out.

**The draw.** The 505 were shuffled with seed 20261218 (sorted list, sha256 19f6f9b70bf95fe0). The first 100 are the random sample; the other 405 are the remainder, in 12 packets. The pool and the split are mechanical, but the results of the 68 had already been read when the draw was made. The sample's verdicts count toward the full rerun, so nothing is read twice.

**How the 505 are read.** `lens_packet.py`, rebuilt on CodAM's findings: one entry point; the same checks on a packet read back as on a fresh one; two layouts in random order, both judged, with nothing that says which is live; earlier gate passages listed apart and settled only after the verdicts are in. The 68's rejection rate overstates the rate elsewhere, because they were picked for their conflicts; the sample gives the rate. It sets the urgency of the remainder, not whether it is read.

## 133. The random 100, and corrections to sec. 132, 2026-12-18 (nothing published by this record)

**The random 100** (three packets, six blind readers, both layouts judged; all six planted faults caught by the lens meant to catch them):

| | Layouts |
|---|---|
| The live layout clears both lenses | 73 |
| A lens rejects it: the rerun disagrees with the m204 release | 27 |
| ... of these, the earlier layout clears both lenses | 7 |
| ... of these, the earlier layout is rejected too | 20 |

The earlier layout was rejected in 86 of the 100, so going back is seldom the repair. In 66 the live layout clears and the earlier one does not.

**The 7 whose earlier lines clear:** Alma 28:14, Jacob 1:6, Mormon 9:2, Alma 20:18, Ether 8:4, Mosiah 27:28, 3 Ne 23:14.
**The 20 that need a third layout:** Mosiah 29:15, Hel 16:18, Mormon 9:13, 3 Ne 24:17, Jacob 5:63, Alma 33:21, 2 Ne 3:12, 3 Ne 16:14, Moroni 7:32, Alma 5:56, Moroni 7:2, 2 Ne 17:3, Alma 50:38, 3 Ne 19:23, Jacob 2:10, Jacob 1:4, Ether 2:16, Ether 3:19, Ether 14:1, Alma 5:44. Most fail on a line that both layouts share.

**Correction to sec. 132 (atu-nlp-wiki, the same day).** Its test asked only whether the rejected fault was new in the live layout. It did not judge the earlier layout, and at least two of its 22 would go back to a fault: 3 Ne 19:29 (a 30-word line with clause seams inside) and Hel 5:9 (*nor means / whereby man can be saved*). **The list of 22 is withdrawn.** The 37 contested layouts are read again blind, both layouts judged, by two new readers. Then:
- live rejected, earlier clear: it goes back;
- both rejected: it waits for a third layout, with the live lines standing meanwhile;
- Ether 11:21, if it goes back, returns to a 28-word line. That is allowed: the long line replaces a break canon bars (m140).

**Standing of the first 68.** They were read on bare words by readers who knew which layout was being judged. They count as stripped, not as blind.

**Who judges.** atu-method adjudicated reruns of its own verdicts. CodAM checks the adjudications before any list goes to readers-bofm (w353).

**Owner and date for the third layouts:** atu-method, 2026-12-23, as engine classes and not one by one.

**The tool.** lens_packet.py was rebuilt once more on CodAM's second review: one word stream per verse with the two sets of line ends over it, so the layouts can differ in nothing else; each lens file carries the hash of the packet it answers; the live layout is checked against the edition at the named revision; a receipt must be whole. The sample's three packets were brought into the new form and checked: the text the readers saw is byte-identical, and the layouts differ only in line ends in all 106 items.

## 134. How steady the lenses are; the 37 contested layouts read again; w299; a release that undid a ruling, 2026-12-18 (nothing published by this record)

**1. How steady the lenses are** (asked for by atu-nlp-wiki, design with CodAM). The 27 layouts the random 100 rejected, and 27 of the 73 it cleared (drawn by seed 20261219), were mixed without labels and read by four fresh readers. They knew neither the earlier verdicts nor the proportions. All four planted faults were caught.

| First reading | Layouts | Second reading agrees | Second reading differs |
|---|---|---|---|
| Rejected | 27 | 23, each by the same lens on the same line | 4: 2 Ne 17:3, Alma 5:44, Alma 5:56, Moroni 7:2 |
| Cleared | 27 | 26 | 1: Hel 13:24 |

The five differences, settled against the rules:
- **Three first rejections were not warranted.** Moroni 7:2: the break asked for falls inside a cleft ({FW-BAR-CLEFT}). 2 Ne 17:3: *thou and Shearjashub thy son* is the subject, not an aside, so there is no resumption seam. Alma 5:44: joined, the line is 37 syllables, and past the bound a clause-final relative may take its line (w87 (b), w102 (1)).
- **One rests on weights alone.** Alma 5:56 stands at exactly 35 syllables. Nothing moves.
- **One clear was a miss.** Hel 13:24 carries a trailing *because of* phrase in a 24-syllable line (w306 (a), ruled and not built).

So about 1 rejection in 8 was wrong (3 of 27, 4 with the weighed one), and about 1 clear in 27. Weighted to the 100: about 3 wrong rejections and about 3 missed faults. **What this does not show:** the readers are one model on one brief, so agreement between them is steadiness, not proof. The planted faults and Codex's check are the outside tests.

**Rule for the 405 that follow:** one reading each. Nothing moves, and no third layout is built, on a single rejection: every rejected live layout is read again by fresh readers first. Done by 2026-12-21 as before.

**2. The 37 contested layouts** (sec. 132's withdrawn 22, and its 15), read blind with both layouts judged; both planted faults caught. One decision per fault is in the private packet folder, with the rule, the reason and the revisions.

| | Layouts | Verses |
|---|---|---|
| The live layout clears and stays | 7 | Alma 31:35, Alma 37:24, Alma 44:8, 2 Ne 25:27, Moroni 8:8, Mosiah 26:28, Hel 5:9 |
| The earlier layout clears and comes back, once CodAM has checked the decisions | 11 | 2 Ne 15:8, Mosiah 27:9, Mormon 9:26, Alma 28:6, Moroni 7:34, Ether 14:16, Alma 25:9, Hel 4:13, Mosiah 20:12, Alma 17:11, 3 Ne 16:16 |
| A third layout is needed, and is with the lenses | 17 | Hel 10:14, Ether 11:21, Alma 40:14, 2 Ne 27:27, Mosiah 9:2, Alma 56:43, 3 Ne 19:29, Mormon 2:27, 3 Ne 1:8, Alma 43:44, Hel 15:17, 1 Ne 17:9, Mosiah 27:33, 1 Ne 13:27, Hel 12:4, 3 Ne 12:34, Hel 7:21 |
| The live line stays as a weighed case | 2 | Mormon 4:11 (joined it is 36 syllables); Alma 33:1 (the lenses pull opposite ways on weights, w243 (a) against scope) |

- **Moroni 7:34 does not wait for anyone.** w295, Stan's ruling, names it: *and have faith in me, / that ye may be saved.* It goes in the next bundle.
- **Alma 44:8 and a98's count** (the wiki's question): the engine leaves out *And now it came to pass* and counts *that* (readers-bofm seam_sim.py, `_w17x_words`; {FW-SIZE-FRAMECOUNT}). The joined line is 10 words, inside a98's 15, so the live line follows the ruling.
- **Hel 10:14:** the sentence is 14 words, so a98 keeps it whole. Neither w329 (a)'s break nor the earlier break is the ruled layout.
- The random 100's seven go-backs (sec. 133) held on the second reading: rejected again on the same line, with the earlier lines clear both times.

**3. w299, the *lest* clause.** Both lenses, four planted faults caught. **Go:** 1 Ne 18:10, Hel 9:5 and Alma 58:9 whole; 1 Ne 20:5, Alma 50:28 and Alma 36:11 with only the *lest* seam joined (Alma 36:11 also joins *that I fell to the earth*, 25 syllables). The other faults in those last three stand in the published lines too, and their repairs are in the third-layout packet. **Hel 4:20 keeps its published lines:** the whole verse is 39 syllables, so something must break. w299 keeps *fear* with *lest*, the frame rules keep *because of the greatness ...* with its clause (w98 (2), w103 (d)), and which gives way is asked of the wiki.

**4. A release undid a ruling, and why.** Moroni 7:34 had been held since 2026-12-12 with its reason written down: w295, "exit: an engine test that tells a whole-list purpose clause from a pair's". That test was never built. The 87-verse release (readers-bofm 024d7e9) lifted the hold by name, because both lenses had passed the joined line, and no step read the reason. w295's other two verses, 2 Ne 23:2 and Jacob 5:27, still have their holds and their lines.
- Since the m204 releases began, 438 holds have been lifted. Most gave only a general reason. **About 30 named a ruling, a defect or an exit:** among them the purpose joins past 17 words (1 Ne 20:7, 3 Ne 18:31, Alma 17:11), the a/an joins whose note says a lens prefers the published break (2 Ne 29:2, 2 Ne 5:24, Alma 15:15, Alma 19:16, Alma 24:16, Alma 53:4, Alma 7:6, Alma 28:6), the unruled single-remnant cases (3 Ne 19:23, 3 Ne 19:28, 3 Ne 19:29), 2 Ne 33:11 and Ether 13:15. Each is in this rerun or the 405, and its hold's reason is read when its verdict is decided.
- **Required of readers-bofm's release step from now on:** a hold whose reason names a ruling or an exit is lifted only with a written statement of how the exit was met. A lens pass is not one. The step refuses otherwise, with a planted case that proves it.
- **Why the engine joined it:** the parser hangs a trailing purpose clause on the nearest verb. All three verses w295 names hang theirs on the last verb of the list, and a31's test reads that as "belongs to the last member". Of 52 such clauses after three or more members, 45 hang on the last one. The parse cannot answer the question a31 asks. Filed as PURPOSE_AFTER_LIST_HUNG_ON_LAST. Two other verses in the class changed in the releases: Ether 4:1 (now joined; it is in the 405) and 1 Ne 19:5 (now broken).

**5. The tool** (CodAM's third review). `reconcile` works the tally out again from the lens files and compares the whole of it, so an erased or invented rejection is caught. A rule, a note or a reason must be real text, not padding or null. A receipt must name commits that exist. A rejection must name a line of its own layout, and the tally says whether the other layout has the same line. Each fault in a live layout needs a written decision, and "go back" is refused if a lens rejects the earlier lines. Gate passages written after a packet was made get a row to settle.

**Owner and dates:** atu-method. The 405, 2026-12-21. Third layouts, 2026-12-23.

## 135. The 405 read and reread; 129 verses accepted for the next bundle; what the engine misses, 2026-12-18 (nothing published by this record)

**1. The 405, one blind reading each by both lenses:** 117 live layouts rejected, 288 cleared. Every rejection was then read again by fresh readers, with 60 of the clears mixed in without labels (seeded draws).

| First reading | Layouts | Second reading agrees | Second reading differs |
|---|---|---|---|
| Rejected | 117 | 100 on the same line, 5 on another line | 12 cleared |
| Cleared, drawn by seed | 60 | 53 | 7 rejected |

- **The clears are less steady than sec. 134 said** (7 of 60 here, 1 of 27 there). Settled against the rules, 3 of the 7 were real misses (Alma 20:12, Alma 22:18, Mosiah 18:7) and 4 are weighed seams that stay (2 Ne 27:8, 2 Ne 7:5, 3 Ne 12:19, 4 Ne 1:19). So about 1 clear in 20 hides a real miss, from a small sample.
- **The 228 clears nobody reread** stay live, as provisional. At that rate about 11 of them hold a real miss. Building the rule behind each confirmed miss finds them; more rereading would not find them all.
- **The rule from here on** (replaces sec. 134's): a first reading is enough for a provisional clear. Every rejection is read again by fresh readers. Clears get a seeded sample, and a separate check against the rulings and the earlier hold reasons that name the verse. A real miss opens its rule's class.
- **Causes** (w354), by verse, first reading: ruling misapplied 83, weighed 16, lens error 6, not settled 6, two rulings opposed 5, no ruling 1. None is evidence against a ruling.
- **CodAM's blind 16.** Its answers were frozen before the key was opened. Raw agreement with the first reading: 9 to 10 of 16. After a second look and a ruling check on both sides: 13 to 14. One difference was a six-word phrase counted as seven.

**2. Where the verses stand.** Each accepted layout cleared both lenses whole and was accepted by CodAM.

| | Verses |
|---|---|
| Go back to their earlier lines | 30 |
| Take a new layout | 99 |

The line files are in the private review folder, with the words checked against the live text. They ship as one bundle on Stan's yes.

**3. What the engine misses.** The confirmed faults, by the rule that was not applied. A verse can be in two rows. This is the triage M204_RELEASE_LENS_REJECTS waited for.

| The engine ... | Rule | Verses |
|---|---|---|
| leaves a trailing speech tag on its own line | a34 | 1 Ne 19:13, 2 Ne 3:12, 3 Ne 16:14, 3 Ne 24:17, Hel 15:17, Jacob 2:24 |
| keeps a *because of* phrase joined past about 20 syllables | w306 (a) | 4 Ne 1:28, 3 Ne 1:14, Alma 7:26, Alma 22:3, Alma 25:5, Alma 32:4, Alma 38:3, Ether 14:1, Hel 13:24 |
| keeps an *according to* phrase joined past that length | w296 (a) | Alma 5:2, Alma 5:47, Mosiah 29:15 |
| folds in a describing relative | w47, {FW-REL-W47} | 1 Ne 16:37, 2 Ne 9:10, 3 Ne 28:6, Alma 20:4, Alma 32:4, Alma 43:44, Alma 50:28, Alma 52:24, Ether 3:19, Ether 7:2, Ether 8:4, Ether 14:16 |
| cuts an identifying relative from its noun | w87 (b), {FW-BAR-REL} | 3 Ne 23:14, 3 Ne 28:6, Alma 20:12, Alma 40:9, Alma 63:17, Jacob 1:6, Mormon 5:20 |
| passes over a clause-final relative past the bound | w87 (b), w102 (1) | 3 Ne 28:31, Alma 42:1, Alma 50:38, Hel 7:16 |
| does not break where a sentence resumes after a set-in clause | w294 (b) | 1 Ne 15:25, 2 Ne 27:27, 3 Ne 3:19, 3 Ne 24:10, Alma 36:11, Mosiah 9:2 |
| folds in a participle clause | w60, w86 | 3 Ne 7:12, 3 Ne 20:25, Alma 16:5, Alma 25:5, Hel 1:27, Moroni 7:22, Mosiah 19:26, Mosiah 20:12, Mosiah 27:9, Mosiah 27:33, Mosiah 28:20 |
| cuts a *lest* clause from a verb or noun of fear | w299 | 1 Ne 20:5, Alma 36:11, Alma 50:28, Mosiah 9:11 |
| cuts an *as if* or *even as* phrase from its clause | w172, w173, w149 | Alma 18:43, Alma 22:18, Alma 26:35, Alma 62:41, Ether 2:16, Mormon 8:26 |
| cuts a *to* phrase of purpose from its verb | w259 | 3 Ne 6:28, Alma 20:18, Jacob 3:11, Mosiah 27:33 |
| cuts a clause out of the frame it completes | {FW-KEEP-JD} | 1 Ne 17:20, 3 Ne 4:28, Ether 2:15 |
| joins a clause that renames its noun | w93, w120 | Alma 20:12, Alma 43:29, Alma 56:11, Hel 9:2 |
| joins a *for* clause | m119 | 2 Ne 30:1, 2 Ne 33:11, 3 Ne 12:34, Mormon 9:26 |
| keeps a long list on one line | w265 | 2 Ne 14:5, Alma 1:32, Alma 51:26, Hel 12:4, Jacob 1:4, Mosiah 18:7 |
| splits a short pair, or verbs that share one helper | {FW-WT-PAIR}, {FW-SHARED-WORD} | 1 Ne 13:27, 1 Ne 22:31, Alma 22:18, Alma 43:29, Ether 15:8, Hel 13:27 |
| splits an appended member with no dependent on one side | w328 (a) | 3 Ne 19:23, Moroni 8:22 |

New ledger classes: TRAILING_SPEECH_TAG_ALONE and LENGTH_RULES_NOT_REAPPLIED (a repair changes a line's length, so the length rules have to run again until nothing changes; CodAM's design). Held for Stan's answers: SET_IN_SPEECH_TAG (w355) and PHRASE_BETWEEN_SUBJECT_AND_VERB (w359). The other rows are work for the classes that already carry those rulings; readers-bofm names the class when it builds.

**4. Verses that stay, and corrections.**
- **Live lines that win:** 4 Ne 1:35, Alma 57:14, 3 Ne 9:5 (w328 (a)), Alma 45:21 (w98 (2)), Hel 11:9, Ether 11:21, 2 Ne 18:9, 2 Ne 1:6, Ether 12:4. Also Mosiah 26:35, Alma 12:35, 3 Ne 14:24 and 3 Ne 27:6: w283 (b) keeps the pair rule for *who* and *which* off *whosoever* and *whoso*, so those four rejections were wrong.
- **Held for the wiki or for Stan, published lines stay:** 2 Ne 9:24 and 1 Ne 19:14 (w356), 3 Ne 19:28 and 3 Ne 19:29 (w357), Hel 10:14 (w355), 2 Ne 2:17 (w359), 1 Ne 22:5, Alma 40:20, Alma 63:1 (w360), and, until the wiki's audit of w358 passes, Alma 13:13 and 1 Ne 17:9.
- **Stay as published:** Hel 4:20 (w299 acts only below the bound), Hel 8:18, Alma 43:53 (in review), Hel 7:21, Mosiah 25:6 (in review; both lenses cleared the live line on its third reading). 2 Ne 23:5 stays too: its *yea* phrase renames *They*, and every layout tried was rejected.
- **Corrects sec. 134 on Hel 10:14.** It said a98 "keeps it whole". a98 measures the line that holds the seam; it does not by itself take a speech tag out of the sentence. w254 and a98 disagree there, and w355 asks Stan.
- **Corrects this rerun on Mosiah 27:28.** Its go-back rested on w60, which asks for a verb of motion in the main clause. The joined line that is live stays (w103 (d), w334).
- **Jacob 1:8** waits for a parse repair (*provoke* hangs on *persuade*; it belongs to *rebel*).

**5. The final packet.**
Fourteen drafts went to both lenses, then four verses again after changes. All four planted faults were caught.
- **Clear, and accepted by CodAM (11):** Alma 25:5, Hel 14:19, 2 Ne 2:10, Alma 26:35, Alma 52:31, Alma 40:14, Mosiah 28:20, Mosiah 18:7, Hel 13:24, Alma 22:18, 2 Ne 3:12. 3 Ne 12:34 was cleared earlier, and CodAM lifted its hold.
- **Alma 32:12 stays live, in review.** Every layout fails one lens: a cut inside the cleft breaks {FW-BAR-CLEFT}, and whole it is 40 syllables. Its two joined purpose clauses (w83) are a sure fault, left to the engine's list.
- **2 Ne 32:8 stays live.** Sec. 126 held the break before *which teacheth a man to pray* as a doubt. Asked directly, both fresh readers took the clause as describing *the Spirit*. CodAM does not object.

**6. The tool** (`lens_packet.py`).
- The packets now print each line's words and syllables, counted by the engine's own functions. Several close calls had rested on hand counts.
- **New step, `outgoing`** (CodAM's rule): before lines go to readers-bofm, each layout must be one both lenses judged and cleared, with the live words, and may hold no line any reader rejected for that verse unless the file says why it stands. CodAM's test of the first version found it trusted a changed packet, a missing lens file and a verdict changed since the tally; it now goes through the same checks as every other step, with those cases planted. All 129 verses pass. Eight lines needed an answer and have one; none of the 229 rejections in six old folders is on an outgoing line. A later fix: the step first let the list name folders to pass over, which could hide a current verdict (CodAM); nothing can be passed over now. CodAM's blind answers are a whole packet in the search, and the five folders in an older form are kept outside it.
- Every packet's earlier gate passages and every fault in a live layout now has a written decision, and `reconcile` passes on all 32 packets.
- readers-bofm's release step refuses a hold whose reason names a ruling or an exit without a written statement of how it was met (5035507; its calibration refuses Moroni 7:34's old release, run here).

**Owner and dates:** readers-bofm ships the bundle on Stan's yes and builds the classes; atu-method gates.

## 136. 1 Ne 17:9 accepted, Alma 13:13 back for one reading; the parse test set begins, 2026-12-18 (nothing published by this record)

**1. w358's two verses.** The ruling passed its fourth audit (atu-nlp-wiki cbfbe4b). Both verses went to both lenses on bare words, blind to it, with two planted faults. Both faults were caught.
- **1 Ne 17:9: accepted.** *Lord, whither shall I go that I may find ore to molten, / that I may make tools ...* Both lenses cleared it and CodAM accepts it. The atomicity lens rejected the live break after *shall I go*: the joined line is 12 words, and nothing marks the seam ({FW-REASON}). It follows the 129 verses of sec. 135.
- **Alma 13:13: not released yet.** Each lens rejected a different layout. Over-merge rejected the live one, which joins two verbs that each have their own object (m107). Atomicity rejected the ruled one under w263, which keeps two short verbs under one *should* on a line. The canon the lens read did not say that w295 names this verse. The wiki and CodAM both hold that w295 outweighs w263's lean here, for this verse only. {FW-SHARED-WORD} now says so, and the verse goes back to both lenses in the next packet, by 2026-12-23. That reading tests whether the layout follows the rule as now written; it is not a second blind opinion and does not count in the agreement figures. The published lines stay until then.
- **2 Ne 20:19: no change.** The wiki asked whether its break rests on purpose or result. Both readers of sec. 132 took the clause as result (*few, so that a child may*) and cleared the break.

**2. Nothing released was missed by the reread.** Every verse whose breaks changed on the site since m204 began, frozen chapters and the verses settled by name aside, is in a packet read on bare words. The other verses that differ moved only a dash.

**3. `outgoing` can no longer pass anything over** (CodAM's last objection, accepted at dd7889d). All 129 verses pass again.

**4. The parse test set** (design: atu-nlp-wiki `admin/parse-eval-design.md`; due 2026-12-24).
- **Sample:** 250 random sentences, 75 working and 175 sealed, plus 40 each for the two rare labels, found by words in the text. Drawn from 7,592 sentences of the live parse at readers-bofm 9c2cefc. The seed was committed first (3de0ab3). `sample.jsonl` sha256 42b3f95f24a781d94c75103096b1c6183294f39ae52f0e9e43c353570181ecef.
- **Convention sheet: version 1.0.** The wiki passed it with changes, all in. Readers get a copy without the grounds, which would tell them what the parse does.
- **Scorer: accepted by CodAM at 58d4333**, after three rounds and nine faults, each repaired and planted (impossible attachments accepted, results that changed with the order of answers or readers, false agreement, a missing sentence counted as scored, a change between two accepted labels shown as a loss, and others).
- **The Claude half is marked:** all 330 sentences, 1,704 clauses, by three separate sessions, with no fault in form. Two control readings are in: 40 sentences from scratch and 30 with their punctuation.
- **What the controls show, and what they do not.** Both found the same clause heads as the main reading, 203 of 203 and 148 of 148, and 197 and 143 of their first answers were the same. The session records show that each reader opened only its own files, and a planted difference lowers the figure, so the match is real. It is one model agreeing with itself. It says nothing about a blind spot all Claude readers share, so the from-scratch audit that the design calls its only check on missed clauses is weak when Claude does it. The Codex reader carries that check.
- **Sheet 1.1 is fixed,** before any Codex mark exists. It adds entries 28 to 44, which atu-nlp-wiki passed with five changes, all in. Only the third reader uses it; the main and audit readers of both families use 1.0, so that a difference shows a miss and not a change of rule. The report counts the cases those entries settled, and gives the cases on entry 39 (*regard him as a friend*) apart, since the treebanks label that clause another way. A case where both main readers agreed against an entry of 1.1 is not caught, and the report says so.
- **A second audit reader:** the wiki agreed to add one from Codex, in a fresh session, with sheet 1.0. A clause that either audit reader marks and neither main reader does goes to the third reader as a case like any other, and the totals count those cases apart. `parse_eval.py` does this now (`--audit`, planted); `agree` compares any two readers on the sentences both hold. CodAM accepted it at cfe7459 (sec. 137).
- **Waiting:** the Codex main and audit readers, which CodAM starts only on Stan's word. Then the third reader.
- **Lever 2 waits for the baseline:** readers-bofm holds folds into the parse until then.

## 137. Alma 13:13 cleared; what a purpose clause after a list serves, by two blind readers; the retest guard, 2026-12-18 (nothing published by this record)

**1. Alma 13:13: accepted.** *And now, my brethren, I would that ye should humble yourselves before God, / and bring forth fruit meet for repentance, that ye may also enter into that rest.* Both lenses clear these lines and reject the live ones, in a packet with two planted faults, both caught. {FW-SHARED-WORD} now names this verse, and both readers said so: this shows that the lines follow w295 and w358 (2). It is not a blind opinion and does not count in the agreement figures. The atomicity lens would have cleared the live break on the class rules alone. The lines go out after the 129 and 1 Ne 17:9.

**2. PURPOSE_AFTER_LIST_HUNG_ON_LAST: the clauses read.** w295 and a31 ask whether a purpose clause after three or more members belongs to the whole list or to the last one. The parse hangs it on the last in 45 of 52 cases, which is where a parser puts such a clause by default. Two blind readers (Claude Opus and Claude Sonnet) read all 52 on bare words, with 20 clauses after a pair and Mosiah 18:8 mixed in and nothing said about lines.
- **The check verses came out right:** both give the whole list for w295's three (2 Ne 23:2, Jacob 5:27, Moroni 7:34) and neither does for Mosiah 18:8.
- **They agree on 39 of 52** (kappa .59): whole list 16, last member 21, no list at that level 2. On the pairs they agree on 12 of 21 (kappa .33), so scope after a pair is close to a coin toss for them. No rule of ours asks it there.
- **The parse is no evidence for a31's question.** Of the 16 whole-list clauses both readers found, it hangs 12 on the last member, 2 on a middle one and 2 on the first.
- **The site holds up better.** Of the 16, 14 have their own line already. The other two are Moroni 7:34, which is in the ten-verse bundle, and **3 Ne 3:7** (*and become our brethren that ye may be like unto us--*), which goes to both lenses in the next packet. Of the 21 on the last member, 8 have their own line; joined, the shortest would be 18 words, and w285's join is weighed by length, so none is a fault by rule.
- **The 13 the two Claude readers split** stay as published.
- **Next:** after the parse test set's baseline, lever 2 moves the 14 agreed whole-list clauses to the first member. Until then a purpose clause after three or more members goes to review and is not joined by the engine.
- **A third reader, from the other family (CodAM, blind, all 52):** whole list at every one of the 16 the two Claude readers gave it, so the 14 parse moves are confirmed by both families. CodAM recognized one of the 16, and three more were named in this section before it read; the other 12 were new to it. It agrees with one Claude reader on 41 of 52 (kappa .68) and with the other on 36 (kappa .56), about as well as they agree with each other. All three give the last member at 15. Where the Claude readers split, CodAM settles nothing by itself, and those sites stay as published.
- **Stacked *that*-clauses (the wiki's addition, a21):** the engine uses the same parse test there. Ten purpose clauses follow two or more of them, and the parse hangs nine on the last. Two were among the 52. CodAM read the other seven: one, Alma 16:17, serves the whole stack, not surely, and it already has its own line. So the false test costs no line there today. Whether two make a list is the wiki's question.

**3. RETEST_GUARD_ON_COMMITS: built.** `5-machinery/scripts/retest_guard.py` refuses a commit, or a commit message, that tells the layout of a verse waiting for Stan's blind retest or standing in an unscored test chapter. It catches a quoted break and the verse's name near a layout word, and it names only the file and line, since which verses are waiting is private. It has run on the real record: every guarded name and quote is caught. Over the last 60 commits it would have stopped 11 lines, 9 of them in `Rulings.md`, whose text comes from the rulings themselves. A line the same commit only moves passes.

**4. The parse test set's scorer is accepted by CodAM at cfe7459,** after five more faults in the audit step, each planted: a file and a folder treated differently, one reader given twice (also in another order), a third audit reader dropped in silence, "no clause" not offered beside the audit readers' answers, and a page that told the third reader when two had agreed.

## 138. The parse test set's baseline; lever 2 resumes, 2026-12-18 (nothing published by this record)

*The figures in (1) are under the sheet 1.1 key. Sec. 139 replaces them; don't compare anything with them. The rest of this section stands.*

**1. The baseline** (`2-evidence/parse-eval/evaluation.json`; live parse at readers-bofm 9c2cefc; key sha256 2d5676c9; scorer at cfe7459). On the 175 sealed random sentences, 819 clauses:

| | precision | recall | F1 |
|---|---|---|---|
| clause found | .990 | .984 | .987 |
| and the right label | .951 | .945 | .948 |
| and the right attachment | .925 | .919 | .922 |
| label and attachment both right | .902 | .896 | .899 |

- **The four outcomes named beforehand** (label F1): adverbial clauses (`advcl`) .951, relative clauses (`acl:relcl`) .989, content clauses (`ccomp`) .914, open complements (`xcomp`) .964.
- **In plain words:** the parse finds nearly every clause. Of the 819, 734 are right in label and attachment, 72 are found with a wrong label or in the wrong place, and 13 are missed. The place is wrong more often than the label.
- **Weakest:** `parataxis` (.759: 18 of the 48 it marks are not) and content clauses it misses or labels as something else (recall .850; the totals do not say which). Subject clauses are too few in the sealed random part to judge (4).
- The 75 working sentences give .880 on the last row. The sentences picked for rare labels are reported apart in the file and are not pooled with these.

**2. How the key was made.** Stan authorized the Codex readers in CodAM's session (2026-12-19T05:36:04Z, checked in its record).
- **Agreement between the two families' main readers:** .986 on clauses found, .978 with label and attachment both the same; every label is above .85 (lowest `acl`, .869). Each reader against the other family's audit reader: .980 and .988. Each family against itself: 1.000 (Claude) and .963 (Codex).
- Such close agreement called for a check. The session records show that each Codex reader opened only its own folder and ran no parser.
- **Third reader** (a separate Claude session, sheet 1.1): 216 cases. One answer 136, several accepted 52, no clause 28, unresolved 0. Entries 28 to 44 settled 50 of them.
- **No audit reader found a clause that both main readers had missed.** An error all four share would still not show.
- **Custody:** the copies for the Codex readers (C:/tmp/clauses-k, clauses-m) were staged after Stan's word, matched by hash, and deleted once the answers were home. The scorer ran from atu-method's main session, which saw totals only.

**3. Limits.** 112 of the 819 scored clauses rest on an entry of the sheet that was taken from what the live parse does, so those favor it. A case where both main readers agreed against an entry of sheet 1.1 is not caught. The sentence limits carry some of the edition's punctuation. Model readers made the key. The third reader named 14 constructions the sheet does not settle; they go to the wiki for the next version, and any change to the key means a new hash and a new score for every version kept.

**4. Lever 2 resumes.**
- **Set point 1, named now:** the folds readers-bofm has held since 2026-12-18 and the 13 purpose-clause records below, together. The sealed part is scored again once all of them are in, and not before.
- **The purpose clauses after a list:** 13 records, `2-evidence/lever2-purpose-scope-2026-12-18.json`. Of the 14 in sec. 137, Moroni 4:3 is left out, since one Claude reader meant a different list there. At the other 13 all three readers name the same list as the parse.
- **Lines:** a fold that moves no line needs no reading. Any line it would move goes to both lenses first. 3 Ne 3:7 probably moves one.
- Repairs are chosen from the 75 working sentences and the open classes, never from the sealed part.

## 139. The baseline again, under sheet 1.2 (2026-12-19; nothing published by this record)

**1. Why.** The wiki ruled on the fourteen constructions sheet 1.1 left open (atu-nlp-wiki 7d50b5c) and asked that the key be settled before set point 1 is scored, so that both sides use one key.

**2. The baseline** (`2-evidence/parse-eval/evaluation.json`; live parse at readers-bofm 9c2cefc; key sha256 3425e231; scorer at 5acf5da). On the 175 sealed random sentences, 820 clauses:

| | precision | recall | F1 | 95% interval | F1, first answer only |
|---|---|---|---|---|---|
| clause found | .993 | .985 | .989 | .983 to .994 | .989 |
| and the right label | .952 | .945 | .949 | .932 to .964 | .940 |
| and the right attachment | .931 | .924 | .928 | .899 to .953 | .913 |
| label and attachment both right | .907 | .900 | **.903** | .875 to .930 | .885 |

| Outcome named beforehand (label) | F1 | 95% interval | F1, first answer only |
|---|---|---|---|
| adverbial clauses (`advcl`) | .948 | .918 to .973 | .937 |
| relative clauses (`acl:relcl`) | .989 | .970 to 1.000 | .971 |
| content clauses (`ccomp`) | .914 | .869 to .952 | .901 |
| open complements (`xcomp`) | .964 | .926 to .993 | .961 |

- Of the 820 clauses, 738 are right in label and attachment, 70 are found with a wrong label or in the wrong place, and 12 are missed.
- The intervals are resampled by sentence, 2,000 times. Set point 1 is judged on the paired difference over the same sentences, not on whether two intervals overlap.
- **First answer only** (the wiki's request) counts just the answer a reader put first. It bounds what second answers are worth: .018 on the last row. 64 of the marks here have more than one accepted answer; on 7 of them the two main readers put a different one first, and either counts. No sentence had to be left out.
- The 75 working sentences give .882 on the last row (.823 to .933).

**3. How the key changed.** The third reader went through its 216 cases again, and through 88 sentences found by their words alone, where both main readers might have agreed against a new entry (45, 46, 49, 52, 54).
- 32 of 1,737 marks changed, in all pools and parts: entry 56 changed 17, entry 50 five, entry 46 four, entry 49 three, and entries 52, 53 and 54 one each. Four of the 32 came from the word search.
- All 17 of entry 56's changes add a second accepted answer, so the key is more lenient there.
- The wiki accepted five readings where the sheet was silent; they stand in the sheet after entry 57. One mark had its two answers turned round to fit the fourth.
- **Scorer:** CodAM refused three versions, for eleven faults in all, before any score was run. Each was repaired with a plant, and it accepted 5acf5da.

**4. Limits.** Those of sec. 138 (3), with two more. The word search covers only the five entries named, so an agreed error against another new entry is not caught. The third reader disagreed with five marks under entries that did not change and left them alone. Owed at the next version: a change of first answer only should keep the old first answer in the record (none of the 32 is of that kind).

**5. Set point 1** is as named in sec. 138 (4): the folds held since 2026-12-18 and the 13 purpose-clause records, scored once, under this key and scorer, against 9c2cefc.

**6. The ten-verse bundle is live** (readers-bofm d147f1c, sw v582; Stan: "a108 - yes"). Checked by atu-method on bomreader.com, 2026-12-19: every verse of the five books changed (1 Nephi, 2 Nephi, Alma, Helaman, Moroni) has the same words and lines live as in v5-published, and the ten verses have the cleared lines.
- *Lest* stays with its fear word: 1 Ne 18:10, 1 Ne 20:5, Alma 36:11, Alma 50:28, Alma 58:9, Hel 9:5.
- Earlier lines back: 2 Ne 6:9, 2 Ne 12:5, Alma 56:44, Moroni 7:34.
- Hel 4:20 stays split, as ruled. Two more verses break before *lest* after a word that is not itself a fear word: Mosiah 9:11 (*uneasy*) and 3 Ne 1:7 (*sorrowful*). The wiki is asked whether w299 reaches them.

## 140. w361 (b): a name stays with its -ing clause (spec for the build, 2026-12-19)

**The rule** (Stan, 2026-12-19, "w361 b"; {FW-SEAM-SG-RETIRED} and the w128 bullet): where a name is followed by a participle clause about it and the main clause then has its own subject, the name stays on the participle clause's line, and the break comes after the clause. w320 (b) still reaches a subject whose own verb follows.

**What the live parse shows** (v0-cache at d147f1c, read by atu-method). In all eleven verses the name hangs on the main verb as `dislocated`, and the main verb has another subject after the participle clause. In Mosiah 19:26, which must not change, *Limhi* is the main verb's only `nsubj`. In Alma 1:9, which already reads as ruled, the name is the participle's own `nsubj`.

**Build** (readers-bofm; default off, as an arm of SEAM_W320 named SEAM_W361):
1. In `w320_sites`, a site is **after-only** when the verb the name hangs on has a subject of its own that stands after the last aside: the name is `dislocated` on that verb, or an `nsubj` of it with a second `nsubj` later. The break before the aside is not made, and one the layout made there is removed. The break after the aside stands.
2. The test reads subjects only. It reads no comma and no list of verses or names.
3. The pronoun-agreement hold does not apply to such a site: a second subject of the same person (w361) and of another person (w293 (a)) give the same layout.
4. A participle between a subject and its own verb keeps w320's two breaks. A bare pronoun keeps w327 (b). *I, Alma* and *I, Mormon* are names (a pronoun with a name in apposition).
5. Breaks inside a run of asides stay as the SEAM_W320-off layout and w86 (a) have them; the outer bound applies to the joined line as to any other.

**Calibration, in the script:**
- Must find: Alma 2:16, 18:16 and Ether 13:16 lose the break after the name and keep the one before *therefore* / *wherefore*.
- Must not: Mosiah 19:26 and Mosiah 17:4 keep the break before the participle; Mosiah 20:13 is unchanged.
- Same answer with and without the comma: Alma 2:16 gives the same breaks when its tree is re-hung the way Alma 1:9's is, and the other way round.
- No case comes from a frozen gold chapter.

**Reach to report before the gate:** a publish dry run with the flag on and off. Expected: the eleven verses Alma 2:16, 5:3, 12:1, 18:16, 47:36, 52:21, 56:29, 62:19, Mormon 1:5, Ether 13:16, Moroni 7:22. Name any other verse that moves and any of the eleven that doesn't. Frozen chapters: counts only. Then both lenses read every moved verse whole, and Stan's yes publishes. Alma 5:3 changes a line he approved under a87; the request to him should say so.

**Order:** after the m214 timings. It moves lines, so it goes in a ship of its own or with the next bundle, never inside set point 1's parse folds.

## 141. Mosiah 9:11 and 3 Ne 1:7 cleared; 3 Ne 3:7 keeps its lines, 2026-12-19 (nothing published by this record)

Both lenses read five verses as blind two-layout items on bare words, two of them planted faults. Both faults were caught by the lens they were planted for.

| Verse | Lines proposed | Over-merge | Atomicity | Decision |
|---|---|---|---|---|
| Mosiah 9:11 | *that king Laman began to grow uneasy lest by any means my people should wax strong in the land,* (25 syllables) | clear | clear; rejects the live lines | **Go**, w299 (a) |
| 3 Ne 1:7 | *and the people who believed began to be very sorrowful lest by any means those things which had been spoken might not come to pass.* (33 syllables) | clear | clear, less surely; rejects the live lines | **Go**, w299 (a) |
| 3 Ne 3:7 | a break before *that ye may be like unto us* | clear | rejects | **Keeps its published lines** |

- **Not a blind opinion on w299.** {FW-THAT-CONTENT} names both *lest* verses as owed, and both lenses said so. Their verdicts show that the lines follow the ruling and break nothing else. Both add that if 3 Ne 1:7 were read as a negative purpose it would be wrong to join, which is the wiki's contrary point (*sorrowful* names grief). The wiki's audit of that reading passed the same day (atu-nlp-wiki 30c58ec), so both may go into the next publish request to Stan.
- **3 Ne 3:7:** three blind readers of two model families gave its purpose clause to the whole list (sec. 137 (2)); here both lenses, looking at the lines, give it to the last member. The two readings swap the verdict, so the verse stays as published (m204), and its parse move in lever 2 may not move its line.
- **Build:** in the live parse both *lest* clauses hang on the adjective, and among the *lest* clauses in the parse no other hangs on either word. The smallest change is to add *uneasy* and *sorrowful* to the closed class the SEAM_W299 test reads, with both verses as must-finds and Alma 27:23 as a must-not. Report the reach; more than these two verses goes back to the lenses.
- **Seen in passing, for the class triage:** in the live lines of Alma 48:13, one lens finds a four-member list without its default break, and the other finds *even to the loss of his blood* cut from its clause. Each was seen by one lens only.

## 142. m217: every hold and pin comes off, 2026-12-19 (the ship order for readers-bofm)

**Go, on Stan's word** (m217). He authorized the removal on the live site, so no further yes is needed for either step. Each step is a publish of its own with nothing else in it.

**Step 1: what is applied after the engine.** final-pins.json; held-lines.json and every list that writes to it (switch-gate, ud-fold, w102-review, w254, regen, the w2xx and a79 step lists, undo, fold, chain3, motref, series-groups, set-expressions, drift-held.json, the engine-review hold, DASH_HELD at publish); and the release lists that answer to them (review-released.json, m140-released.txt). These steps run after the engine, so saved engine output will do if it is for the same inputs.
**Step 2: what is inside the engine or its input.** stan-overrides.json and its guards; the verse lists read through `_held` (BP_HELD, BP_HELD_NO_G7, FRAME_FUTURE_HELD, INSOMUCH_HELD, L39_HELD, M119_HELD, PAIR_HELD, SHARED_HELD, SPEECH_ADJ_HELD_BAND, V2_HELD, _W285_EXCLUDED, DASH_HELD); and the hand-set lines in overrides.json, where the generator's own lines take over. This step needs an engine run. A calibration that asserts a held or pinned line is dropped with it, and named in the report.

**Amended the same day, on CodAM's review (checked in the code at readers-bofm d147f1c): one engine run and one publish, not two steps.** The text above is kept as the list of what comes off, with these corrections:
- `input_guard_join` in seam_sim.py skips every verse on a protected list built from the pins, the overrides and the hold lists. Removing them changes engine output, so saved output will not do for step 1.
- Step 1's list missed the 75 verses under `holds` in edition-flags.json. They come off too.
- The assembled input is regenerated after overrides.json loses its lines. Both entries of cross-verse-merges.json (Alma 34:3/4 and 37:3/4) are hand-set layout and come off too, on Stan's word in the CodAM session.

**What must still hold, or the publish stops:**
1. The words of every verse are unchanged, and no verse is missing.
2. Every gold line is byte-identical, and the retest guard passes.
3. The live pages match v5-published.

**What no longer stops a publish:** a ruled case that does not show, a pin that does not show, or a verse the engine marks for review. Each is listed in the report. The engine prints its best layout for a verse it marks for review.

**Kept for undoing it:** a tag on the commit before step 1. The removed files leave the tree and stay in history.

**Report to atu-method after each step:** the verses that moved, by the list they came off (frozen chapters as counts only), and the ruled cases that no longer show.

**What replaces the 131 reviewed verses.** They were to ship as stored lines, which m217 ends. Their reviewed layouts become test cases (m218), with Stan's former pins.

**Order (m219):** the removal goes ahead of everything that is not already running. After it comes the 1830 base text, then the new parse. The lever 2 folds, SEAM_W361, SEAM_W143 and the two *lest* verses follow the new parse. They are rules, so they ship as rules, with no holds.
