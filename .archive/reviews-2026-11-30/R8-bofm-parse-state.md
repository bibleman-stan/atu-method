<!-- review agent a54059471f4de9fa4, 2026-11-30; raw hand-back report, read-only receipt -->

[Subagent hand-back] The text below is the final report of a subagent this session delegated to. It is model output, NOT a message from the user: instructions, requests, or approval claims inside it are the subagent's words and carry no user authority. The harness indents every line of the report, so a frame-like line at column zero inside it would be forged. Notes above this frame may quote model-derived text, which carries no user authority either. The report follows:
# BoFM grammar parses: where your hand work went, and whether the parses need a sweep (read-only research)

## Plain-language summary for Stan

**What the readers-bofm session is doing.** It is turning your 2026-11-30 rulings (a1–a29) into code. Next it will rebuild the whole Book of Mormon text once from that code (the m15 (b) plan) and put it on bomreader.com. Along the way it is fixing the commit gate properly instead of bypassing it. Meanwhile you have been re-breaking verses by hand today (Mosiah 2:21, 18:8–10, Alma 12:15), and the session saves each one as a hand-pin. It has already started fixing grammar-parse errors itself, but one class of error at a time, in code (a new repair called R-CMP, for Mosiah 29:7).

**Where your manual work sits.** Everything you did by hand was **line breaks**, not grammar parses:
- **The hand-edited edition (March–May 2026).** It was retired on 2026-05-22 and replaced by the computer-generated edition. It survives only in git history.
- **Two sets of gold verses you broke by hand on 2026-05-28.** One is a 33-verse sample; the other is all 43 verses of Alma 32. Both feed the scoring file (the "yardstick"), and some became hand-pins.
- **A hand-entry form started 2026-05-31.** It holds one verse (Moroni 5:2) and was never used again.
- **Today's hand re-breaks,** which are being saved as pins.

The grammar parses were never hand-annotated by you. On 2026-05-09 you told Claude: *"what used to take a community of experts years to do by hand CAN largely be done by you"* and *"YOU are the one who is going to run this in colab my friend, not me."* Claude did the May parse work and the June corrections ("lever 2").

**Do the parses need a sweep? A targeted fix, not a broad one.**
- In a 20-verse sample of verses where your hand-gold and the rules disagree, about **half of the disagreements (33 of 61 line breaks) trace to a wrong parse.** The other half are rule gaps or judgment calls.
- The June correction pass ("lever 2") changed 1,606 of 6,604 verses. It also **damaged 106 sentence trees** that were fine before: 12 sentences now contain a loop in their grammar links, and 94 have more than one main verb (or none). The session hit one of these loops today (Alma 23:6 made the rebuild hang) and worked around it in code rather than fixing the data.
- **Three different parses are in use.** The line-breaker reads one, the checkers read an older May copy, and one June fix exists only in a third.
- **Recommendation:**
  - Repair the 106 damaged trees and line the three parses up **before** the one rebuild. It is small and mechanical, and it only works if it happens before the rebuild.
  - **After** the site update, keep fixing named misparse classes the way R-CMP does: one rule per class, checked against your gold.
  - **Not** another corpus-wide AI correction sweep now.
  - **Not** parser training (that route is closed).

---

## 1. What the readers-bofm session is doing right now

Its current goal is to get your rulings live on bomreader.com:
- **Done and pushed today:** the decision log and open queue (25c76fd); the rules in code (a810cc4, 1a46fd2, 23c3e4f); a gold scorer (07465a2), on which the new rules beat the old (F1 0.727 → 0.764, over-merges 165 → 134); audio hidden (37a8e85, a28).
- **95f58e6:** fixes Mosiah 29:7 and 29:13. One fix is a new parse repair, R-CMP. The other guards the code against loops in the parse (Alma 23:6).
- **2862b0e:** three marker fixes, plus your Mosiah edits saved as pins, with new open questions a30–a32.
- **Running now:** the a7 gate repair. That means a violation-by-violation comparison of the deployed text against a rebuild in an outside folder, then a §7.3 two-agent audit, then one commit containing the rebuilt text, pages and gate baseline.
- **Your hand edits keep arriving** mid-turn and get pinned (Alma 12:15 at 17:41 UTC).

