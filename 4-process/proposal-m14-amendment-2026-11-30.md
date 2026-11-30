# Proposal — the m14 §2 amendment (framework §1–§2)

**Status: DRAFT for §7.3 audit, then Stan's ratification.** Nothing here is in `1-method/framework.md` yet. This is m31's commit 2. Commit 1, the relocation, landed as `df42567` and `4923b20`.

**What it implements:**
- **m14 (b)** — grammar licenses, the test guards, a read-aloud test activates, outside witnesses measure.
- **m9** — the §1 NOT-list rewording.
- **m27** — cues may activate, never license.
- **m33 (a)** — quote-status counts only when shown by a deictic shift; plus how far readers-bofm a33 (scripture citation) should carry across corpora.
- **m1** — shared subject and modal restoration.
- **readers-bofm a5** — length is a detector only.
- **The wording defects** the 2026-11-30 reviews and Stan's vault notes found (R1, R2, R7; framework notes 9–11).

**Re-adjudication obligation (m12):** every rule derived under the old "sole arbiter" lens is owed a re-audit under this one. That is the audit below, plus the m22 case stamps once m22 exists.

---

## A. Proposed text

### §1 Purpose — NOT-list (m9, m27)

*Current, lines 16–17:* "Produce typography or oral-delivery markup" · "Reveal rhetorical parallelism (separate scholarly layer; may overlap but is not the target)"

*Proposed:*
- Produce typography or oral-delivery markup (pause marks, emphasis).
- Treat rhetoric, prosody or the sound of the text as a **licence** for a break. Rhetorical figures (parallelism, chiasm) and read-aloud cues may help decide which grammatically licensed breaks to *take* (§2, step 3). They never create a break that grammar does not license (m27).

### §2 opening — the criterion in four steps (m14 (b))

*Proposed (replaces lines 22–27; keeps footnote 1):*

> A line is a legitimate ATU when a break at each of its edges is **licensed, guarded and taken**. The unit is the **atomic _thought_ unit**, not the atomic predication[^1]; grammar is the evidence, not the definition.
>
> 1. **Grammar licenses** where a break *may* fall: between clauses (main or subordinate), before an interjection or a form of address, and at the explicit author markers of §2.2.
> 2. **The bidirectional test guards** (§2.1). A licensed break may be taken only if neither resulting line is left a stranded fragment.
> 3. **A read-aloud test activates.** Among the breaks that are licensed and guarded, it decides which to *take*: does the line read as one complete unit before the next is needed? Rhetorical and prosodic cues act here, and only here (m27). Per-corpus canons state their activation defaults. For example, BoFM reason and purpose clauses join their main clause by default and split only for a named structural reason (readers-bofm a21–a23, a27).
> 4. **Outside witnesses measure.** Success is judged against witnesses not derived from these rules: Skousen's lineation, the te'amim, the gold yardstick. It is never judged against the apparatus's own output.
>
> **Line length is a detector only.** It ranks lines for a closer look and never places a break by itself (readers-bofm a5). **Default: KEEP-AS-IS** — a break is taken only when it is licensed (1), guarded (2) and activated (3).

### §2.1 — changes inside the test

| # | Where | Change | Source |
|---|---|---|---|
| 1 | Forward closure, ellipsis sentence | Add: *"and a shared subject and modal carried from the immediately prior clause may be restored, as a gapped verb may."* | m1 |
| 2 | Line 37 | "A break … is licensed if and only if both lines independently satisfy these two conditions" → "A grammatically licensed break **may be taken only if** both lines independently satisfy these two conditions". | m14 (b); Stan's note 8 |
| 3 | Asymmetry, anaphoric failure | "deictic demonstratives" → "**anaphoric** demonstratives (deictic pointing to the speech situation does not fail)" | R2 G7; note 9 |
| 4 | Cataphoric carve-out (line 42) | Delete `ἀμὴν λέγω ὑμῖν` from the frames that *stand*: line 44 and readers-bofm a17 bind it. | R1 C1; R2 G11 |
| 5 | Line 42 | Delete "parataxis" as a signal to stand (line 52 makes it equivalent to `ccomp`); the deixis test is the discriminator. Also glossary line 22. | R1 C2 |
| 6 | Quote-status paragraph (line 46) | Replace "Quote-status has no independent force — only the bidirectional test decides" with **m33 (a)**: *"Quote-status is not sufficient by itself; it counts when a deictic shift shows it — the quoted words have their own 'I', 'you', 'here', 'now'."* — plus the **a33 question** (open item **Q2**). | m33; a33 |
| 7 | Restrictive relatives (line 48) | Drop "Universal across …"; restrictiveness is semantic and judged per instance, not by relativizer (Quirk §17.3, §17.21 gradient; Joüon §158a — אֲשֶׁר marks both kinds). | R2 G14 |
| 8 | Punctuation paragraph (line 52) | Add one sentence: *the te'amim and Skousen's lines are barred as licensors but admitted as **outside witnesses** (step 4) — they measure, they never decide.* | m14 (b) |

