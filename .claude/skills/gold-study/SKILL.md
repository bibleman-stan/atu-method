---
name: gold-study
description: Read Stan's line readings from the gold-study record instead of searching chat transcripts. Use before saying what Stan thinks about how a Book of Mormon verse should be lined, before proposing or reviewing any verse-level layout change, before citing Stan on a verse, when a gold chapter is committed or frozen, or when asked about the gold study's state, ledger, scores or back end.
---

# Gold study: where Stan's verse readings live

Stan (2026-12-14): his feedback should not live "scatter-shot thru various claude chat jsonl records". The gold-study record is the single place for it. Design and rulings: `2-evidence/gold-study-build-plan-2026-12-13.md`, "Back end".

## Read it

```
py -3 -I 5-machinery/scripts/gold_ledger.py
```

No arguments are needed. The folder locations come from `~/.gold-study.json`, which is machine-local and in no repository. Never write those paths into a tracked file.

The command takes a snapshot first, so every read is also recorded in the change history. It then writes `ledger.md` in the private gold folder (`"gold"` in the config). Read that file. It holds:
- a chapter table with the split and whether the chapter binds;
- for each committed verse: Stan's lines, reason, note, unsure (`?`) and "awaits more" marks, the difference from the published lines, and his earlier word.

To refresh the earlier word from the latest session records, run `py -3 -I 5-machinery/scripts/gold_earlier_word.py` with no arguments.

Two more builders write private files in the gold folder. Neither takes arguments. **No scheduled task runs any of these** (Stan, 2026-12-15: "i don't want you doing more automated hourly checks on things; that's a resource drain on my machine, and changes will only happen when i'm already flagging them for you"). The `gold-study-snapshot` Windows task is disabled; never re-enable it or create another. Run the builders by hand when Stan flags a change (a freeze, an answer, a revision): `gold_snapshot.py`, then `gold_challenges.py`, `gold_patterns.py`, `gold_commentary.py`, `gold_ledger.py`.
- `gold_challenges.py` writes `method-challenges.md`: where Stan's frozen gold breaks a canon anchor or a ruled case. Stan answers on the page. An answer he gives in a session goes in `backend/answers-relayed.json`, but only after his words are verified in that session's transcript.
- `gold_patterns.py` writes `patterns-and-extrapolations.md` (Stan, 2026-12-14). It is the meta-analysis of what he tends to do: per construction, his break rate beside the engine, Skousen and Parry (counts only). A tendency is stated as a candidate rule with a length check: a pattern that appears only past 6 words is a candidate weight, not a rule. Fewer than 10 departures from the engine makes it provisional. Pattern IDs (p1 …) are permanent. Grounding in scholarship is the wiki's to judge, in `backend/grounding-atu-wiki.json`. A tendency is never a ruling.
- `gold_commentary.py` writes `commentary/<chapter>.md` (m195 (a), private tier). It is the verse-by-verse commentary: per verse, Stan's lines, how he got there from the lines he started from, his reasons, and every contested gap with its construction, the witnesses as yes/no, the 1830 punctuation, any challenge and his answer, and the wiki's grounding. Its rule line says "rule trace pending" until build plan (a) exists. The public tier comes later; m196 (open) decides whether his reasons appear there.
- **All four builders withhold a verse that awaits Stan's blind retest** (`retest_pending`, `withhold` in `gold_snapshot.py`; w304 (2)(a)). Showing its lines, or a note that names it, voids the retest. Agents may read it; Stan's pages may not show it. Run all four by hand when Stan flags a change (no scheduled task, Stan 2026-12-15). Four draws were exposed before this existed (1 Ne 1:1, 1:12, 1:18, 3:3); under w323 they stay held and are retested, but leave the you-vs-you κ. Any self-κ reads `backend/retest-exposed-atu-wiki.json` for them, matching on ref plus the draw's `version` (w323 audit, atu-nlp-wiki 8adb829): a later draw of the same verse, made at a refreeze, is blind again and counts (1 Ne 3:3's version-2 draw); an entry with no version covers every draw of its ref. The builders still withhold them.

## What binds

- **Witnesses are a check, never a reason** (Stan, typed in the wiki session 2026-12-14: "i don't refer to skousen/etc. to make my decisions, and only lightly compare afterward"). No page, recommendation or message to Stan presents Skousen, Parry or the 1830 text as the reason for an option. Lead with the rule, its ground and his own lines.
- **w314:** only line judgments from the gold apparatus bind. Chat remarks are earlier word, a witness, never a ruling.
- **A dev chapter binds when frozen, a test chapter after its one score** (w304 (1)(a)). The frozen copy (`S.sections`, and the `frozen/` file) is the binding version. A revision after the freeze does not bind until Stan freezes again.
- **w317 (a):** frozen gold stands on the reader until a line is reopened by one of four conditions:
  1. his blind retest disagrees;
  2. the line breaks a ruled rule (w314 (2));
  3. a later class ruling fitted from aggregated gold covers it;
  4. a misreading.

  A reopened line goes back to him as a question in `backend/replies-atu-method.json`. It changes only when he freezes again.
- Gold never rewrites a rule by itself and is never an engine input. Act on it as a class through the usual gate, never one verse at a time.

## Never

- **Never read a sealed test chapter.** The history's `sealed/` folder and any test chapter without a whole score file under `backend/scores/` (see `gold_snapshot.scored`) stay unread, by agents and by scripts that print (w304). The ledger shows them as counts only.
- **Never score a test chapter more than once, or from a copy.** readers-bofm's `gold_study_score.py` writes one w304 score per test chapter, against its pass-1 v1 freeze. Running it on a copy of the gold folder prints a κ the record never sees, and that is a second look at held-out data. Later engines get comparison scores, labeled as such, never a second w304 score.
- **Never show Stan's earlier word for a verse he hasn't committed** (the page blinds it the same way).
- **Never label anything "your words" unless he typed it.** Pasted blocks are pointers. Rulings that only cite the verse are "ruled class". Delegated rulings are "delegated (Claude's)".
- **Never write the state file.** The page is its only writer. Sessions write only their own `backend/` files, in the page's formats:
  - `earlier-<repo>.json`: `{writer, version, data: {ref: [{kind, text, src}]}}`
  - `replies-<repo>.json`: `{writer, version, data: [{id, ref, from, asked, text, question}]}`

  Each is written to a temporary file and then replaced.