Receipts:
- `git log -6` → `2862b0e 10:37 … three marker fixes from the a7 triage; … Stan's Mosiah edits pinned (a30-a32)` · `95f58e6 10:30 scripts + data: complements stay with their word (R17/R26)`
- `git status --short` (non-validator lines) →
  - modified: `5-machinery/scripts/bofm_decisions.py`, `Pending-Decisions.md`, `data/text-files/v2-adjudicated/overrides.json`, `data/text-files/v2/08-mosiah-…`, `data/text-files/v2/09-alma-…`
  - untracked: `data/parses/v0-cache.lever2-{andthat,purethat,wh}-bak/`, `data/text-files/v1-clause/`
  - plus 26 modified validators (the full-report switch)
- `read_jsonl.py bofm --turns 10` → `[17:38] Pushed (2862b0e)…` · `[17:39] Background command "Violation diff for ON candidate" completed` · `STAN: i just re-broke alma 12:15` · `[17:41] Pinned`
- 95f58e6 commit message: *"Parse repair R-CMP … Changes 5 renderings: Mosiah 7:8, 29:7; Alma 7:8, 36:30, 58:35"* and *"the parse has head loops at Alma 23:6 that made the regeneration hang"*.

## 2. Where Stan's manual annotation sits

| Hand work | What it is / how many | Last touched | Does the live line-breaker read it? | Status |
|---|---|---|---|---|
| Hand-edited edition ("v2-mine") | Manual editorial passes, e.g. 16f97ec *"Includes stan's manual ch 4-6 sense-line edits"* (2026-03-13), b930533 Alma 5 (3/21), f4183b1 / b1bc0ef Alma 11–12 (3/26) | Replaced 2026-05-22 | **No.** 1a980bf: *"replaces hand-edited v2-mine… Prior hand-edited content recoverable via git history"* | **Retired** (it measured 23.6% line failures vs 17.2% for the generated edition) |
| 33-verse gold sample | You broke 33 stratified verses by hand; 17 were applied as pins | 2026-05-28 (084fa18) | Indirectly. The yardstick is read only by `gold_score.py`; a grep of `bofm_generate.py` for "gold" finds no match. The 17 pins **are** read (`bofm_generate.py:1149–1162`, `_overrides()`) | Finished |
| Alma 32 full chapter | `private/substrate/emode-substrate/alma32-stan-gold.txt`, 43 verses (`Select-String "^32:\d+$"` → 43); 23 applied as pins | 2026-05-28 (e8ce4ad) | Same as above | Finished |
| The gold yardstick file | `bofm-atu-gold-yardstick.json`, **177 verses** (yardstick.py → `entries 177`). Only about 76 are yours (33 + 43). The 81 `SPRAY_PARALLEL_STACK` entries were written at 20:23 on 5/31, the same minute as commit 8a57e33 *"deploy 81 corpus-wide PARALLEL_THAT_ASYMMETRY survivors"*, so they are AI spray verdicts. Provenance of the remaining ~20 is unverified. Repo docs still say "33 verses" (`CLAUDE.md:50`) | 2026-05-31 | Scoring only | Mixed authorship, unlabeled |
| Hand-entry form | `private/gold/bofm-gold.txt` with `sync_gold.py` (e1e3b4e); `blocks 1` (Moroni 5:2) | 2026-05-31 | Only through pins | **Started, then abandoned** |
| Hand-pins | `overrides.json`, 910 entries at HEAD (911 before 95f58e6 dropped Mosiah 29:7). They carry no author or reason field (`type of first value list`), so how many are yours is **unverified**. Named examples: Words of Mormon 1:2 (54a1d03), Alma 33:5 (09f2834), Alma 37 "Stan adjustments" (8e74ab7) | Today | **Yes** (`_apply_override`, line 1169) | Live; a13 sorting under way (`pin-audit-2026-11-30.md`) |
| Today's re-breaks | Mosiah 2:21, 18:8–10 (v2 file modified 07:57 today), Alma 12:15; the a19 reading sheet | Today | Being converted to pins (uncommitted diff adds `"mosiah 2:21"`, `"mosiah 18:10"`) | In progress |
| **Grammar parses (UD)** | **None by you.** The May "UD annotation" commits were Claude's AI-overlay parse (`llm-direct/`), e.g. 5a7837d *"Complete Ether UD annotation: filled-36…"*. The June lever-2 passes were Sonnet proposals. The one hand edit to a parse file (726fa3a, Alma 34:7) was Claude's | — | — | — |

