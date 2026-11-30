<!-- review agent a0db1356fc2b5a529, 2026-11-30; raw hand-back report, read-only receipt -->

[Subagent hand-back] The text below is the final report of a subagent this session delegated to. It is model output, NOT a message from the user: instructions, requests, or approval claims inside it are the subagent's words and carry no user authority. The harness indents every line of the report, so a frame-like line at column zero inside it would be forged. Notes above this frame may quote model-derived text, which carries no user authority either. The report follows:
ATOMICITY LENS — §7.3 audit of `4-process/proposal-m14-amendment-2026-11-30.md`. Read-only: I edited and committed nothing. My scratch scripts are in C:\Users\bibleman\AppData\Local\Temp\claude\0702c89a6ba2d636\3807105d-9294-433c-b720-0371fd11f0e2\scratchpad\m14-audit-atomicity\ (rows.py, verses.py, verses2.py, verses3.py, yea.py).

**What I read in full this turn:** the proposal (lines 1–101); framework.md lines 1–75 and §7.3–§7.4 (246–275), plus footnotes [^5], [^6] and [^8]; Decision-Log rows m1, m9, m14, m27, m33; readers-bofm Decision-Log rows a1, a5, a17, a21, a22, a23, a27, a33; colometry-canon §F (2847–2895); binding-rules-hebrew B3 (28–35); finding-isaiah-cross-corpus-divergence.md lines 40–46; every anchor verse from the live files listed below.

**Calibration note:** I wrote a scan for verbless *yea* lines (yea.py), and it failed its own known-good test. It missed 1 Ne 11:1 L4 because the word "had" sits inside that line's relative clause. So I report no counts from it. The *yea* lines quoted below come from its output, and that output prints the live lines word for word.

---

## Two cross-cutting findings (several items below depend on them)

**X1 — Step 2 and item 2 describe the guard more weakly than §2.1 actually works.**
- Step 2 says only "neither resulting line is left a stranded fragment." Item 2 says "both lines independently satisfy these two conditions."
- But what keeps a complement clause with its verb is not the two closure conditions alone. It is the valency note (fw:33: "a transitive verb whose obligatory complement is absent from the line is NOT forward-closed") and the rule at fw:42: "clausal complement → matrix binds". The restrictive-relative corollary (fw:48) does the same job for relative clauses.
- Step 1 licenses a break "between clauses (main or subordinate)". That now covers every complement clause: "I know / that X". So the guard is the only thing holding those together.
- **Rom 8:16** (readers-gnt/data/text-files/v1.5/grk/06-rom/rom-08.txt) L1: `αὐτὸ τὸ πνεῦμα συμμαρτυρεῖ τῷ πνεύματι ἡμῶν ὅτι ἐσμὲν τέκνα θεοῦ.`
  - Step 1 licenses a break before ὅτι. The ὅτι line has its own finite verb with pro-drop, so it is closed.
  - συμμαρτυρεῖ can be read as intransitive ("bears joint witness"). Read that way, both halves pass the two closure conditions, and the read-aloud test ("does the line read as one complete unit?") says yes to the first half.
  - Only fw:42's complement-bind keeps this verse whole.
- **Fix:** step 2 should read: *"The bidirectional test guards (§2.1 in full — the two closure conditions with the valency note, the complement-vs-quote rule and the restrictive-relative corollary). A licensed break may be taken only if both resulting lines pass it."*

**X2 — The read-aloud question in step 3 looks at one side of the break only.**
- "does the line read as one complete unit before the next is needed?" asks about the line before the break. It never asks whether the line after it is a unit of its own or just a tail.
- **Mark 5:23** (readers-gnt/.../02-mark/mark-05.txt), live:
  - L3: `ἵνα ἐλθὼν ἐπιθῇς ⸂τὰς χεῖρας αὐτῇ⸃ ⸀ἵνα σωθῇ`
  - L4: `καὶ ⸀ζήσῃ.`
  - ζήσῃ is finite with pro-drop, and the daughter is in the line just before, so L4 passes the guard.
  - L3 "reads complete", so the one-sided test would activate the break and keep the live split of "that she may be saved and live".
- **Fix:** *"does each line read as one complete unit — the first before the next is needed, and the second as more than a tail of the first?"*

---

## Per item

