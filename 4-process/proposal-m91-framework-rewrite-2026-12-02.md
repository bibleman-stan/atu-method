# Proposal: framework §2 / §2.1 rewritten for the seam model (m86–m88, w46–w50, m91–m97)

**Decision:** m91 (Decision-Log): decided by Claude under Stan's delegation, 2026-12-02. It applies m86, m87, m88, m92, m93, m94, m95, m96 and m97, and atu-nlp-wiki w37 (b), w40, w46 (a′), w47, w48, w49 and w50.

**Status:** revision 5, **APPLIED** to `1-method/framework.md` on 2026-12-02. Final confirm round: over-merge PASS, atomicity PASS. The history below is kept as the audit record.
- **Round 4** (on revision 4's changed sentences): atomicity PASS; over-merge PASS-WITH-FIXES (R4-F1, R4-F2, no blocker). Revision 5 takes those fixes.
- It also takes wiki w50 as narrowed (atu-nlp-wiki 58368cb): a finite exception clause is a clause seam.
- **Round 1** of the §7.3 two-lens audit: over-merge PASS-WITH-FIXES, atomicity FAIL. Revision 2 took those fixes.
- **Round 2**, on the changed sentences: over-merge PASS-WITH-FIXES (blockers R1, R2), atomicity FAIL (blocker R1). Revision 3 takes those fixes.

Every response is listed in "Audit response" at the end. `1-method/framework.md` changes only after both lenses pass revision 3's changed sentences.

**Test passage:** Mosiah 18 (Stan: *"I will not be happy until I see better, more granular splits in Mosiah 18"*). readers-bofm's sheet: `readers-bofm/2-evidence/mosiah-18-w46-sim-2026-12-02.md` (4f9448c).

## What changes, and what does not

- **Changes:**
  - §2 step 1: the licence becomes the seam list.
  - §2 step 2: the guard is named rule by rule.
  - §2 step 3: activation becomes a weighing, with the clause default kept and every break taken today kept.
  - The length paragraph becomes a size paragraph.
  - One sentence is added to the punctuation paragraph (m95).
  - The correlative bar now covers *so … that* and *such … that* (m86's "correlative pairs"), which the current text licenses. No published line changes: Mosiah 24:10 is already whole.
  - A w47 defining cue (a head led by *that* / *those* / *such*) now outranks class 1's meaning-based "describes" call. readers-bofm's published lines have no class 1 aside on such a head.
  - No published line changes automatically under any of this (m41).
  - Status lines head §2.1, its named classes and §2.2.
- **Unchanged text:** §2's definition paragraph, step 4, the detailed rules of §2.1, the punctuation paragraph's existing text, and §2.2's body. Each is read under the status key at the head of §2.1, and where a status line names a sentence as superseded, the status line governs. Rewording them is later work, one rule at a time.
- **Not changed:** any reader's engine or published line, and any number. Publication stays gated by w37.

## §2 step 1: proposed (replaces step 1's first sentence; the form-of-address text after it is unchanged)

> 1. **Grammar licenses where a break *may* fall: at a seam** (atu-nlp-wiki w37 (b), `atu-nlp-wiki/wiki/seam.md`; m86). The licence is wider than the clause. Clause boundaries stay the first seam to use; what w37 corrects is the old habit of splitting only there. Seams are ranked after Levelt-1989 p.304: the end of a clause, then the end of a sentence constituent, then the end of a phrase.
>    - **S-a clause-like:** between clauses, main or subordinate, and before a non-finite clause with dependents of its own that is not a complement its verb or adjective requires. A later conjoin whose verb is gapped from the conjoin before it is an elliptical clause and counts, within §2.1's gapping floor (m37 (a)). A relative clause or participle on a noun is a seam only as S-c, when it describes; otherwise it is no seam (step 2). Highest rank.
>    - **S-g after a heavy subject:** between a subject and its predicate, when the subject is heavy, or short but wholly new information (seam.md S-g). Never after a bare pronoun subject, by this seam or by S-c ("and they, / having supposed …"), and never between a subordinate clause's bare pronoun subject and its verb ("save it / were"). Second rank.
>    - **S-b member:** between coordinated members (*either … or*, *both … and* included), and after the shared head of a series, unless that head is a verb or preposition whose complement the series is.
>    - **S-c non-integrated:** around an apposition, or a disjunct or conjunct set between a head and its later dependents, and before a relative or participle that describes rather than defines (w47; step 2). It is also the seam before a vocative, but the vocative stays on its clause's line, as the form-of-address rule below says (m65).
>    - **S-d fronted:** after a fronted element: a topic, including a fronted object waiting for its verb (m96; w49); a fronted adverbial or clause; or a discourse marker. A fronted relative or interrogative word on its own is never this seam, nor is a bare pronoun or demonstrative ("And this / he said"). Inside a fronted object before its verb, m40's bar and its weights apply as inside a subject (m97). A one-word discourse marker stays on the line of the clause it opens.
>    - **S-e regulatory:** before a stand-alone *behold* or *yea*, from a closed per-corpus list. The word stays on the line of the clause it opens. A frame that takes a complement ("I say unto you, that …") is a verb with its complement, not S-e. BoFM's "And it came to pass" is a frame-marker on its own line (wiki w4; readers-bofm a51), not a verb with its complement; the clausal-subject bar does not reach it.
>    - **S-f resumption:** where an interrupted clause resumes after an aside. The resumed piece is tested together with the piece before the aside, as one clause. Every line still answers the grammar bars as it stands (w50): an aside never leaves at the end of a line an auxiliary, a preposition, a subordinator, a coordinator, or a verb whose required complement lies past the aside.
>
>    Every seam detector keys on punctuation-invariant structure. The punctuation bar (below) governs each one (m86, m94, m95). §2.2's markers become a motivation in step 3, and the named classes of §2.1 become calibrations of these seams. Their gate becomes the per-corpus protocol for calibrating a sub-clausal seam (m86).

## §2 step 2: proposed (replaces step 2)

> 2. **The guard: §2.1.** A licensed break may be taken only if **both** resulting lines pass §2.1. The a1 verbless amplifier is excepted from the closure tests only, under §2.2's conditions. It answers every grammar bar, and passes backward containment by chain-continuity to the line before (§2.2). Three kinds of rule are guards, and nothing in step 3 overrides any of them.
>
>    **(a) The grammar bars** (m86; seam.md § "Not a seam"; the dependencies the guard grounding audit grades GRAMMAR, with the line bar itself `[ours]`; w46 (a′)). A break may not:
>    - end a line right after any of these, when its word, phrase or clause is still to come (seam.md § "Not a seam"): a preposition, a determiner, an auxiliary, a subordinator, a relative or interrogative word on its own (for example *which, whom, whose, what, who, whosoever, whither, wherein*), a coordinator, a focusing word (*also*, *even*) or the infinitive *to*. A stranded preposition or a postposed *also* that ends its clause is not barred (Alma 31:28 "ornamented with; / and behold"; 1 Ne 8:33 "fruit also; / but"). A citing complementizer that the corpus's quote-line practice keeps on the frame line is not barred either (§2.1 citations; readers-bofm a33). Nor may a break cut a coordinator from its member with an aside;
>    - separate an auxiliary or copula from its verb, even across the subject ("did my brother Laman / stir up"), or a bare verb from the auxiliary or modal it shares with the verbs before it (Mosiah 2:21 "may live and move and do"; m37 (c); the grounding audit's "GRAMMAR support");
>    - separate a verb from a complement it requires. That covers its object, a fronted object excepted (S-d), an obligatory prepositional complement, a clausal object or subject, an open complement (a participle that is a perception verb's predicative complement included: 1 Ne 11:24), a verb chain ("brought to pass"), and a performative or speech frame and a content clause it takes as complement ("I say unto you [that] …", indirect speech). A quotative frame before distinct direct discourse is not barred: the frame stands by the cataphoric carve-out (§2.1 complement-vs-quote; m33). A break between coordinated complements, with the first kept on its head's line, is an S-b seam, not a cut of the head from its complement (class 0's cognition-frame allowance, Alma 33:1; §2.2's parallel subordinator-stacks). The other bars still apply: the noun-phrase bar below, and m97 inside a fronted object. The valency note (§2.1) does not apply to a verb whose object is fronted onto the line before (m96; w49);
>    - separate an adjective from its complement ("desirous to know");
>    - separate the first term of a correlative from its second (*so many … as*, *better … than*, *so … that*, *such … that*; m86's "correlative pairs"); separate an absolute head (*nothing, none, no man, all, any, every*) from an exception **phrase** (*save*, *except* or *but* + a noun or prepositional phrase), even when it is postponed to the clause's end (w50; Quirk §9.58, "in postmodifying phrases"). An exception used as a disjunct is a seam. An exceptive **clause** with its own subject and finite verb ("save it were his family", 1 Ne 2:4) is an adverbial clause of exception and an S-a seam, as an *unless* clause is (w50 as narrowed, atu-nlp-wiki 58368cb; Quirk §15.44 pp.1102–03). The bars on "save it / were" (S-g) and on a line ending on *save* still apply; or end a line on *save*, *except*, *than*, *as*, *if* or *lest*;
>    - cut a cleft;
>    - cut a noun phrase inside itself, either a prenominal modifier from its noun ("the plain / and most precious parts") or a member that shares the first member's determiner or postmodifier ("the power, and sufferings, / and death of Christ");
>    - separate a noun or pronoun from a relative, participle or infinitive that defines it, or from a complement clause of the noun ("a covenant / to serve him"), or from a relative or participle that w47's cues leave unclassified. The engine does not split unclassified cases; it lists them for v3/v4 (w47; m86; m41). A participle that meets class 1's conditions (i)–(vii) is classed as describing for this bar (m80). Class 1's conditions add a "describes" call only where w47's cues are silent. A w47 defining cue is never overridden. Outside class 1, the automatic pipeline may add a bind and never releases one. At v3/v4, a reader judging punctuation-stripped text (m95) may class an unclassified relative or participle as describing. Where the corollary's condition holds (neither line carries a constituent of the other's phrase; Gen 22:2), the break is then licensed as S-c and keeps the clause default (step 3; m88; §2.1 restrictive-relative corollary).
>
>    The closure tests that are grammar also bar: pro-drop and verbless closure, gapping restoration, the backshift definitions, and deixis to the speech situation.
>
>    **(b) Backward containment** (`[ours]`) stays a guard (m86, m90). Its reach is a tuned number.
>
>    **(c) Rulings that bar:**
>    - m40's subject bar: no break inside a subject before its verb (m86). It is a weight, not a bar, only at the sites m93 and m96 name: an apposition; a relative or participle w47 classes as describing, on a head that is not a bare pronoun; and between members of a series of three or more. Inside a fronted object before its verb, the same bar and weights apply (m97).
>    - A bare function word, an interjection, a hortatory particle or a form of address never stands as a line by itself, save the whole-turn address of m33 and m65 (step 1), and a postposed negator is never stranded.
>    - Every ruling tagged `[ours]` in the status key keeps its force as ruled until the simulation tests it (w46: OURS rules "stay as rulings"; for example m38, a gapped speech frame joins its quotation). Only the weights listed in step 3 are weights.
>
>    A guard failure never joins two independent sentences: that case goes to v3/v4 (§2.1, m37 (e)).

## §2 step 3: proposed (inserted before "The **read-aloud test** asks …"; the rest of step 3 is unchanged except the one parenthesis named below)

> 3. **Activation.** **At a clause seam (S-a)**, a break that is licensed and guarded **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it (m87 under the span; m92 (2) past it). No weight, `[ours]` weight or counterforce joins at a clause seam. Weights act there only as positive signs at a ratified join-default site. Everywhere else, the default and the both-tail-signs rule decide (m87, m88). **At a seam below the clause (S-b to S-g)**, a break is taken when a motivation or size pressure carries it past the corpus's threshold (m87), with one exception, which keeps every break taken before this rewrite. A break below the clause that the text before this rewrite takes keeps the clause default: taken unless a ratified join-default or the read-aloud test joins it (m88). That covers:
>    - a §2.2 registry marker;
>    - the line of a named class under its own licence (class 0, class 1);
>    - the whole-turn form of address (m33, m65);
>    - a §2.2 parallel subordinator-stack;
>    - a break before a describing or released relative clause with its own finite verb, a clause boundary under the licence before this rewrite (Alma 10:19 "well did Mosiah say, / who was our last king").
>
>    Where a line qualifies as S-a, S-a's default governs, whatever lower seam it also is.
>    - **Motivations** (seam.md):
>      - discontinuity of time, place, participant or action (matrix D3);
>      - a series of three or more members, in any register (D4). Once such a series is broken, every member is weighted to break alike (w48, `[ours]`);
>      - an author marker from §2.2's closed registry (D5);
>      - an interruption or its resumption (S-c, S-f);
>      - a new referent.
>    - **Weights**, the rules w46 (a′) grades TENDENCY. Each adds to a break or holds one only below the clause:
>      - a reason clause breaking;
>      - one main clause per line. This weight only adds to a break; m37 (e)'s rule that nothing joins two independent sentences stands (step 2);
>      - heavy parallel members (m40);
>      - a coordinated verb with its own new idea (readers-bofm a67);
>      - an appositive subject (a63);
>      - a rhetorical-period member (m84).
>    - **Weights tagged `[ours]`:**
>      - the bare same-event coordinated verb (m37 (c)'s first sentence and m39, narrowed to lexicalized or given pairs). A shared-auxiliary series is a grammar bar (step 2);
>      - the N=3+ cliff;
>      - m40's subject bar at the sites m93 and m96 name, inside a subject or a fronted object (m97).
>    - **Counterforces:**
>      - continuity, which joins only when both tail signs hold: the same referents **and** the same event or its result, with nothing positive beyond its own clause. One tail sign never joins (w20 matrix; m88);
>      - too short;
>      - balance;
>      - accessibility.
>
>      Too short, balance and accessibility decide only among seams that w37 newly opens; they never join a seam step 3 takes today (m88). A cue alone never joins (m27).
>
>    Weights, curve and threshold are per-corpus calibration starting points (m86: m46/m81's gate is the calibration protocol). The BoFM fit is to Stan's own lines first; where they leave the numbers free, the finer setting is taken (m92). [In the unchanged remainder, "(lowered inside a line past its corpus's ceiling: length, below; w36)" becomes "(lowered inside a line past its calibrated length: size, below; w37)".] The **read-aloud test** asks … [unchanged from here]

## Size paragraph: proposed (replaces the whole length paragraph; the closing sentence on (A) and (B) is kept)

> **Size sets the pressure. It never creates a seam, never crosses a guard and never joins** (atu-nlp-wiki w37 (b) (1). This amends w21 and moves w36's lowered threshold from the 14-word ceiling to a calibrated length that starts at the governing band's span.)
> - There are two bands: oral (Chafe-1988 p.407, about 4.5–6.6 words per unit) and silent (p.411, about 9.4–10.6).
> - Pressure begins past the governing band's span, stays weak through the silent band, and grows past it.
> - **At a ratified join-default site**, inside a line past a calibrated length, the positive signs need reach only 1 instead of 2 (`atu-nlp-wiki/wiki/boundary-decision-matrix.md` § Size; w37, replacing w36's ceiling). Size pressure never raises a threshold.
>   - The matrix starts that length at the governing band's span.
>   - Each corpus fits it on its own witness, never past the corpus's calibrated ceiling under w36 (BoFM: 14 words).
>   - BoFM fits it under m92. readers-bofm measured that starting at the oral span splits Stan's own join at Mosiah 26:17, a 13-word line (readers-bofm 00cfb4c).
> - **Which band governs is an audience question.** The BoFM's initial edition is built for children and second-language readers, so the oral band governs there, with pressure from about 6 words (w40). A fluent-reader level is deferred.
> - **Past the outer bound** (Marschall L2, 35 syllables, about 25 English words), a line must split at its best licensed, guarded seam, whether or not a motivation is present.
> - **Scrutiny keeps two tiers:**
>   1. Automatic: a line past its band's span is re-examined, and every licensed, guarded seam in it is reported with its reasons.
>   2. Human review: these go to the v3/v4 queue, with published lines kept meanwhile (m41):
>      - a line past the silent band (about 13 words) that keeps a licensed, guarded seam unused, or that no seam could shorten;
>      - a line past the outer bound with no seam;
>      - a line whose inner seam came within one point of the decision.
> - Spans and bounds are per language and are the wiki's to ground. Each corpus calibrates on its own witness (§7.3 #11).
>
> In the text below, **(A)** means passing the bidirectional test (§2.1) and **(B)** the explicit-marker licence (§2.2).

## Punctuation paragraph: one sentence added (m95)

> Appended after "… laundered through the parser.": **The same holds for a v3 reader.** An adjudication that decides a break is made on punctuation-stripped text. A verdict reached on punctuated text stands only where a stripped rerun agrees. Where it does not, the case is undecided and the published line is kept (m95; m41).

## §2.1: the status key's lead (replaces the blockquote's first sentence)

> **Status of each rule below** (Stan's ruling of atu-nlp-wiki w46 (a′), 2026-12-02, *"w46: a′"*; w47 and w48; m93–m96). **Under the seam licence (§2 step 1), a line bounded by licensed seams may stand unless a grammar bar, a ruling that bars, or backward containment forbids it (§2 step 2).** It need not be a clause: an S-b member, an S-c aside, an S-d frame or an S-g subject may stand. The closure tests below decide whether a bar is crossed. The valency note does not apply to a verb whose object is fronted onto the line before (m96; w49). Read each rule with this status:

(The status bullets that follow are kept as they stand after m94, except the m40 bullet, which reads as §2 step 2 (c) (m93, m96, m97).)

## Named classes: status line (prefixed to "**Named classes** (m46; ruled as m81 …")

> *Status (m86, m91):*
> - Under the seam licence a line below the clause no longer needs a named class to exist. This paragraph's sentences "A line that is not grammatically complete is forward-closed only through a named class" and "A line that fails the grammatical tests and is in no named class stays joined" are superseded by §2 steps 1 and 2.
> - Each class is now the BoFM calibration of a seam: class 0's allowances and class 1 calibrate S-a non-finite and S-c seams; the m84 and a63 candidates calibrate S-b and S-c. The gate (a)–(g) is the protocol for calibrating a sub-clausal seam in a corpus. The conditions below stay in force as those calibrations until each is redrafted.
> - A break a class licenses today keeps the clause default (§2 step 3).
> - m96, as this rewrite applies it, narrows class 1 (ii) and (v), and the serial-participial two-member minimum for a participle on the subject: a participle w47 classes as describing may stand inside a subject, weighted, when its head is not a bare pronoun.
> - A class's conditions bar only the lines its own licence admitted before this rewrite. For a seam-licensed line they are calibration weights. Class 1 (vii) is the exception, and it bars every S-c aside as m80 states it: the aside ends its sentence or ends at a licensed, guarded break, whether or not step 3 takes that break, and neither line carries a constituent of the other's phrase (m80; Ether 2:1). Where (vii) fails for an aside the current text breaks off, the case goes to v3/v4, with published lines kept (m41).
> - The cataphoric carve-out, listed in class 0, is not a calibration. It is the limit of the speech-frame bar (§2 step 2) and stays as stated.

## §2.2: status line (prefixed to its first paragraph)

> *Status (m86, m91):*
> - §2.2 is no longer the only licence below the clause; the seam list licenses those breaks. A marker never licenses a break where no seam is.
> - Its closed Marker Registry is now the closed list of the D5 motivation (§2 step 3). A break at a registry marker that §2.2 takes today keeps the default action below (§2 step 3).
> - The firewall stays: no analyst overlay, and the markers are discrete author lexemes, never inferred parallelism, accentuation or genre.
> - The a1 verbless amplifier is excepted from the closure tests only. It answers every grammar bar, and passes backward containment by chain-continuity to the line before.

## Mosiah 18 against this text (readers-bofm sheet at 4f9448c)

Licensed, guarded and activated by this text:
- 18:2 "and the redemption of the people," and "and his resurrection …" (S-b members, D4);
- 18:7 "after many days / there were …" (an S-d frame, then S-a);
- 18:13 "as a testimony …" and "until you are dead …" (S-a);
- 18:18 "even one priest to every fifty of their number / did he ordain" (S-d, a fronted object; m96, w49);
- 18:19 "they should teach nothing / save it were the things …" (S-a, a clause of exception; w50 as narrowed);
- 18:2 "the redemption of the people / which was to be brought to pass": taken at v3. readers-bofm's stripped rerun classes it as describing, with all 4 readers agreeing (00cfb4c; m95);
- 18:21 "having one faith …" and "having their hearts knit …" (S-a, non-finite);
- 18:27 "every one according to that which he had" (S-c);
- 18:32 "the king, / having discovered a movement among the people, / sent …" (S-c, a perfective participle w47 classes as describing, inside a subject; m96).

Barred by this text:
- 18:2 "the power, and sufferings, / and death of Christ" (a noun phrase cut inside itself). Stan's own line keeps it whole.
- 18:13 "a covenant / to serve him" (a noun's defining infinitive). The sheet keeps it whole.
- 18:13 "Helam, / I baptize thee" (a vocative inside a longer turn).
- (18:19 "teach nothing / save it were …" is no longer barred: w50, as narrowed, makes a finite exception clause an S-a seam. See the licensed list.)
- 18:13 "Christ, whom / he has prepared" and 18:19 "the things which / he had taught" (a relative word cannot end a line).

To review (v3/v4):
- 18:24 "priests / whom he had ordained" and 18:32 "day / that they were assembling" (w47: unclassified).

Answered by the wiki (atu-nlp-wiki 9b7b9a8):
- w49 confirms the fronted object.
- w50 bars an exception phrase and, as narrowed (58368cb), makes an exception clause a seam. It also confirms that each line answers the bars as it stands.

## Audit response (revision 1 → 2)

| Finding | Response |
|---|---|
| Over-merge B1, the speech-frame bar would join quotative frames | Adopted: the bar covers a content clause taken as complement; a quotative frame before direct discourse stands (step 2 (a)) |
| B2, w36's lowered threshold dropped | Adopted: kept and moved to the band span (size paragraph), with step 3's parenthesis updated |
| B3, breaks taken today below the clause would be threshold-gated | Adopted: they keep the clause default (step 3; named-class and §2.2 status lines) |
| F1, weights at clause seams | Adopted |
| F2, tail signs credited to m27 | Adopted: credited to the w20 matrix and m88; m27 kept for "a cue alone never joins" |
| F3, m37 (e) as a weight | Adopted: the weight only adds; m37 (e)'s no-join rule stands |
| F4, human-review tier | Adopted (matrix § Size wording) |
| N1–N3 | Adopted (N3: 18:2 to review) |
| Atomicity A1, an unclassified relative falls through to a break | Adopted |
| A2, the verb's object | Adopted for the object, prepositional complement and S-b shared head. **Rejected for a fronted object (S-d), now m96:** seam.md:57 says a subject waiting for its verb "is the clause's own division, not an open slot", since a test against open slots "would forbid S-g itself". A fronted topic waiting for its verb is the same shape, and Scheppers lists "topic NPs" among fronted cola (seam.md S-d). The wiki is asked to confirm |
| A3, a noun phrase cut inside itself | Adopted, so the 18:2 "and death of Christ" claim now holds |
| A4, a lone vocative or interjection | Adopted |
| A5, the shared-auxiliary series | Adopted as a grammar bar |
| A6, pronoun heads | Adopted |
| A7, a noun's complement infinitive or clause | Adopted |
| A8, m40 beyond m93 | Adopted as wording. Widening to a describing participle is the new decision m96, which narrows class 1 (v) (18:32) |
| A9, S-g's "heavy" | Adopted |
| A10, stranded function words | Adopted |
| A11, correlatives | Adopted. Exceptive *nothing … save* (18:19) is sent to the wiki |
| A12, perception-verb complements | Adopted |
| A13, an aside leaving a head open | Adopted as S-f's last sentence; the wiki is asked whether it needs a theory ruling |
| A14, the a1 exception | Adopted |
| A15 (a)–(d), status-line consistency | Adopted |
| A16, the force of `[ours]` rulings | Adopted |
| A17, the "grades GRAMMAR" citation | Adopted |
| A18, "it came to pass that" vs a51 | Adopted: example dropped, a51 cited |
| Nits N1–N5 | Adopted |

**Round 2 (revision 2 → 3)**

| Finding | Response |
|---|---|
| Over-merge R1: the line-end bar lost "before the word it introduces" | Adopted: "when its word, phrase or clause is still to come"; Alma 31:28 and 1 Ne 8:33 stay split |
| Over-merge R2: "never releases" | Adopted with atomicity R10: class 1 (i)–(vii) class a participle as describing (m80); v3/v4 on stripped text may release (m95) |
| Over-merge R3: coordinated complements | Adopted (S-b seam; stacks added to step 3's list of breaks kept from today) |
| Over-merge R4: *so … that* | Adopted: cited to m86, and listed under "What changes" |
| Over-merge R5–R7 | Adopted. The whole-turn address is cited as m33 and m65, since the two auditors read the rows differently and both rows bear on it |
| Atomicity R1: a fronted relative or interrogative word | Adopted (line-end list; S-d) |
| Atomicity R2: w50 | Adopted; 18:19 barred |
| Atomicity R3: a bare pronoun or demonstrative object | Adopted (S-d) |
| Atomicity R4: m40 inside a fronted object | New ruling m97, decided under the delegation |
| Atomicity R5–R11, N-a to N-c | Adopted |
| readers-bofm 00cfb4c: the join-default threshold of 1 from the oral span splits Stan's a19 join (Mosiah 26:17) | The length where it starts is calibrated under m92, never past the old 14-word ceiling |

**Round 3 (revision 3 → 4)**

| Finding | Response |
|---|---|
| Over-merge R3-B1: w50 joins about 17 published *save it were* / *save it be* clause breaks (1 Ne 2:4, 2 Ne 25:20, Alma 47:2 …) | Adopted in part: the bar covers exception phrases (w50's Quirk §9.58 grounding). A finite exceptive clause is held and sent to the wiki, with published lines kept both ways (m41). Not narrowed to phrases outright, because w50 ruled the 18:19 clause case itself |
| Over-merge R3-F1: "14 words" is a BoFM figure | Adopted |
| Over-merge nits (the relative word "on its own"; a1 in the §2.2 status) | Adopted |
| Atomicity F1: class 1 (vii) became a weight | Adopted: (vii) bars every S-c aside (m80); 18:32 shown in three lines |
| Atomicity F2: precedence of class 1 over w47 | Adopted |
| Atomicity F3: the corollary's condition | Adopted |
| Atomicity F4: coordinated complements against the noun-phrase bar | Adopted |
| Atomicity F5: the m96 citation | Adopted ("as this rewrite applies it") |
| Atomicity N1, N2 | Adopted |

**Round 4 (revision 4 → 5)**

| Finding | Response |
|---|---|
| Atomicity: PASS. The engine should detect an exceptive clause from the word, not the parse label | Passed to readers-bofm |
| Over-merge R4-F1: the new (vii) required the break after an aside to be taken | Adopted: m80's own wording (licensed and guarded), with v3/v4 for an aside the current text breaks off |
| Over-merge R4-F2: describing finite relatives were left out of the list of breaks kept from today | Adopted: added to step 3's list; the corollary's release keeps the clause default |
| Over-merge N-1 to N-3 | Adopted ("no published line changes automatically"; w47's precedence listed under What changes). N-2 is superseded: w50 as narrowed makes the exception clause a seam, so nothing is held |
| Wiki w50 narrowed (58368cb) | Adopted. The roughly 17 published exception-clause breaks stand; 18:19 can split |