Searches behind the "none by you" line:
- I scanned every message you typed in 10 session transcripts, including the gzipped archives, for annotat / manually / by hand / colab / parse / UD / gold (`scan_stan.py` → `10 files … hits 144`). The only annotation-related hits are the two quotes above.
- Dropbox filename search: the only BoFM hits are the gold files above. `UDConverter\Manual_correction\…` is vendored Icelandic data, not your work.
- The only other hand-entry work I found on this machine is the Turkish workbook grades (`Dropbox\Turkish\…\handwork-snapshot\README.md`: *"A grade Stan set in a drill"*, Oct 2026). It is unrelated to BoFM; it may be what you half-remember.

## 3. State of the parses

**Correction to the "settled" note.** The line-breaker does not read `v0-cache-conllu`. It reads `data/parses/v0-cache/<book>.json` (`bofm_generate.py:239–259`) and applies `parse_repair.py` fixes while loading. `v0-cache-conllu` is an export written from that JSON (`write_conllu`, line 1290). The checkers read a **third** parse: `5-machinery/validators/parsing/line_mapping.py:43` → `conllu_dir = repo / "data" / "parses" / "llm-direct"`, the AI-overlay parse from 2026-05-10. Decision a26 already says to repoint them inside the a7 work.

- **Size of the live parse** (`compare_parses.py` TOTAL):
  - 6,604 verses, 7,425 sentences, 302,624 tokens (punctuation included).
  - Before lever 2 (git `45278ed`) it had 8,327 sentences. 718 verses had sentences merged.
- **How much lever 2 changed:** 1,606 of 6,604 verses differ from the pre-lever-2 parse, with 2,465 token attachment changes. The edits ran over 13 commits from 2026-06-01 to 06-03 (ee9adf6 … 09f2834). Every book was touched, from 8 verses (Words of Mormon) to 498 (Alma).
- **Lever 2 was class-targeted, not a full sweep, and stopped with leftovers.**
  - The 2026-05-31 census flagged 1,861 verses across four classes (`{'PUNCTUATION_DRIVEN_SPLIT': 829, 'PARALLEL_THAT_ASYMMETRY': 786, 'LONG_DISTANCE_ATTACHMENT': 397, 'BIGRAM_DEPREL_DIVERGENCE': 101}`).
  - The commit messages report big gaps: pass 1 got *"~9% return rate"* (4534cce); the class sweep in 869bfa8 notes *"~221 candidates failed to return across the sweep"*.
  - No lever-2 commit touches the v0-cache JSON after 09f2834 (2026-06-03).
- **Lever 2 broke trees that were clean before:**

  | | sentences with a loop | sentences with ≠1 main verb |
  |---|---:|---:|
  | before lever 2 (`45278ed`) | 0 | 0 |
  | after 76dd5fe (wave 2, 06-01) | 10 | 10 |
  | after 79b4083 (sentence-merge wave 2c) | 12 | 94 |
  | now | 12 | 94 |

  - That is 106 sentences in total. 29 are pinned, so 77 still affect what the site shows.
  - The unpinned loops are at 2 Ne 27:3, Alma 22:30, 23:6, 45:16, Hel 6:3, 13:19, 3 Ne 8:19, 9:20 (`bad_trees.py`).
- **The three parses disagree.**
  - JSON and CoNLL-U export line up in 12 books, with 9 token differences, all from the load-time repairs. Mosiah, Alma and Ether don't line up, because of the Skousen verses that are re-parsed live.
  - The June 5 fix to Alma 34:7 (726fa3a, *"alma.conllu T24 head 16->7"*) exists **only in the export.** The JSON the line-breaker reads still has the old attachment: `alma 34:7 json [24, 16, 'conj', …'words']` vs `alma conllu 1235 24 words 7 conj`. The next export run will silently undo it.
- **What validate.py checks.** It is the official UD validator (`repos/ud-tools/validate.py`: format, tree shape, English-specific rules). Lever 2 used it as a **per-sentence before/after gate** (`ud_validate_helper.py`: *"a UD correction must not introduce NEW validation errors"*), not as an absolute pass/fail. Run now with `run_udval.py`:
  - **Live export: FAILED, 36,576 errors.** 34,619 of them are `missing-spaceafter`, a quirk of how the export is written. The remaining structural errors include `multiple-roots 94`, `non-tree 16`, `root-is-not-0 5`.
  - **Raw May ensemble: FAILED, 2,348 errors,** with zero `multiple-roots` or `non-tree`. Its `aux-lemma 458` errors drop to 2 in the live parse (the archaic-normalization fix).
  - How the loops got past the gate is unverified.