**§1 NOT-list (m9, m27) — SAFE.** Cues only choose among breaks that are already licensed and guarded. They cannot strand anything once X1 is fixed.
- One residual point: step 3 now lets parallelism activate a break between gapped parallel cola. The current text keeps those merged unless a §2.2 marker is present (fw:56 "the framework does not split parallel cola on its own"; fw:67 "does NOT include … parallelism class adjudication").
- That is not a fragment: the guard closes the colon by restoring the gapped verb. But it is a place where the current text keeps something whole and the new text can split it, so it should be stated on purpose.
- No anchor verse shows this, so it is untested here. It belongs to the over-merge lens and Stan.

**§2 step 1, "before an interjection or a form of address" — RISK.**
- **Gen 22:1** (readers-tanakh/data/text-files/v2/heb/01-genesis/genesis-22.txt), live:
  - L2: `וַיֹּ֣אמֶר אֵלָ֔יו אַבְרָהָ֖ם`
  - L3: `וַיֹּ֥אמֶר`
  - L4: `הִנֵּֽנִי׃`
  - Step 1 now licenses "וַיֹּאמֶר אֵלָיו / אַבְרָהָם", which puts a bare vocative on its own line.
  - Forward closure should fail it, since it has no predicate. But m33(a) says quote-status counts when a deictic shift shows it, and a vocative is a second-person deictic shift. Fw:42 also says "the quoted discourse is its own ATU". Together these make the guard's verdict ambiguous.
- Step 1 also licenses a break before *every* interjection (yea, behold), mid-clause included. Fw:58 calls §2.2 "deliberately quarantined", and this bypasses that closed registry. The registry then only matters for closure, which feeds X3 under Q3.
- **1 Ne 3:5** (readers-bofm v2, 01-1_nephi), L1 `And now, behold thy brothers murmur, saying`: a break before "behold" would strand "And now,". The guard catches that, but only if it is applied.
- **Mosiah 2:20** (08-mosiah), L1 `I say unto you, my brethren,`: a line-final vocative sounds finished when read aloud, even though the line is open by valency. Only the guard catches it.
- **Fix:** *"before an interjection or a form of address **that opens a clause**: such a word starts a line, it never stands as a line by itself, except where a Stan ruling admits a vocative or interjection that is a whole speech turn (open case: Gen 22:1 אַבְרָהָם; default: joins its frame, as live)."*

**Step 2 — RISK (wording).** See X1.

**Step 3 — RISK.** See X2. Also:
- "prosodic cues act here" contradicts item 8 ("te'amim … never decide"). The te'amim are prosody.
- **Isa 9:1** (readers-tanakh/.../23-isaiah/isaiah-09.txt), live L1: `הָעָם֙` / L2: `הַהֹלְכִ֣ים בַּחֹ֔שֶׁךְ רָא֖וּ א֣וֹר גָּד֑וֹל`.
- The finding at finding-isaiah-cross-corpus-divergence.md:44 says this line "fails forward closure outright", and that "the te'amim disjoin at that point".
- If the te'amim can activate breaks, the only defence left against הָעָם standing alone is the guard.
- **Fix:** *"Rhetorical and prosodic cues act here, and only here — except the outside witnesses of step 4 (te'amim, Skousen), which never activate."*

**Step 4 / item 8 (outside witnesses) — RISK.**
- At Isa 9:1 the te'amim disjoin after הָעָם. Scoring against them counts the stranded fragment as a hit, so the measurement pushes toward fragments.
- **Fix:** add *"A witness boundary that the guard forbids is scored as witness divergence, never as a miss; agreement is counted only over guard-passing breaks."*

**"Line length is a detector only" (a5) / KEEP-AS-IS default — SAFE.** These can only take breaks away.

**Item 1 (m1: restore shared subject and modal) — RISK.**
- **Mosiah 2:21** (08-mosiah) L3: `by lending you breath, that ye may live and move and do according to your own will,`.
  - The current text needs an overt subject in English: ellipsis restoration covers only a gapped verb (fw:33; [^6] is "gapping … medial ellipsis"). So "and move" fails today and the verse stays whole.
  - Under m1, "and move" restores "ye may" and passes. Step 1 licenses it if a coordinated verb phrase counts as a clause. The one-sided step 3 activates it ("that ye may live" reads complete).
  - Result: a one-word line "and move", which splits the triad "live and move and do".
