# Finding — BoFM parse state: Stan's hand work, the three parses, and 106 damaged trees

**Measured at:** `readers-bofm@2862b0e` — `data/parses/v0-cache`

**Date:** 2026-11-30. Asked by Stan: *"it begs the question whether the UD/parsings need a broader sweep/fix; it seems like i remember at one point i was manually annotating/updating — get me some clarity on where that sits."* Researched read-only by a sub-agent (raw report with every receipt: `.archive/reviews-2026-11-30/R8-bofm-parse-state.md`); the two load-bearing claims below were **re-derived independently by Claude** before filing.

## Answer

**Stan's hand work was all line breaks, never grammar parses.**
- The hand-edited edition (`v2-mine`, March–May 2026) was retired on 2026-05-22 and survives only in git history.
- His gold verses are the 33-verse stratified sample plus all 43 verses of Alma 32, both from 2026-05-28. They live in the yardstick and in hand-pins.
- A hand-entry form was started on 2026-05-31; it holds one verse, Moroni 5:2.
- Today's re-breaks are being saved as pins by the readers-bofm session.
- The parses themselves were Claude's work: the May AI-overlay parse, and the June "lever 2" corrections. On 2026-05-09 Stan said *"YOU are the one who is going to run this in colab my friend, not me."*

**The parses need a targeted fix, not a broad sweep.**

## Verified this turn (independently of the sub-agent)

1. **Which parse the line-breaker reads.** `bofm_generate.py` loads `data/parses/v0-cache/<book>.json`; `CACHE_DIR` is `REPO / "data" / "parses" / "v0-cache"` and the file is read with `json.loads(cache.read_text(...))`. It applies `parse_repair.py` fixes at load time. `data/parses/v0-cache-conllu/` is that JSON's **export**, written by `write_conllu` (line 1290). The checkers read a third parse, `data/parses/llm-direct/` (`validators/parsing/line_mapping.py`); decision a26 already plans to repoint them. *(This corrects atu-method's CLAUDE.md "settled" line, which named the export as the live parse.)*
2. **Damaged trees.** Independent checker, calibrated on a planted loop, a planted double root and a clean tree: **7,425 sentences; 12 contain a loop; 94 have more than one root, or none.** The sub-agent traced these to the June lever-2 waves; its count before lever 2 (`45278ed`) is 0 and 0.

## Reported by the sub-agent (receipts in the raw report; not re-derived here)

- **Lever 2** changed 1,606 of 6,604 verses (2,465 attachments) over 13 commits between 2026-06-01 and 06-03. It was class-targeted, and it stopped with leftovers (one pass had a "~9% return rate"; another reported "~221 candidates failed to return").
- **Of the 106 damaged sentences, 29 are pinned**, so 77 still affect the site. Today a loop at Alma 23:6 hung the regeneration, and the readers-bofm session worked around it in code.
- **A fix stranded in the export.** The 2026-06-05 Alma 34:7 fix exists only in the CoNLL-U export, not in the JSON the line-breaker reads, so the next export will undo it.
- **Parse error is roughly half of the gold disagreements.** On a 20-verse sample of gold-vs-rules disagreements, 33 of 61 breaks (~54%) trace to a wrong parse; the rest are rule gaps or judgment calls. This is one reader's call, with no second judge, and the sample leans toward sermons.
- **The 437 stale verses are not parse errors.** They are books not regenerated after later rule changes; the rebuild fixes them.
- **The yardstick is mixed and unlabeled.** It has 177 verses, of which about 76 are Stan's. The 81 `SPRAY_PARALLEL_STACK` entries are AI verdicts, and none of it is labelled by author.

## Recommendation

**A — before the one rebuild (m15 (b)).** This is the readers-bofm session's work, since it owns the line-breaker.
1. Repair the 106 trees: restore each sentence's pre-lever-2 version from `45278ed`, or re-attach its extra roots.
2. Carry the Alma 34:7 fix into the JSON. *(Done 2026-11-30, `readers-bofm@1214e48`: token 24 "words" → head 7 in `v0-cache/alma.json`; the re-export reproduces it; rendered text unchanged.)*
3. Re-export `v0-cache-conllu` and point the checkers at it (a26). *(Export brought level with the live parse and committed in the same commit.)*

This takes hours and is low-risk: the planned rebuild comparison and §7.3 audit will show every changed verse. It has to happen before the rebuild because m15 (b) says rebuild **once**.

**B — after the site update.** Extend `parse_repair.py` one named misparse class at a time, as R-INV, R-WLD and R-CMP were done. Candidates:
- reason-*for* tagged as a preposition (a22's open item);
- "said he" with a pronoun subject;
- parallel purpose *that*-clauses attached inconsistently;
- fronted objects;
- "neither is it because".

Each class needs a known-good and a known-bad case and the over-merge audit.

**Not now:**
- a second corpus-wide AI correction sweep;
- a fresh full re-parse;
- parser training (closed, 21–6).

**Prerequisite for any parse measurement:** label the yardstick by author.

## Status — later the same day (readers-bofm `7041a6d`)

Recommendation A was carried out before the one-time regeneration: **12 head loops reverted** to `45278ed` by character position; **55 continuous multi-root merges split** back into their sentences (rendering-neutral); **40 interleaved multi-root sentences left as they are** — every repair tried (root→parataxis, cut at old boundaries, restore old sentences whole) merged lines (e.g. 3 Ne 13:25, Mosiah 20:25, Ether 14:17), and they render correctly today. **Not done:** the Alma 34:7 fix into the JSON, and the CoNLL-U re-export (no consumer reads it for output; validators still read `llm-direct/`, a26). Reported by the readers-bofm session; the regeneration commit message states the same counts.