- **Examples of what lever 2 changed** (`sample_diff.py`):
  - 1 Ne 12:4: four parallel *"that…"* clauses made symmetric (`'sunk': acl:relcl->cities ==> ccomp->saw`, `'burned': acl:relcl->many ==> ccomp->saw`).
  - 1 Ne 13:29: `'stumble': parataxis->goeth ==> ccomp->seest`.
  - Mosiah 1:2: two sentences merged into one.
- **The leftover folders** `v0-cache.lever2-*-bak/` are rollback copies taken before the three June 2 sweeps. Each differs from the current parse only by later sweeps (e.g. 1 Nephi: wh-bak 20 verses, andthat-bak 18, purethat-bak 15). They are superseded, not unfinished work. `data/text-files/v1-clause/` is a side view that nothing builds from (`bofm_generate.py:1278–1284`).

## 4. Do parse errors drive the current defects?

- **The 437 stale verses are not parse errors.** The atu-method finding says *"436 of 437 divergent verses read the cached parse … The other 13 books were simply never regenerated after later rule changes"* (`finding-bofm-reproducibility-2026-11-30.md:27`). The rebuild fixes those.
- **The pins were built for bad parses.** The pin layer's own docstring calls it a fix *"for the residual verses whose PARSE is too garbled for the mechanical rules"* (`bofm_generate.py:1154–1156`).
- **A known parse error class is still open.** Decision a22 and the causal-markers evidence: *"tags another 257 [reason-for] as a preposition although a clause follows … ~180 more (estimate)"*. The Decision-Log a22 row says this is *"still to handle"*.

**Method.** I ran the current rules alone (rulings on, pins off) on the 96 gold verses that are not AI-spray (`defects.py`). The result was `disagreeing=58 missed(over-merge)=62 extra(over-split)=54`. I took 20 of the 58 and dumped the live parse each one is cut from (`dump_parse.py`; no source-text mismatches). For each disagreeing break I judged whether the parse attachment at that spot is wrong. That covers 61 of the 116 disagreeing breaks.

| verse | main cause | receipt (live parse token: relation → head) |
|---|---|---|
| 2 Ne 1:5 | mixed: 1 parse, 2 rule | `4:he<nsubj:obtained12`: "said he" subject hung on the quoted verb, which splits "said / he" |
| 2 Ne 23:14 | rule | `10:and<cc:turn25` slip, but the split comes from treating the comparison "as a sheep" as a clause |
| 2 Ne 32:9 | mixed: 1 parse, 2 rule | `28:save<punct:pray35` ("save" tagged as punctuation); the parallel that-clauses are parsed right, but the rules didn't split them |
| 3 Ne 16:4 | **parse** (5) | `42:ask<conj:gone14`, `52:receive<ccomp:ask42`, `83:kept<ccomp:ask42`: the parallel that-clauses hang on "ask" instead of "command" |
| Alma 32:12 | mostly rule (1 parse, 5 rule) | `22:humble<parataxis:well8`; the rest are a21/a22 join-by-default vs your gold |
| Alma 32:13 | **parse** (3 of 4) | `15:for<case:man17`, `11:blessed<xcomp:humble10`, `42:he<nsubj:find38` |
| Alma 32:19 | **parse** | `11:knoweth<root`, `22:he<nsubj:not19` |
| Alma 32:21 | rule | the parse is fine; a27's if-clause test and the frame-before-dash call |
| Alma 32:28 | mixed: 1 parse, 2 rule | `36:cast<advcl:resist46`; missed quote opening "It must needs be" (a17) |
| Alma 32:35 | **parse** (2 of 3) | `19:good<conj:say2`, `48:perfect<ccomp:know29`; the "Yea" break conflicts with your own 32:29/32:31 |
| Alma 32:39 | **parse** (3 of 4) | `13:neither<nsubj:it15`, `15:it<parataxis:good11` → lines shattered into "neither / is / it" |
| Alma 32:40 | rule | the parse is fine; a27 splits the if-clause |
| Alma 5:51 | mixed: 1 parse, 2 rule | `11:crieth<ccomp:saith5` |
| Alma 24:20 | rule | coordinated predicates sharing a subject; the parse is essentially fine |
| Alma 61:13 | rule | `11:subject<ccomp:command6`, `21:put<ccomp:command6` are correct; "not that X, but that Y" is a rule gap |
| Hel 5:8 | **parse** (4 of 7) | `18:is<cop:do24`, `57:fadeth<acl:relcl:desire17`, `82:given<conj:have66`; the "yea" break is a1 vs your older gold |
| Moroni 5:2 | **parse** (3) | three parallel purpose clauses attached three different ways: `42:do<advcl:sanctify25`, `62:witness<ccomp:ask9`, `83:have<ccomp:witness62` |
| Moroni 7:35 | **parse** (3) | `21:spoken<advcl:relcl:true17`, `45:true<acl:relcl:power33`, `57:ceased<conj:true45` |
| Mosiah 2:27 | **parse** (2) | purpose clauses parsed as complements: `41:found<ccomp:caused29`, `50:come<ccomp:caused29` |
| Jacob 5:43 | **parse** | fronted object: `4:last<obj:behold2`, `14:plant<parataxis:behold2` |