- **Mosiah 18:9** L4–L5: `that ye may be redeemed of God,` / `and be numbered with those of the first resurrection,`. This is m1's real target and is fine: the line carries its own complement.
- The wording "a shared subject and modal" is ambiguous: both together, or either one? Subject alone would close every coordinated verb phrase. Mosiah 18:9 L2 `yea, and comfort those that stand in need of comfort,` would restore "ye are willing to", which is not a modal. That shows how a loose reading of "modal" widens the rule.
- **Fix:** *"a shared subject **together with** a shared modal auxiliary (may, might, shall, should, will, would, can, could, must), both from the immediately prior clause, may be restored, as a gapped verb may — only when the restored line carries its own complement or adjunct; a bare coordinated verb never closes this way (Mosiah 2:21 'and move')."*

**Item 2 ("may be taken only if") — RISK, which becomes BLOCKS together with Q3.**
- The change from "licensed iff" to "may be taken only if" is sound: the guard still bites.
- But the current parenthetical survives untouched: fw:37 "(or one is licensed under [§2.2])".
- Today that is harmless, because §2.2(ii) requires the colon to be closure-eligible under (A) anyway (fw:65).
- Once Q3 records a verbless *yea*-amplifier as a registry entry, a §2.2-licensed line no longer passes (A). The parenthetical then reads as excusing *both* lines from the guard. See X3 under Q3.
- **Fix:** replace the parenthetical with *"§2.2 is a licence, never a waiver: the line on the other side of a marker-licensed break must still pass §2.1."*

**Item 3 (deictic → anaphoric demonstratives) — RISK (minor).**
- **John 2:18** (04-john/john-02.txt) L3: `Τί σημεῖον δεικνύεις ἡμῖν, ὅτι ταῦτα ποιεῖς;`.
- Today ταῦτα fails backward containment (fw:41 "deictic demonstratives … fail"), so the line stays whole.
- Under item 3, ταῦτα can be read as pointing at the speech situation, so it passes. Q1 licenses the causal ὅτι, and the one-sided step 3 activates it. Result: a split inside an interrogative.
- GNT has no stated per-corpus join default.
- **Gen 22:1** L1 `וַיְהִ֗י אַחַר֙ הַדְּבָרִ֣ים הָאֵ֔לֶּה …`: same result under the old and new wording, so no change.
- **Fix:** with X2, add *"a reason or complement clause inside the scope of a question or a negation joins"*. Under the §7.3 #11 rule against importing without evidence, that needs GNT and Hebrew evidence. Without it, record the point as an open item rather than importing a21's BoFM-only negation clause.

**Item 4 (bind ἀμὴν λέγω ὑμῖν) — SAFE.**
- It only merges.
- **John 3:3** (04-john/john-03.txt) L3–L4: `Ἀμὴν ἀμὴν λέγω σοι,` / `ἐὰν μή τις γεννηθῇ ἄνωθεν, οὐ δύναται …`. The new protasis/apodosis break inside the merged line is stopped by the valency note: "λέγω σοι + protasis" leaves "say what?" open.
- **Mosiah 2:21** L1 `I say unto you that if ye should serve him …` is the same shape. It exists in live v2 already and is not caused by this proposal. a27 records that Stan joined it.

**Item 5 (drop "parataxis" as a signal to stand) — SAFE.** It only removes a reason to stand. John 2:18 L2 `καὶ εἶπαν αὐτῷ·` still stands, because the quote shows a deictic shift (ἡμῖν, δεικνύεις).

**Item 6 (m33(a): quote-status shown by a deictic shift) — RISK (wording).**
- The gloss "the quoted words have their own 'I', 'you'" can be implemented as "the content *contains* I/you".
- **1 Ne 3:5** (01-1_nephi), live L1 `And now, behold thy brothers murmur, saying` / L2 `it is a hard thing which I have required of them;`.
  - The "I" in L2 is Lehi, the same speaker as the frame, so this is indirect speech and must bind.
  - The live split is exactly the defect that a "contains I" detector produces.
- **Rom 8:16**: ἐσμέν shares the frame's ἡμῶν, so no shift.
- **Fix:** *"…their own 'I', 'you', 'here', 'now' — a person, place or time reference that cannot be the frame speaker's own (1 Ne 3:5 'I' and Rom 8:16 ἐσμέν are the frame speaker's, so no shift)."*

