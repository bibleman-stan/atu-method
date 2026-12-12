# Proposal — the m14 §2 amendment (framework §1–§2) — v2, after audit round 1

**Decision:** m14, m35 — open while in `method-pending-decisions.md`, ruled once in `method-decision-log.md`.

**Status: RATIFIED by Stan 2026-11-30 (*"we'll go w/your recommendations"*) — Q1–Q4 as recommended, Q5 then closed as **m36** (deferred: collect GNT/Tanakh cases; board item) — and APPLIED to `1-method/framework.md` the same day (decision m35).** Audit round 2 runs on the applied text. This is m31's commit 2; commit 1, the relocation, landed as `df42567` and `4923b20`.

**Implements:**
- **m14 (b):** grammar licenses, the test guards, a read-aloud test activates, outside witnesses measure.
- **m9:** the §1 NOT-list rewording.
- **m27:** cues may activate, never license.
- **m33 (a)**, plus the cross-corpus question raised by readers-bofm a33.
- **m1:** subject and modal restoration.
- **readers-bofm a5:** length is a detector only.
- **The 2026-11-30 review findings,** plus Stan's framework notes 9–11.

**Audit round 1 (2026-11-30)** ran two parallel adversarial lenses, read-only, with verse receipts. The reports are at `.archive/reviews-2026-11-30/R9-m14-audit-overmerge.md` (over-merge) and `.archive/reviews-2026-11-30/R10-m14-audit-atomicity.md` (atomicity). **Section D lists every finding and how it was resolved.** Claude spot-checked the key verse evidence against the live files.

**The two structural lessons:**
1. **The default must not merge breaks that pass the test today.** The current text says a break that passes the test is licensed, and therefore taken.
2. **The guard is the whole of §2.1,** not just the two closure conditions. It includes the valency note, the complement-vs-quote rule and the restrictive-relative corollary, and the read-aloud test looks at *both* lines.

---

## A. Proposed text (v2)

### §1 Purpose — NOT-list (m9, m27)

Replace lines 16–17 with:
- Produce typography or oral-delivery markup (pause marks, emphasis).
- Treat rhetoric, prosody or the sound of the text as a **licence** for a break. Rhetorical figures (parallelism, chiasm) and read-aloud cues may *activate* a break that grammar licenses and the test allows (§2, step 3). They never create a break, and a cue alone never justifies a join (m27).

### §2 opening — the criterion in four steps (m14 (b))

Replaces lines 22–27; footnote 1 is kept:

