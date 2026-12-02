# Proposal: framework §2 / §2.1 rewritten for the seam model (m86–m88, w46–w48, m91–m94)

**Decision:** m91 (Decision-Log): decided by Claude under Stan's delegation, 2026-12-02. It applies m86, m87, m88, m92, m93 and m94, and atu-nlp-wiki w37 (b), w40, w46 (a′), w47 and w48.
**Status:** draft for the §7.3 two-lens audit (over-merge and atomicity). Nothing in `1-method/framework.md` changes until both audits pass.
**Test passage:** Mosiah 18 (Stan: *"I will not be happy until I see better, more granular splits in Mosiah 18"*). readers-bofm's sheet: `readers-bofm/2-evidence/mosiah-18-w46-sim-2026-12-02.md` (826ae4c).

## What changes, and what does not

- **Changes:**
  - §2 step 1: the licence becomes the seam list.
  - §2 step 2: the guard is named rule by rule.
  - §2 step 3: activation is a weighing with the clause default kept.
  - The length paragraph becomes a size paragraph.
  - Status lines head §2.1, its named classes and §2.2.
- **Unchanged text:**
  - §2's definition paragraph;
  - step 4;
  - the detailed rules of §2.1: closure tests, valency, complement-vs-quote, citations, restrictive relatives, reason clauses, the six allowances, the named classes;
  - the punctuation paragraph;
  - §2.2's body.
  
  Each of these is read under the status key at the head of §2.1. Rewording them is later work, one rule at a time.
- **Not changed by this proposal:**
  - any reader's engine or published line;
  - any number (spans, weights, thresholds stay per-corpus calibration).
  
  Publication stays gated by w37: "nothing is published until a simulation has been judged".

## §2 step 1: current text