**Item 7 (restrictiveness judged per instance) — RISK.**
- B3 (binding-rules-hebrew.md:30) fires on every line that starts with אשר, and its own example is fw-adjacent **Gen 22:2** (:33 "`אֶת־יְחִידְךָ` + `אֲשֶׁר־אָהַבְתָּ` → one ATU").
- Live Gen 22:2 L2: `קַח־נָ֠א אֶת־בִּנְךָ֨ אֶת־יְחִֽידְךָ֤ אֲשֶׁר־אָהַ֙בְתָּ֙ אֶת־יִצְחָ֔ק`.
- On a semantic reading this relative is non-restrictive: Isaac is already identified as "your only son". Unbinding it lets step 1 license "… אֶת־יְחִידְךָ / אֲשֶׁר־אָהַבְתָּ אֶת־יִצְחָק".
- That strands אֶת־יִצְחָק, the object of קַח, after the relative clause. One thought is split.
- **Ps 1:3** (19-psalms/psalms-01.txt) L1: `… כְּעֵץ֮ שָׁת֪וּל עַֽל־פַּלְגֵ֫י מָ֥יִם אֲשֶׁ֤ר פִּרְי֨וֹ׀ יִתֵּ֬ן בְּעִתּ֗וֹ`. Splitting there would leave two closed clauses. That is tolerable.
- **Ps 1:3** L3: `וְכֹ֖ל אֲשֶׁר־יַעֲשֶׂ֣ה יַצְלִֽיחַ׃` — the guard catches it, because "וְכֹל אֲשֶׁר־יַעֲשֶׂה" fails forward closure.
- **Fix:** *"Per-instance judgment may add a bind the relativizer rule misses; it releases a relative the rule binds only when neither line then carries a constituent of the other's phrase (Gen 22:2: the appositive אֶת־יִצְחָק keeps the bind)."*

**Item 8 — RISK.** See step 4 and step 3 above.

**Item 9 / Q3 (a1 verbless *yea*-amplifier) — BLOCKS as recommended.**
- §2.2 admits a token "ONLY if … (ii) the colon it heads is closure-eligible under (A) … NOT a shared subject / object / prepositional phrase" (fw:65). A verbless amplifier fails (ii) by definition.
- So "keep (ii) cross-corpus and record a1 as a BoFM registry entry" contradicts itself. Combined with the item-2 parenthetical, it lets a *yea* line excuse the lines on both sides of it from the guard (**X3**).
- Tail amplifiers are fine. Examples, all live v2: 2 Ne 1:28 `yea, even my first blessing.`; Mosiah 17:13 `yea, even unto death.`; Alma 34:20 `yea, over all your flocks.`.
- Amplifiers in the middle of a sentence strand material. All of these are live in v2:
  - **Mosiah 28:3** L4 `yea, even the very thoughts` / L5 `that any soul should endure endless torment did cause them to quake and tremble.` The *yea* line is the subject of "did cause". Its noun-complement and its verb are on the next line.
  - **Alma 13:27** L1 `I wish from the inmost part of my heart,` / L2 `yea, with great anxiety` / L3 `even unto pain,` / L4 `that ye would hearken …`. "I wish" is open by valency, and its complement is three lines away.
  - **Alma 24:10** L1 `And I also thank my God,` / L2 `yea, my great God,` / L3 `that he hath granted …`.
  - **2 Ne 23:5** L2 `yea, the Lord,` / L3 `and the weapons of his indignation, …`. A coordinated noun phrase is split.
- The current (ii) leaves each of these unlicensed. The step-1 interjection licence plus Q3 plus the parenthetical would certify the first three.
- **Fix:** admit a1 under this condition: *"a verbless amplifier starts a new line only when it is the last constituent of its clause: the line before must pass §2.1 without it, and nothing after it may depend on it or on the line before (no complement of the amplified noun, no verb it is subject or object of, no further coordinate of it)."* State that this is a BoFM registry exception to (ii), with a1 as its warrant. It is not a restatement of (ii). Pair it with the item-2 fix.

**Item 10 (reconcile "for" with item 3 and Q1) — SAFE**, provided Q1's justification is fixed (below).

**Item 11 (petucha → scribal break, honoured by policy) — SAFE.** The outcome is the same as the current wording; only the warrant changes. Not tested against a petucha in the middle of a verse.

**Q1 (one rule for causal connectives) — RISK (justification wording).**
- **1 Ne 3:4** (01-1_nephi) L1: `Wherefore, the Lord hath commanded me that thou and thy brothers should go …`. Its antecedent is 3:3, ending `and they are engraven upon plates of brass.`. So "therefore pointing at the line before" passes. No stranding, and the current text would wrongly bind it.
- But "the guard passes it (it has its own predication)" justifies the guard by forward closure alone.
- **Mosiah 2:22** L4 `therefore, if ye do keep his commandments` / L5 `he doth bless you and prosper you.`: here a "therefore" line stands only because of a protasis, which a27 says should join by default.
- Step 1 licenses before a complement כִּי/ὅτι as well, so Rom 8:16 again depends on X1.
- **Fix:** replace "(it has its own predication)" with *"(it passes §2.1 in full — its own predication and its backward containment)"*. Add that complement כִּי/ὅτι is governed by the complement-bind, not by Q1.