### §2.2 — explicit-marker license

| # | Change | Source |
|---|---|---|
| 9 | Registry condition (ii): readers-bofm **a1** replaces it for BoFM (a verbless *yea*-amplifier starts a new line). Either restate (ii) to admit a verbless amplifier as a marker-licensed break, or keep (ii) cross-corpus and record a1 as a BoFM registry entry. **Open item Q3.** | a1; R3 G7 |
| 10 | "Clause-level connectives … English 'for' … already pass (A)" — reconcile with item 3 and Q1. | R2 G25 |

### §3 and the petucha line (outside §2, same amendment)

| # | Change | Source |
|---|---|---|
| 11 | Cross-verse continuity: "never merge across an explicit **author-placed** break" → "never merge across a **scribal paragraph break** (petucha / setuma …), honoured by policy" — Tov 2000 pp. 323, 336: such divisions are scribal and *"necessarily subjective and impressionistic."* | R7; claim inventory #32 |

---

## B. Open items that need Stan's ruling (the audit will also test them)

**Q1 — one rule for causal connectives.** Today the text contradicts itself:
- §2.1 says causal כִּי and "therefore" / לָכֵן / עַל־כֵּן **fail** backward containment.
- §2.2 says *for* and γάρ **pass**, though they are their translation equivalents.
- BoFM a21–a23 make reason clauses **join by default**.

*Recommendation:* the connective itself is not an anaphor. A reason clause (because / for / causal כִּי / γάρ) is a subordinate clause: grammar licenses a break before it, the guard passes it (it has its own predication), and activation decides — joining by default per corpus. Only an anaphoric **pro-form** whose antecedent is *not* the immediately prior line fails backward containment; "therefore" pointing at the line just before passes by chain-continuity.

**Q2 — does a33 (scripture citation counts as quotation) go cross-corpus?** It would cover GNT "it is written", "Moses saith", "as the prophet says".

*Recommendation:* yes, as a narrow, closed condition — *a speech or writing verb whose subject is a named scripture, prophet or "it is written" marks the cited words as a quotation even without a deictic shift*. Every corpus has this frame.

**Q3 — registry condition (ii) vs a1** (item 9).

*Recommendation:* keep (ii) cross-corpus and record the *yea*-amplifier as a BoFM registry entry, with a1 as its warrant. Rewriting (ii) for every corpus on one corpus's evidence is a scope widening with no cross-corpus evidence (§7.3 #11).

**Q4 — rename the §2.1 / §2.2 headings?** "(primary criterion)" / "(secondary criterion)" are wrong under m14 (b), but many links use the exact heading text.

*Recommendation:* rename them to "§2.1 The bidirectional test (the guard)" and "§2.2 The explicit-marker license (a grammatical licence)". Repoint every anchor with one scripted pass, following `repoint-paths-safely`: the pointer checker's broken-anchor count must stay 0, and the files-scanned count must not drop.

---

## C. §7.3 audit plan

Triggers: #1 (new named sub-clauses: the four-step criterion), #5 (scope changes: restrictive relatives, the registry), #9 (no), #11 (a1 / a33 are BoFM-derived).

**Two adversarial lenses, in parallel:**
- **Over-merge** — does any change let two thoughts sit on one line where the current text would split them?
- **Atomicity** — does any change split a single thought?

Each lens runs against the anchor cases: Mosiah 27:35, 1 Ne 11:1, Alma 33:1, Alma 32:17, 1 Ne 3:4, Gen 22:2, Rom 8:16 / 9:17, Gal 3:8, Alma 12:21, and the Mosiah trial verses. Survivors go to Stan with the open items; nothing lands in canon before his ruling.