> 1. **Grammar licenses** where a break *may* fall: between clauses (main or subordinate — a later conjoin whose verb is gapped from the conjoin before it is an elliptical clause and counts, within §2.1's gapping floor; m37 (a)); before an interjection or a form of address **that opens a clause**; at the explicit author markers of §2.2; and before a line of a named class whose own ruling grants it a licence limited to that class (§2.1, named classes; m46). The break before an interjection or a form of address is licensed, but it does not stand as a line by itself: … [form-of-address text, unchanged below]

## §2 step 1: proposed

> 1. **Grammar licenses where a break *may* fall: at a seam** (atu-nlp-wiki w37 (b), `atu-nlp-wiki/wiki/seam.md`; m86). The licence is wider than the clause. Clause boundaries stay the first seam to use, and the old habit of splitting only there is what w37 corrects. Seams are ranked after Levelt-1989 p.304: the end of a clause, then the end of a sentence constituent, then the end of a phrase.
>    - **S-a clause-like:** between clauses, main or subordinate, and before a non-finite clause with dependents of its own. A later conjoin whose verb is gapped from the conjoin before it is an elliptical clause and counts, within §2.1's gapping floor (m37 (a)). Highest rank.
>    - **S-g after a heavy subject:** between a subject and its predicate. Second rank.
>    - **S-b member:** between coordinated members (*either … or* included) and after the shared head of a series.
>    - **S-c non-integrated:** around an apposition, a vocative, a disjunct or conjunct set between a head and its later dependents, and before a relative or participle that describes rather than defines (w47; §2.1).
>    - **S-d fronted:** after a fronted element (a topic, a fronted adverbial or clause, a discourse marker).
>    - **S-e regulatory:** around a stand-alone *behold* or *yea*, from a closed per-corpus list. A frame that takes a complement ("I say unto you, that …", "it came to pass that …") is a verb with its complement, not S-e.
>    - **S-f resumption:** where an interrupted clause resumes after an aside. The resumed piece is tested together with the piece before the aside, as one clause.
>
>    Every seam detector keys on punctuation-invariant structure; the punctuation bar (below) governs every one (m86; m94). Two kinds of break that the old licence granted separately are now seams: §2.2's markers (now a motivation in step 3) and the named classes of §2.1 (whose gate becomes the per-corpus protocol for calibrating a sub-clausal seam, m86). [form-of-address text, unchanged: "The break before an interjection or a form of address is licensed, but it does not stand as a line by itself: … (Matt 21:38 δεῦτε / ἀποκτείνωμεν αὐτόν)."]

## §2 step 2: current text

> 2. **The bidirectional test guards — §2.1 in full**: the two closure conditions with the valency note, the complement-vs-quote rule, the reason-clause rule and the restrictive-relative corollary. A licensed break may be taken only if **both** resulting lines pass it — the one exception is §2.2's BoFM a1 verbless amplifier, under the conditions stated there. A guard failure never joins two independent sentences: that case goes to v3/v4 (§2.1, m37 (e)).

## §2 step 2: proposed

> 2. **The guard: §2.1.** A licensed break may be taken only if **both** resulting lines pass §2.1. The one exception is §2.2's BoFM a1 verbless amplifier, under the conditions stated there. Only two kinds of rule are guards, and nothing in step 3 overrides either:
>    - **The grammar bars**, the rules the guard grounding audit grades GRAMMAR (w46 (a′); `atu-nlp-wiki/wiki/guard-grounding-audit.md`).
>      - A line may not end right after a preposition, a determiner or an auxiliary.
>      - It may not separate an auxiliary or copula from its verb, even across the subject ("did my brother Laman / stir up").
>      - It may not separate a verb from a complement it requires: a clausal object or subject, an open complement, a verb chain ("brought to pass"), or a speech or performative frame and its content.
>      - It may not separate an adjective from its complement ("desirous to know").
>      - It may not separate a comparative or subordinating head from what it requires, and no line ends on *save*, *except*, *than*, *as*, *if* or *lest*.
>      - It may not cut a cleft.
>      - It may not separate a noun from a relative or participle that defines it (w47 decides which ones define; §2.1).
>      - The closure tests that are grammar also bar: pro-drop and verbless closure, gapping restoration, the backshift definitions, and deixis to the speech situation.
>    - **Backward containment**, `[ours]`, which stays a guard (m86, m90). Its reach is a tuned number.
>
>    **Two rulings also bar.**
>    - m40's subject bar holds between two coordinated members and before a bare member inside a subject (m93).
>    - A bare function word, or a postposed negator, never stands alone.
>
>    Every other rule of §2.1 is a weight in step 3 or a ruling tagged `[ours]` (the status key at the head of §2.1). A guard failure never joins two independent sentences: that case goes to v3/v4 (§2.1, m37 (e)).

## §2 step 3: current text (first sentence, then the rest unchanged)

> 3. **Activation.** A break that is licensed and guarded **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it. …

## §2 step 3: proposed (inserted before "The **read-aloud test** asks …"; the rest of step 3 unchanged)

> 3. **Activation.** **At a clause seam (S-a)**, a break that is licensed and guarded **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it (m87). This holds in a line of any length (m92). **At a seam below the clause (S-b to S-g)**, the break is taken only when a motivation or size pressure (below) carries it past the corpus's threshold (m87).
>    - **Motivations** (`atu-nlp-wiki/wiki/seam.md`):
>      - discontinuity of time, place, participant or action (matrix D3);
>      - a series of three or more members, in any register (D4). Once such a series is broken, every member is weighted to break alike (w48, `[ours]`);
>      - an author marker, i.e. §2.2's registry (D5);
>      - an interruption or its resumption (S-c, S-f);
>      - a new referent.
>    - **Weights**, the rules w46 (a′) grades TENDENCY:
>      - a reason clause breaking;
>      - one main clause per line (m37 (e));
>      - heavy parallel members (m40);
>      - a coordinated verb with its own new idea (readers-bofm a67);
>      - an appositive subject (a63);
>      - a rhetorical-period member (m84).
>    - **Weights tagged `[ours]`:**
>      - the bare coordinated member (m37 (c) / m39, narrowed to lexicalized or given pairs);
>      - the N=3+ cliff;
>      - m40's subject bar at an apposition, a describing relative or a series of three or more (m93).
>    - **Counterforces:** continuity, too short, balance, accessibility. Too short, balance and accessibility decide only among seams that w37 newly opens; they never join a seam step 3 takes today (m88). One tail sign never joins (m27).
>
>    Weights, curve and threshold are per-corpus calibration starting points (m86: m46/m81's gate is the calibration protocol). The BoFM fit is to Stan's own lines first; where they leave the numbers free, the finer setting is taken (m92). The **read-aloud test** asks … [unchanged from here]

## Length paragraph: current text

> **Line length is a detector, and past the ceiling an activating cue only** — … [the whole paragraph from "Line length is a detector" to "(§7.3 #11)."]

## Size paragraph: proposed (replaces the whole length paragraph; the closing sentence on (A) and (B) is kept)

> **Size sets the pressure; it never creates a seam, never crosses a guard and never joins** (atu-nlp-wiki w37 (b) (1), which amends w21 and replaces w36's lowered threshold).
> - There are two bands: oral (Chafe-1988 p.407, about 4.5–6.6 words per unit) and silent (p.411, about 9.4–10.6).
> - Pressure begins past the governing band's span, stays weak through the silent band, and grows past it.
> - **Which band governs is an audience question.** The BoFM's initial edition is built for children and second-language readers, so the oral band governs there, with pressure from about 6 words (w40). A fluent-reader level is deferred.
> - **Past the outer bound** (Marschall L2, 35 syllables, about 25 English words), a line must split at its best licensed, guarded seam, whether or not a motivation is present. A line past the bound with no such seam goes to v3/v4 (m41).
> - **Scrutiny stays in two tiers:**
>   1. Automatic: a line past its band's span is re-examined, and every licensed, guarded seam in it is reported with its reasons.
>   2. Human review: a line past the outer bound with no seam, or one whose inner seam came close, goes to the v3/v4 queue, with published lines kept meanwhile (m41).
> - Spans and bounds are per language and are the wiki's to ground. Each corpus calibrates on its own witness (§7.3 #11).
>
> In the text below, **(A)** means passing the bidirectional test (§2.1) and **(B)** the explicit-marker licence (§2.2).

## §2.1: the status key's lead (replaces the blockquote's first sentence)

> **Status of each rule below** (Stan's ruling of atu-nlp-wiki w46 (a′), 2026-12-02, *"w46: a′"*; w47 and w48; m93, m94). **Under the seam licence (§2 step 1), forward closure is the grammar bars.** A line at a licensed seam need not be a clause: an S-b member, an S-c aside, an S-d frame or an S-g subject may stand. The closure tests below still decide two things: whether a break crosses a grammar bar, and, where the line is a clause, whether it closes. Read each rule with this status:

(The status bullets that follow are kept as they stand after m94.)

## Named classes: status line (prefixed to "**Named classes** (m46; ruled as m81 …")

> *Status (m86, m91):* under the seam licence a line below the clause no longer needs a named class to exist. Each class is now the BoFM calibration of a seam: class 0's allowances and class 1 calibrate S-a non-finite and S-c seams, and the m84 and a63 candidates calibrate S-b and S-c. The gate (a)–(g) is the protocol for calibrating a sub-clausal seam in a corpus. The conditions below stay in force as those calibrations until each is redrafted.

## §2.2: status line (prefixed to its first paragraph)

> *Status (m86, m91):* §2.2 is no longer the only licence below the clause, since the seam list licenses those breaks. Its closed Marker Registry is now the closed list of the D5 motivation (§2 step 3). The firewall stays: no analyst overlay, and keys are discrete author lexemes, never inferred parallelism, accentuation or genre. Seams are structural; motivations are closed lists. The a1 verbless amplifier keeps its guard exception under the conditions below.


## Punctuation paragraph: one sentence added (m95)

> Appended after "… laundered through the parser.": **The same holds for a v3 reader:** an adjudication that decides a break is made on punctuation-stripped text, and a verdict reached on punctuated text stands only where a stripped rerun agrees (m95).

## Mosiah 18 against this text (the test passage)

The following were read on readers-bofm's sheet (826ae4c); each is a break the text above licenses, guards and activates:
- 18:2 "and the redemption of the people," and "and his resurrection …": S-b members, D4.
- 18:7 "after many days / there were …": an S-d frame, then S-a.
- 18:13 "as a testimony …" and "until you are dead …": S-a, the second with a fronted time frame.
- 18:21 "having one faith …" and "having their hearts knit …": S-a non-finite.
- 18:27 "every one according to that which he had": S-c.

Two things the text leaves open:
- **18:2 "which was to be brought to pass"** goes to review (v3/v4). w47's unique-head cue does not class "the redemption of the people", and its comma cue is withdrawn (m94; atu-nlp-wiki eaa07e5). Stan's own line is the review's answer.
- **18:9 "at all times / and in all things, and in all places"** is an uneven break of a three-member series. Under w48 the weight goes to breaking every member alike.

One thing this text forbids:
- **18:2 "and death of Christ"** under one determiner ("the power, and sufferings, and death of Christ") is one noun phrase, a grammar bar in readers-bofm's simulation. Stan's own line keeps it whole, so text and anchor agree.

## Audit questions

- **Over-merge lens.** Does any proposed sentence join, or let a counterforce or weight join, a break the current text takes? Check:
  - step 3's clause default;
  - m88;
  - "a guard failure never joins two independent sentences".
- **Atomicity lens.** Does any proposed sentence license a break that strands a fragment? That is, a break that crosses a grammar bar, cuts a defining relative or a required complement, or leaves a function word line-final. Is the guard list complete against `atu-nlp-wiki/wiki/seam.md` § "Not a seam (the veto list)" and m86's list?
- **Both lenses:**
  - every rule cited matches its Decision-Log or wiki Decision-Log row;
  - nothing here contradicts a ruling of Stan's (the punctuation bar in particular).