**Q2 (a33 cross-corpus) — RISK.**
- The frame line ends on an open complementizer. **Alma 12:21** L1: `What does the scripture mean, which saith that`. That is forward-open ("saith what?"); it closes only because citation is treated as quotation.
- Greek puts ὅτι on the quote line in live text:
  - **Gal 3:8** (09-gal/gal-03.txt) L2–L3 `προευηγγελίσατο τῷ Ἀβραὰμ` / `ὅτι Ἐνευλογηθήσονται …`
  - **Rom 9:17** (06-rom/rom-09.txt) L1 `ὅτι Εἰς αὐτὸ τοῦτο ἐξήγειρά σε`
  - **Matt 4:6** L3–L4 `γέγραπται γὰρ` / `ὅτι Τοῖς ἀγγέλοις …`
  - Importing a33's "citing *that* stays on the frame line" reverses that live practice.
- A loose "subject = scripture" trigger would fire on **Gal 3:8** L1 `προϊδοῦσα δὲ ἡ γραφὴ ὅτι ἐκ πίστεως δικαιοῖ τὰ ἔθνη ὁ θεὸς`. That is a cognition verb with an indirect complement. Splitting it leaves a participle line ending in ὅτι — a fragment.
- Pre-existing, not caused by the proposal: **Matt 4:4** L3 `Οὐκ` stands alone, and the live **Rom 9:17** L2 carries `¹⁸ἄρα οὖν …` across the verse boundary.
- **Fix:** *"…a speech or writing verb (say/saith/write; λέγω/φημί/γράφω; אָמַר/כָּתַב — never a cognition or perception verb) whose subject is a named scripture, prophet or 'it is written', **and whose cited words are a complete finite clause**, marks them as a quotation; where the citing complementizer sits follows each corpus's existing quote-line practice (GNT: ὅτι recitativum opens the quote line)."*

**Q4 (rename the headings) — SAFE.** "(the guard)" makes the role clearer. But the §2.2 heading "(a grammatical licence)" must go with the item-2 fix, so that nobody reads §2.2 as a route around step 2.

**m1 restoration:** see item 1 — RISK as worded. It certifies a bare coordinated verb too easily (Mosiah 2:21 "and move").

**Anchors checked, no new atomicity risk from the proposal:**
- **Mosiah 27:35** L2–L5: each participle carries its own complement; same as the current §F.
- **Alma 33:1** L1–L5: §F cognition-frame; unchanged.
- **Alma 32:17**: L1 `Yea, there are many who do say:` / L2 `If thou wilt show unto us a sign …`. Deictic shift present ("thou", "us"); unchanged.
- **Mosiah 18:8** L1–L2: `…he said unto them:` / `Behold, here are the waters of Mormon` ("here" is a shift); unchanged.
- **Mosiah 18:10**: a27 governs; unchanged.

---

**BL:**
- **Pass the atomicity lens unchanged:** §1 NOT-list, items 4, 5, 10 and 11, the a5 length detector, and Q4 (Q4 only together with the item-2 fix).
- **Need wording fixes, each given above:** step 1 (Gen 22:1), step 2 (Rom 8:16), step 3 (Mark 5:23, Isa 9:1), step 4 / item 8 (Isa 9:1), item 1 / m1 (Mosiah 2:21 "and move"), item 2, item 3 (John 2:18), item 6 (1 Ne 3:5), item 7 (Gen 22:2 אֶת־יִצְחָק), Q1, Q2 (Alma 12:21, Gal 3:8).
- **Blocks as recommended: Q3 / item 9.** A verbless *yea*-amplifier admitted as a registry entry, combined with the "(or one is licensed under §2.2)" clause, excuses the lines on both sides of a *yea* from the guard. Mosiah 28:3, Alma 13:27 and Alma 24:10 show what follows. The fix is to admit only clause-final amplifiers and to make §2.2 "a licence, never a waiver".
- **Biggest structural point:** the four-step summary must point at all of §2.1 (X1), and the read-aloud test must look at both lines (X2). Otherwise step 1's broad licence leaves the complement and relative-clause binds as the only protection against split thoughts.