> A line is a legitimate ATU when the breaks at its edges are **licensed, guarded and not joined**. The unit is the **atomic _thought_ unit**, not the atomic predication[^1]. Grammar is the evidence, not the definition.
>
> 1. **Grammar licenses** where a break *may* fall: between clauses (main or subordinate); before an interjection or a form of address **that opens a clause**; and at the explicit author markers of §2.2. An interjection or a form of address starts a line. It never stands as a line by itself, unless a ruling admits it as a whole speech turn. That case is open: Gen 22:1 אַבְרָהָם. The default is that it joins its frame, as it does live.
> 2. **The bidirectional test guards: §2.1 in full.** That means the two closure conditions with the valency note, the complement-vs-quote rule, and the restrictive-relative corollary. A licensed break may be taken only if **both** resulting lines pass it.
> 3. **Activation.** A break that is licensed and guarded **is taken**, unless an activation default or the read-aloud test affirmatively joins it.
>    - **The read-aloud test (m14)** asks whether *each* line reads as one complete unit: the first before the next is needed, and the second as more than a tail of the first.
>    - **Rhetorical and prosodic cues (m27)** may only *activate* a break; a cue alone never joins. The outside witnesses of step 4 (te'amim, Skousen) **never activate**.
>    - **Every join-default is a ratified per-corpus ruling** with named split exceptions. Example, BoFM only: reason and purpose clauses inside a sentence join by default; see readers-bofm a21–a23 and a27. No join-default carries to another corpus without that corpus's own evidence (§7.3 #11), and **no default joins two independent sentences**.
>    - **When activation is in doubt, take the break:** over-merge is the costlier error.
> 4. **Outside witnesses measure.** Success is judged against witnesses not derived from these rules: Skousen's lineation, the te'amim, the gold yardstick. It is never judged against our own output.
>    - A witness boundary that the guard forbids counts as witness *divergence*, never as a miss.
>    - Agreement with a witness is not an over-merge clearance; the planted over-merges of m19 remain that check.
>
> **Line length is a detector only.** It ranks lines for a closer look and never places a break (readers-bofm a5).

### §2.1 — changes inside the test

*Sources:* `REVIEW-R1`…`REVIEW-R10` are the ten review reports of 2026-11-30 (`.archive/reviews-2026-11-30/`, e.g. REVIEW-R7 = `.archive/reviews-2026-11-30/R7-citation-sweep.md`), with their finding codes (C1, G7); they are reviews, not rules — relabelled 2026-12-01 so they are not read as BoFM or GNT rule IDs (m76).

| # | Where | Change (v2) | Source |
|---|---|---|---|
| 1 | Forward closure, ellipsis sentence | Add: *"A shared subject **together with** a shared modal auxiliary (may, might, shall, should, will, would, can, could, must), taken from the immediately prior clause — or along an unbroken chain of such restorations — may be restored, as a gapped verb may. This applies only when the restored line carries its own complement or adjunct. A bare coordinated verb never closes this way (Mosiah 2:21 'and move')."* | m1; REVIEW-R10; REVIEW-R9 |
| 2 | Line 37 | "…is licensed if and only if both lines independently satisfy these two conditions" → "A grammatically licensed break **may be taken only if** both lines independently pass §2.1". Replace the parenthetical "(or one is licensed under §2.2)" with: ***"§2.2 is a licence, never a waiver: the line on the other side of a marker-licensed break must still pass §2.1."*** | m14 (b); REVIEW-R10 |
| 3 | Asymmetry, anaphoric failure | "deictic demonstratives" → "**anaphoric** demonstratives (pointing to the speech situation does not fail)". | REVIEW-R2 G7; note 9 |
| 4 | Cataphoric carve-out (line 42) | Delete `ἀμὴν λέγω ὑμῖν` from the frames that stand. Line 44 and a17 bind it. | REVIEW-R1 C1 |
| 5 | Line 42 | Delete "parataxis" as a signal to stand. The deixis test discriminates. Make the same fix in glossary line 22. | REVIEW-R1 C2 |
| 6 | Quote-status paragraph | **m33 (a), as worded in the ruling:** *"Quote-status is not sufficient by itself. It counts when a deictic shift shows it: the quoted words have their own **speaker**, shown by person, address, mood (imperative, jussive, vocative) or anchoring to that speaker's 'here' / 'now' — never by a first- or second-person form that belongs to the frame speaker himself (1 Ne 3:5 'I' is Lehi's, Rom 8:16 ἐσμέν is Paul's: no shift)."* Plus Q2. | m33; REVIEW-R9; REVIEW-R10 |
| 7 | Restrictive relatives (line 48) | Drop "Universal across…". *"Restrictiveness is semantic and judged per instance (Quirk §17.3; Joüon §158a — אֲשֶׁר marks both kinds). Per-instance judgment may **add** a bind the relativizer rule misses. It releases a relative that the rule binds only when neither line would then carry a constituent of the other's phrase (Gen 22:2: the appositive אֶת־יִצְחָק keeps the bind). In doubt → v3/v4, not a default bind."* | REVIEW-R2 G14; REVIEW-R10; REVIEW-R9 |
| 8 | Punctuation paragraph | Add: *"The te'amim and Skousen's lines are barred as licensors **and as activators**; they are admitted only as outside witnesses (step 4)."* | m14 (b); REVIEW-R10 |

### §2.2

| # | Change (v2) | Source |
|---|---|---|
| 9 | **a1 as a narrow BoFM registry exception to condition (ii), not a restatement of it:** *"A verbless amplifier (BoFM `yea`) starts a new line only when it is the **last constituent of its clause**. The line before it must pass §2.1 without it, and nothing after it may depend on it or on the line before. That rules out a complement of the amplified noun, a verb it is the subject or object of, and a further coordinate of it."* Live counter-examples this excludes: Mosiah 28:3, Alma 13:27, Alma 24:10, 2 Ne 23:5. | a1; REVIEW-R10 (blocked the v1 wording) |
| 10 | Keep "γάρ / English 'for' already pass (A)", **restricted to their sentence-opening use**. | REVIEW-R9; a22 |

### §3

| # | Change (v2) | Source |
|---|---|---|
| 11 | *"Never merge across a **source-edition paragraph break**: Hebrew petucha / setuma (scribal — Tov 2000, pp. 323, 336), Greek editorial paragraph breaks, BoFM chapter and section breaks. This is a MUST-NOT policy guard against over-merge, not a claim of authorial intent."* | REVIEW-R7; REVIEW-R9 |

---

## B. Open items for Stan — recommendations revised by the audit

**Q1 — causal connectives.** *Revised recommendation:*
- A reason clause **inside a sentence** (because, causal כִּי, causal ὅτι, in-sentence *for*) is a subordinate clause. It is licensed, it passes §2.1 in full (its own predication *and* its backward containment), and activation decides.
- **γάρ and sentence-opening *For* head an independent sentence and stand** (a22); no join-default reaches them.
- A complement כִּי/ὅτι is governed by the complement-bind, not by this rule.
- The connective itself is not an anaphor. An anaphoric pro-form ("therefore", לָכֵן) passes by chain-continuity when its antecedent is the line just before (1 Ne 3:4 "Wherefore").

**Q2 — does a33 go cross-corpus?** *Revised recommendation:* yes, narrowly.
- **The trigger:** a speech or writing verb (say/saith/write; λέγω/φημί/γράφω; אָמַר/כָּתַב — **never a cognition or perception verb**) whose subject is a named scripture, a prophet or "it is written", **and whose cited words are a complete finite clause**, marks them as a quotation.
- **Placement:** where the citing complementizer sits follows each corpus's existing quote-line practice. In the GNT, ὅτι recitativum opens the quote line (Gal 3:8, Rom 9:17, Matt 4:6); in BoFM, "that" stays on the frame line (a33).

**Q3 — registry (ii) vs a1.** *Revised:* item 9 above. a1 is admitted only as a clause-final-amplifier exception, together with the §2.2 "licence, never a waiver" rule in item 2. The v1 recommendation is withdrawn: the atomicity lens blocked it.

**Q4 — rename the headings.** "§2.1 The bidirectional test (the guard)"; "§2.2 The explicit-marker license (a grammatical licence, never a waiver)". Repoint every anchor in one scripted pass (`repoint-paths-safely`).

**Q5 — new, from the audit: John 2:18.** Does a reason or complement clause **inside the scope of a question or a negation** join, cross-corpus? BoFM has it (a21: "never split inside the scope of a negation"). Importing it elsewhere needs GNT and Hebrew evidence (§7.3 #11). *Recommendation:* record it as open, and gather the GNT/Hebrew cases before ruling.

---

## C. After ratification

1. Apply A to `framework.md` (and glossary line 22), with the heading rename by script.
2. ~~Run audit round 2 on the applied text~~ — **done 2026-11-30**; see Section E.
3. Stamp each m22 case with "criterion: m14 (b)". *(Blocked, 2026-11-30: m22 is not built, and its case format is readers-bofm's a13 pin, whose file format changes only after the pin sort — `readers-bofm/data/text-files/v4-editorial/README.md`. The stamp is a `criterion` field in that new format; readers-bofm was asked to include it. Pins ruled before 2026-11-30 carry the pre-m14 criterion, "bidirectional test, sole arbiter".)*
4. Re-adjudicate the deployed defects the audit found, below.

## D. Audit round 1 — every finding and its resolution

| Lens | Finding | Resolution |
|---|---|---|
| over-merge | "taken only when activated" would merge breaks that pass the test today (387 GNT γάρ lines; Matt 2:2, 2:13) | **Adopted:** a guarded break is taken unless something affirmatively joins it; if in doubt, take it |
| over-merge | step 3 / §1 let cues *decline* a break | **Adopted:** cues only activate; a cue never joins |
| atomicity | step 2 named only the two closure conditions (Rom 8:16) | **Adopted:** "§2.1 in full" |
| atomicity | read-aloud test looked at one side only (Mark 5:23 "καὶ ζήσῃ") | **Adopted:** both lines |
| atomicity | step 1 licensed bare vocatives and interjections (Gen 22:1, 1 Ne 3:5, Mosiah 2:20) | **Adopted:** "that opens a clause"; never alone except a ruled whole speech turn |
| atomicity | te'amim as activators would strand Isa 9:1 הָעָם | **Adopted:** witnesses never activate; a guard-forbidden witness boundary counts as divergence |
| both | m1 wording too loose ("and move") / too strict (chain carry, Mosiah 18:9) | **Adopted both:** subject *and* modal, own complement required, chain allowed |
| atomicity | "(or one is licensed under §2.2)" becomes a waiver | **Adopted:** licence, never a waiver |
| atomicity | **Q3 v1 BLOCKED** (Mosiah 28:3, Alma 13:27, Alma 24:10) | **Adopted:** clause-final-amplifier exception only |
| both | item 6 dropped "speaker"; a "contains I/you" reading misfires both ways (2 Kgs 9:13, Acts 19:28; 1 Ne 3:5) | **Adopted:** speaker shift shown by person, address, mood or anchoring; never the frame speaker's own forms |
| atomicity | item 7 per-instance release would strand Gen 22:2 אֶת־יִצְחָק | **Adopted:** release only when no constituent strands; doubt → v3/v4 |
| over-merge | Q1 lumped γάρ and sentence-opening *For* with *because* (2 Ne 2:21; Matt 5:36) | **Adopted:** in-sentence reason clauses only; γάρ/*For* stand |
| atomicity | Q2 frame line is open; Greek puts ὅτι on the quote line (Gal 3:8 L1 must not fire) | **Adopted:** speech/writing verbs only; complete finite clause; per-corpus placement |
| over-merge | item 11's "…" could drop the Greek and BoFM paragraph guards | **Adopted:** all three named; MUST-NOT policy |
| atomicity | John 2:18 — reason clause inside a question | **Open: Q5** |
| atomicity | §1/step 3 now allow activation between gapped parallel cola (the current text holds them merged unless a marker is present) | **Stated on purpose:** this is m27's "activate", and it goes to Stan with this proposal |

**Deployed defects the audit found (not caused by the proposal; for re-adjudication, all spot-checked by Claude in the live files):**
- **GNT:**
  - **Rom 9:15–17** — three verses' thought on one line: "…οἰκτίρω. ¹⁶ἄρα οὖν … ¹⁷λέγει γὰρ ἡ γραφὴ τῷ Φαραὼ".
  - **Gal 3:10** — the frame and the citation's opening share a line.
  - **Matt 5:34** — `ἐγὼ δὲ λέγω ὑμῖν` / `μὴ ὀμόσαι ὅλως·` is split, contra line 44.
  - **Mark 5:23** — "καὶ ζήσῃ" is split off.
  - **Matt 4:4** — `Οὐκ` stands alone.
- **BoFM:**
  - **1 Ne 3:5** — Lehi's indirect speech is split.
  - **Mosiah 28:3** — "yea, even the very thoughts" is cut from its noun complement "that any soul should endure endless torment", and the subject "the very thoughts" from its verb "did cause". *(Corrected by audit round 2: "could not bear that any human soul should perish" is whole on its line.)*
  - **Alma 24:10** — L3 ends on a stranded "…of these things, and also".
- **Tanakh:**
  - **Isa 9:1** — `הָעָם֙` stands alone, cut from its participle `הַהֹלְכִ֣ים`; it breaks exactly where the te'amim do, which the witness rule now scores as a defect, not a hit.

## E. Audit round 2 (on the applied text, `2f92981`) — every finding and its resolution

Both lenses re-read the applied §2 and checked each round-1 "Adopted" against live verses; every citation they gave was spot-checked by Claude in the live files before anything changed.

**Reconciled now** — text that contradicted what m35 / m33 / m27 already ratify:

| Lens | Finding | Fix applied |
|---|---|---|
| both | §2.2 "Default action" still defaulted to KEEP-AS-IS (merged), without "affirmatively" or "in doubt, take the break" — opposite of step 3 | Rewritten to step 3: a licensed, guarded break is taken; KEEP-AS-IS only where no licence exists or §2.1 fails |
| both | footnote 12 still glossed m33 as "their own I/you", dropping "speaker" | Matches m33's wording |
| atomicity | glossary still said a line qualifies by EITHER the test OR the marker (the round-1 waiver reading) | Glossary rewritten: the marker licenses a break, never excuses a line (a1 the only exception) |
| atomicity | step 2, §2.1's "licence never a waiver" sentence and the Default action disagreed about the a1 verbless amplifier | a1 named as the single exception in all three |
| over-merge | §1 says read-aloud cues never join; step 3 lets the read-aloud test join, with no independent-sentence cap | §1: the read-aloud test is not a cue; step 3's cap now covers the read-aloud test too |
| both | step 3 used "activation default" beside "join-default" | One term: ratified join-default |
| over-merge | step 3 cited a27 (pre-posed *if*-clauses) as a reason/purpose ruling | Example names *if*-clauses |
| both | "sentence-opening *For*" read off the edition's full stop, against the punctuation firewall | Judged by job (a22), never by capital or stop; in doubt it stands. **The BoFM engine still tests the stop (`readers-bofm` `bofm_decisions.py:229`) — sent to readers-bofm.** |
| atomicity | step 1 said a form of address "starts a line", but its own default (Gen 22:1) ends one | Reworded: the break before it is licensed; by default it stays on its frame's line |
| atomicity | §2.2 condition (ii) justified itself by a §2 prohibition that no longer exists | Reason restated: it would let a bare remnant stand |
| atomicity | witness rule left room to credit Isa 9:1's te'amim-matching break | An apparatus break the guard forbids is a defect even where a witness breaks |
| atomicity | glossary and a memory file still listed causal כִּי as an anaphor | Both corrected to §2.1 |
| over-merge | cross-corpus-principles (§1.1, §1.5) and binding-rules-lxx still named KEEP-AS-IS as the default | Restated to §2; M1's rhetorical-weight join flagged (m37 h) |
| atomicity | Section D misdescribed Mosiah 28:3; missed Isa 9:1 and Alma 24:10 | Section D corrected |

**New rules — queued as m37, then ratified as recommended and applied the same day (Stan: *"for m36/37 we'll go w/your recs"*)** (`method-pending-decisions.md`): (a) gapped parallel cola — the §2.2 parenthetical lets a cue split where no grammatical licence exists, against m27; (b) a floor on what a gapped clause must keep (καὶ Ἕλληνι); (c) bare coordinated verbs in every corpus (Mark 5:23 καὶ ζήσῃ) and verb series (Mosiah 2:21); (d) verbless scripture citations (Gal 3:10, 3:13 — the ratified "complete finite clause" leaves Gal 3:10 merged); (e) guard-forced joins across independent sentences (Rom 9:16); (f) m33's edges — a narrator quoting himself (1 Ne 11:17) and quotations with no deictic marker (2 Kgs 9:13, Acts 19:28); (g) argumentative כִּי treated like γάρ (Gen 2:5 vs LXX οὐ γάρ); (h) cross-corpus M1's rhetorical-weight join.

Audit reports: the round-2 agents' hand-backs in the 2026-11-30 session; scratch calibration scripts (each asserted a must-find and a must-skip before reporting) were not committed.

## F. Audit round 3 (on the m37 text, `5ab6bdf`) — findings and resolutions

Both lenses re-audited m37 against live text with calibrated scans; Claude spot-checked the cited lines (Matt 21:33, Gen 22:3, Gen 4:24, Gen 45:8, Mark 10:45, Heb 1:5, Matt 17:25, Matt 21:31, 1 Ne 4:21, 1 Ne 16:2, Mosiah 27:37, Exod 13:21) before anything changed.

**Repaired** (text contradicting canon, or undefined):

| Lens | Finding | Fix |
|---|---|---|
| over-merge | (c)'s "series" clause would collapse whole narrative chains (Gen 22:3, Job 1:20, Matt 21:33, Matt 8:4) — against the canon's own N=3+ cliff | Series limited to verbs under one shared auxiliary/modal; a run of ≥3 independently finite clauses keeps its lines, a bare member joining only the verb before it |
| both | "remnant" undefined: one remnant + "also" (1 Ne 4:21), or a clause's own adjuncts (Exod 13:21), could pass the floor; adverb status unclear (Gen 4:24) | Remnant defined (contrasting argument, adjunct or adverb; not particles, negators, conjunctions, vocatives, inner modifiers); gapping only for a later conjoin |
| atomicity | gapped speech frames (`καὶ πάλιν·`) vs the "frame is not bare" exemption | m38 (Stan): a frame whose speech verb is gapped joins its quotation |
| atomicity | a bare speech verb could stand when its quotation cannot (Matt 17:25 λέγει· / Ναί) | the frame closes only where the words it introduces can stand |
| atomicity | (f): one un-backshifted verb could split indirect speech (1 Ne 16:2) | any backshifted tense or person marks indirect speech, which binds |
| atomicity | (d): Gal 3:10's truncated citation | the restrictive relative travels with the citation |
| atomicity | hortatory δεῦτε / δεῦρο not covered | stays with the clause it opens |
| over-merge | (e) not carried into step 2, the §2.2 Default action, cross-corpus §1.4 step 4 | carried into all three |
| over-merge | M1 definition, tie-breaker and §1.9 still merged on synonymy alone | merge only where a lone member fails §2.1 |
| atomicity | §2.2 still described gapped colons that (a) moved out; condition (ii) dead text | §2.2 opening and conditions (ii)/(iii) rewritten |
| over-merge | glossary banner "amendment pending" stale; forward-closure entry lacked (b)/(c) | updated |

**New questions → Stan (m39–m41):** a bare verb naming a new narrative event (Matt 21:39 καὶ ἀπέκτειναν); single heavy remnants in lists (Gen 45:8; Mark 10:45; up to ~975 live Tanakh lines, an agreement-based upper bound); what v2 prints while a case waits for v3/v4 (Rom 9:16).