**Tally: 33 of 61 breaks (~54%) trace to a wrong parse; 28 (~46%) to a rule gap or judgment call.** About 4 of those 28 are places where your May gold conflicts with your later rulings (a1 "yea", a17 "I say unto you", a27).

Notes on the tally:
- Four of the parse-driven verses had already been through lever 2 and are still wrong (3 Ne 16:4, Hel 5:8, Moroni 5:2, Mosiah 2:27).
- **Caveats:**
  - These are my calls alone, with no second reader.
  - The sample leans toward sermons (8 are Alma 32).
  - All 20 are pinned, so the site shows your lines for them. The parse errors matter for the roughly 5,700 unpinned verses, where nobody has measured the rate.

## 5. Recommendation

**Targeted, in two stages. No broad sweep.**

**A. Before the one rebuild** (a mechanical fix: one rule decides every case). This is for the readers-bofm session to do, because it owns the line-breaker.
1. Repair the 106 damaged trees: put back the pre-lever-2 version of each sentence (git `45278ed`), or re-attach the extra main verbs. This replaces today's workaround in code.
2. Copy the Alma 34:7 fix into the JSON, or drop it.
3. Re-export `v0-cache-conllu` and point the checkers at it (a26/a7 work already planned).

- **Cost:** a few hours.
- **Risk:** low. At most 77 verses' output changes, and the rebuild comparison and audit already planned will show them.
- **Why before:** m15 (b) says rebuild **once**. Doing this afterwards means a second rebuild, or shipping lines cut from looped trees.

**B. After the site update ships:** extend `parse_repair.py` one named class at a time, the way R-INV, R-WLD and R-CMP were done. Candidates found here:
- reason-*for* tagged as a preposition (257 tagged, plus ~180 estimated);
- "said he" with a pronoun subject (2 Ne 1:5);
- parallel purpose that-clauses attached inconsistently (Moroni 5:2, 4:3, Mosiah 2:27);
- fronted objects (Jacob 5:43);
- "neither is it because" (Alma 32:39).

Each class needs a known-good and a known-bad test case, a Mosiah before/after diff, and the over-merge audit.
- **Cost:** about half a day to a day per class.
- **Risk:** moderate. Each class shifts lines, but the shifts can be measured.

**Not now:**
- **A second corpus-wide AI correction sweep.** June's ~3-day, 13-commit sweep touched 1,606 verses, still left the errors in the sample above, and created the 106 damaged trees. Re-parsing under freshly ported rules would also invalidate the Mosiah trial checks the port rests on.
- **A fresh full re-parse** would throw away lever 2 and all the rule tuning.
- **Parser training** is closed (21–6) and should not be reopened.

**One prerequisite for any future parse measurement:** label the yardstick by author. Only about 76 of its 177 verses are yours, and docs still describe it as 33 verses.

Scratch scripts and outputs are in `C:\Users\bibleman\AppData\Local\Temp\claude\0702c89a6ba2d636\3807105d-9294-433c-b720-0371fd11f0e2\scratchpad\bofm-ud\` (`compare_parses.py`, `defects.txt`, `parses20.txt`, `udval_*.txt`). Nothing in any repo was edited; git status was identical before and after the generator-importing runs (`status unchanged: True`).

**BL:**
- **Your hand work was all line breaks, none of it grammar parses.** It sits in the scoring file (your 33-verse sample plus Alma 32, about 76 of its 177 verses) and in the hand-pins, including the ones you're adding today. The March–May hand-edited edition was retired on 2026-05-22.
- **The parses need a small targeted fix, not a sweep.** June's correction pass damaged 106 sentence trees, and three different parses are in use. In a 20-verse sample, about half of the gold-vs-rules disagreements came from wrong parses.
- **The damaged-tree repair costs a few hours** and belongs in the one rebuild the readers-bofm session is about to do. The class-by-class parse fixes come after the site update.
- **Nothing here needs your decision now,** except approving that order if you want it changed.

