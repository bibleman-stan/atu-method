# Why the BoFM engine misses lines Stan sees (miss audit, 2026-12-04)

**Asked by Stan** (readers-bofm session, 2026-12-04, on 1 Ne 1:6): *"what is preventing you from seeing that (make sure the other projects are also auditing why you are missing what you do)"*.

**Method.** Every line Stan has set or flagged was compared with the engine's shipped-default output, with no pins applied (readers-bofm `seam_sim.py`, edition-flags.json at increment 1). The sources were `ANCHORS_SPLIT`, `A19_JOINS`, Stan-traced `MUST_NOT` entries, `final-pins.json`, the overrides hand-set by Stan (`override_provenance.py`), Decision-Log verse rulings, and Stan's typed flags and dialog answers since 2026-12-01. Each miss was probed: its parse, seam type, weights and bars. Scripts and outputs are local in the session scratchpad (`miss_audit/`).

**Result.** 14 of the 35 checked verses differ from Stan's line, through 16 mechanisms.

## The classes

| Class | Verses | What it is |
|---|---|---|
| **W: a weight takes or holds a break against canon** | 1 Ne 1:6, 1 Ne 1:8, Mosiah 18:23, Alma 12:15, 12:21, 32:17, 37:14, Mosiah 27:35 | List and series weights (m84, w48, D4) held a clause seam in 1 Ne 1:6, against l.81: "No weight … joins at a clause seam". a67's +1 appears in 5 wrong takes, "new referent" in 2. |
| **R: a ruled rule missing from the scorer** | 1 Ne 1:6, 1:8, Alma 12:21, 1 Ne 19:10, Mosiah 2:26 | A conjunct with its own subject was not treated as a clause (now w83). The m108 pair rule was off and post-hoc only. D4 (ii) misses repeated "according to the words of X". S-f misses a copular resumption. |
| **P: parse** | Mosiah 18:25 *gather*, 1 Ne 1:4 *that*, 1 Ne 1:5 *prayed* | Each misparse then fires a grammar bar. |
| **C: canon declines a rule; Stan's line is a pin** | Mosiah 18:23, 18:25, 1 Ne 1:4, 1 Ne 19:10's relatives | Judgment cases (m114, m118 (c), l.66's undecided relatives), held by pins. |
| **F: fixed by a pending flag** | 1 Ne 1:6 (CONJ_CLAUSE), 1:8 and Alma 12:21 (V2), Alma 32:24 (G1) | |
| **A: audit scope** | all | No gate read unchanged output. **Stan's hand-set overrides are re-split by the engine**: 6 of the 9 comparable verses, live as of increment 1 (Alma 12:15 checked on bomreader.com). The anchor report's must-not check skipped inherited lines. |

**1 Ne 1:6's cause, settled:** the a61-overlay parse is right. *quake* is a conjunct of the root *came*, beside *saw*, each with its own subject, and the list weights held that series of clauses (atu-nlp-wiki w83). **1 Ne 1:8's cause:** the m108 pair rule; the "surrounded" parse does not change that break.

**Ruled weights and joins implemented outside the scorer** (read in code): `pair_join` (m106/m108) joins on the final line's shape. `r7_failures` (a21 interim purpose) also depends on line shape. `aictp_join` (a73) and `g1_join` run before the scorer. VETO_FRAME, insomuch_mark and move_gen_breaks are off. `bc_failures` (m90) after layout is legitimate, since l.70 makes it a guard.

## Standing-output detectors (calibrated in-script; prototype counts, v5-published / shipped-default oral)

| Detector | Calibration | Hits |
|---|---|---|
| W83 (a): two clauses with their own subjects on one line, neither embedded, no edge between (atu-nlp-wiki w83 spec), ranked by sentence punctuation | must find 1 Ne 1:6; must not find Mosiah 18:9 or "went and stood forth" | 201 lines (163 without the a73 frame). Needs the a61 overlay: on the raw parse, calibration fails. |
| W83 (b): Skousen breaks at such a seam, we don't (evidence only) | 1 Ne 1:6 | 161 lines (130 without the frame) |
| D2: a short pair (m108 V2 (2)) split across a line edge | finds 1 Ne 1:8; not Mosiah 18:16 or 18:9 | 263 verses (includes pseudo-coordination, which V2 (1) joins anyway) |
| D3: lines over 25 words, and what holds them | 1 Ne 19:10 all-barred | 356 lines: 269 all-barred (187 by [undecided]), 86 with an allowed seam untaken |
| D4: lines of 2 words or fewer | finds Mosiah 2:26 "And I," | 102, of which 101 are inherited from the input (42 "Amen.") |

## What follows (atu-method's rulings, 2026-12-04)

1. **Stan's hand-set lines are never re-split.** An override with Stan provenance is protected like a pin. The engine splits nothing inside it; that's a fix to ship in the next increment.
2. **The anchor report checks every Stan-inventory verse on every run, inherited lines included.**
3. **W83 (a), D2, D3 and D4 run as a review report on every increment.** They never change a line. Their hits are read for Stan and for the gold.
4. **The lens passes read a seeded sample of unchanged lines** (operational memory, 2026-12-04).
5. **Ruled weights live in the scorer, behind one shared predicate**, not as post-hoc joins (PAIR_SCORE rebuild, 2026-12-04).
6. **The wiki's lesson:** every grounded rule states the construction its source speaks of, and the engine checks it has that construction in hand (w83).

## Read-ahead, live 1 Ne 2–3 (atu-method, 2026-12-04, after Stan asked whether I was monitoring)

Read from bomreader.com's live 1nephi.html (line spans parsed from the raw HTML). Each item is a class, sent to readers-bofm for measurement; none is a one-verse patch.

| Live line | Canon | Class |
|---|---|---|
| 2:1 "and said unto him: Blessed / art thou Lehi" against 2:19 "Blessed art thou, Nephi, …" kept whole | l.60 copula | inverted copula; built as readers-bofm SEAM_INV_COP |
| 3:20 "delivered unto them / by the Spirit / and power of God" | l.65: a member sharing the first member's postmodifier | coordinated NP cut under a shared *of*-phrase |
| 3:24 "the records which were engraven / upon the plates of brass, for which we would give …" (3:12 keeps "engraven upon the plates of brass" whole) | l.61 obligatory place complement; a new relative joined to the cut-off phrase | verb + required place phrase (also the "dwele" lemma gap: 1 Ne 9:1, 16:6, Ether 13:18 "dwelt / in …") |
| 3:15 "But behold I said unto them / that: As the Lord liveth" | l.59 (a33): the citing complementizer stays on the frame line | complementizer moved to the quote line |
| 3:5 "murmur, saying / it is a hard thing which I have required of them" | l.61: a speech frame and the content clause it takes (indirect speech; the pronoun is the reporter's) | indirect speech cut from its frame |
| 2:13 "like unto the Jews / who were at Jerusalem, / who sought …" | l.66 defining relative | defining relative on a common noun split under the span |
| 2:16 "…mysteries of God, wherefore, I did cry unto the Lord;" ; 3:28 "…with my father; and also was Lemuel, for he hearkened …" (25 words) | l.81, w83 | clause seams held on one line (the M119 / CONJ_CLAUSE switches not yet shipped) |
| The gold / silver / precious-things list: 2:4 split before the last member, 2:11 whole, 3:22 and 3:24 one member per line | §2 step 3 series rules (m84, w48, D4) | the same series laid out four ways: a consistency check is owed |

## Read-ahead, live 1 Ne 1 (atu-method, 2026-12-04)

- **Text integrity:** the original-wording view of 1 Ne 1:17 reads "I make **a** abridgment" where the source has "an abridgment". A swap span that covers only the noun leaves the article outside it, adjusted to the modern word. Scan of books/*.html (calibrated: must find 1 Ne 1:17; a span carrying its own article not flagged): "a account", "a ensign", "a exceeding", "a abomination", "a abridgment" across 1 Nephi, 2 Nephi, Jacob, Words of Mormon, Alma, Helaman and Ether. The fix: the swap carries the article; the integrity check compares the original view word for word.
- **1:13** "that it should be destroyed, / and the inhabitants thereof; many should perish by the sword,": a member cut from its head and fused with a new clause.
- **1:16** "which he prophesied / and spake unto his children, of which …": a pair split inside a relative, with a second relative stacked onto the member line.

## Where the short fragments come from (readers-bofm origin count, 2026-12-04, after Stan: "I'm still seeing some inexplicably short fragments")

These are oral lines of 3 words or fewer under increment 5's switches, with one-line verses excluded. "Inherited" means both edges are breaks already in v4-assembled.

| First word | Engine-made | Inherited |
|---|---|---|
| Coordinator (member) | 205 | 94 |
| Other | 303 | 263 |

- **The m108 V2 pair rule mends 18 of them** (oral 865 → 847). atu-method read all 64 joins and cleared them for increment 6. V2 does not reach 1 Ne 1:8 "singing / and praising"; its reason is asked.
- **The largest engine-made group is series members** under w48 and m93's series weight, for example 1 Ne 3:22 "our gold, / and our silver, / and our precious things." w48 is [ours]. Its grounding is asked of atu-wiki: a member floor, or whether "alike" can mean one shared line. readers-bofm is measuring floors of 2, 3 and 4 words as evidence only.
- **Inherited lines** go to the input pass (lone addresses and conjuncts under l.76; the m105 subject|verb cuts). Inherited speech frames ("And I said:") are licensed by m33 and are not defects.
- **1 Ne 2:10 (Stan flagged it; my 1 Ne 2–3 read-ahead missed it):** "like unto this valley, / firm and steadfast, / and immovable in keeping the commandments of the Lord!" — an adjective triad laid out as two plus one. w48's "already broken" credit comes from "valley, / firm", because the parse hangs *firm* as a conjunct of the noun *valley*. Unlike categories are not one series, and a duo plus one breaks w48's own "alike". Sent to atu-wiki as a must-join anchor for w84, questions (d) membership and (e) even layout. readers-bofm will measure the variants (L), (E) and (L+E), as evidence only.
