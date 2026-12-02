# Finding — the live LXX projection (Exodus–Malachi) breaks lines in the wrong place

**Measured 2026-12-02 at readers-lxx@550a37d** (live layer `data/text-files/v1.5/grk/`, deployed 2026-05-30 in b655507). Decision m70 (the five spot checks); the choice it raises is m85.

## What the five spot checks found

The Greek is **token-exact** in every sample: each verse's published words equal the CenterBLC Rahlfs-1935 source (`private/substrate/centerblc-lxx/tf/1935/`), in order. The **line breaks** are the problem.

| Sample | Verdict | Flagged lines |
|---|---|---|
| Exodus 14 (Pentateuch; README expected "solid") | POOR | 46 / 104 (~44%) |
| 2 Kings (4 Kgdms) 5 | POOR | ~49 / 133 (~37%) |
| Jeremiah 38 (LXX numbering = MT 31) | POOR | ~54 / 69 (~78%); vv. 25–40 one line per verse |
| Daniel 3:24–90 | acceptable with defects | 7 / 67 verses fragmented; ~50 / 67 one long line holding 2–3 clauses |
| Psalms 1 and 50 | *(pending)* | |

The defects are mostly lines that end on a word that cannot end a clause (καί, δέ, ὅτι, an article, a preposition), with the next line starting mid-phrase. Example, Exod 14:15 as published:

    εἶπεν δὲ κύριος πρὸς Μωυσῆν τί
    βοᾷς πρός με λάλησον
    τοῖς υἱοῖς Ισραηλ καὶ
    ἀναζευξάτωσαν

Other gaps found: there is no Brenton English for Daniel or Esther in `eng-brenton/`; Brenton is one line per verse everywhere, so it never aligns line by line; the English carries raw USFM markup (`\add`, `\f`).

## The whole corpus, measured

The share of lines inside a verse that end on such a word (script calibrated on both poles; the control is Genesis + Ruth, published from gold syntax):

| | Rate |
|---|---|
| Genesis + Ruth, live (gold syntax) | 1.6% |
| 37 projected books, live | 12.7% (5,153 / 40,553) |
| Exodus / Psalms / Jeremiah / Daniel, live | 22.1% / 31.8% / 16.3% / 17.1% |

## Cause: a counting bug, observed

`readers-lxx/5-machinery/scripts/pipeline.py` `project_verse` (lines 572–646) gives each CATSS alignment line the next `len(lxx_tokens)` CenterBLC words **by count**. Its docstring promises a match on the Greek surface form, but the code does not do one. `tokenize_catss_lxx` (line 208) keeps CATSS marker-only tokens as words, because its filter covers `?*[]()` and not `^`. Probe on Exod 14:15: CATSS writes the first line `EI)=PEN ^ DE\`, so the `^` takes a word's place, and every later line gets the Greek one word early:

    CATSS 'YHWH' / 'KU/RIOS'  -> given: πρὸς
    CATSS 'M$H'  / 'MWUSH=N'  -> given: τί
    CATSS 'DBR'  / 'LA/LHSON' -> given: τοῖς
    CATSS lxx tokens: 16   Rahlfs words: 15

**7,648 of 26,183 CATSS verses (29%)** hold such a token (`^` 3,680; `^^^` 868; bracketed numbers like `[36]` about 1,000 each).

## What a fix would buy, simulated (scratch only, nothing written to the repo)

Re-running `pipeline_scale.py` unchanged reproduces the live rate exactly (5,153 / 40,553), so the live text is this projection's output. With both CATSS tokenizers dropping tokens that have no letters:

| | Live | Fixed |
|---|---|---|
| Exodus | 22.1% | 9.5% |
| 2 Kings | 7.7% | 7.1% |
| Psalms | 31.8% | 29.5% |
| Jeremiah | 16.3% | 16.9% |
| Daniel | 17.1% | 14.6% |
| 37 books | 12.7% | 10.3% |
| Genesis + Ruth through the projection | — | 9.7% (gold syntax: 1.6%) |

The fix is real but partial. Psalms and Jeremiah do not improve: their problems are numbering and order, since no MT↔LXX numbering table exists (README :207). Even fixed, projection is about six times worse than gold syntax on the same books. The rest comes from counting rather than matching words, and from taking a CATSS line's clause from its first MT word.

## What shipped (m85, readers-lxx e089e63, live 2026-12-02)

Psalms came in last: Ps 1 was acceptable with defects, Ps 50 POOR. The fix was then re-read on all five samples. For the Hebrew side, the filter had to keep Michigan-Claremont consonants such as `$`, `#`, `(` and `)`: `)$` "fire" is a word.

| Sample | Fixed vs live |
|---|---|
| Exodus 14 | better: 28 vs ~57 lines flagged on one reader's criteria; no new over-merge, one mild merge (14:13) |
| 2 Kings 5 | better: 59 vs ~68; no regression |
| Daniel 3:24–90 | same or marginally better |
| Psalm 1 | identical |
| Psalm 50 | **worse**: 84% vs 73% flagged; new two-clause lines in 50:6, 50:11, 50:13, 50:17, 50:20 |
| Jeremiah 38 | **worse**: about a dozen verses regress |

So the fix shipped only to the 22 books whose rate dropped by more than 0.2 points. Psalms, Jeremiah, Proverbs and Daniel (numbering-divergent), Ezra, Lamentations, Jonah and Micah (rate rose) and seven unchanged books stay as deployed on 2026-05-30. Every projected book now opens with a note that its breaks are a rough projection. The live site was fetched: the new cache version, the note on Exodus and not on Genesis, and Exod 14:15 now `εἶπεν δὲ κύριος πρὸς Μωυσῆν / τί βοᾷς πρός με / λάλησον τοῖς υἱοῖς Ισραηλ / καὶ ἀναζευξάτωσαν`.

## What this does not settle

The rate is a detector, not a verdict: a line ending on καί is sometimes a style choice. The verdicts above are from reading. LXX clause syntax is a **parked** route (atu-settled-routes), so this finding does not reopen it.
