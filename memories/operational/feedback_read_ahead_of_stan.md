---
name: feedback-read-ahead-of-stan
description: Monitoring BoFM is proactive. Read the live text ahead of where Stan is reading, find defect classes and inconsistencies, and rule them before he flags them. Don't only audit what readers-bofm changes
metadata:
  type: feedback
---

My job on bomreader.com is proactive: monitoring, coherence, consistency, rule enhancement. Waiting for Stan's flags and readers-bofm's pings is not enough.

**Why:** Stan, 2026-12-04: *"It's your job to be monitoring BofM reader, ensuring coherence and consistency, looking for ways to enhance the rules, etc. are you doing so?"* The honest answer was "only partly". Every verse he flagged that day (1 Ne 1:6, 1:8, 1:14, 1:19, 2:3) came from him. My lens audits read only what a switch changes. When I first read ahead in the live 1 Ne 2–3, I found about eight defect classes in two chapters. They included the same construction laid out inconsistently: "Blessed / art thou Lehi" in 2:1 against "Blessed art thou, Nephi" kept whole in 2:19, and one gold/silver/precious-things list in four layouts across 2:4, 2:11, 3:22 and 3:24.

**How to apply:**
- **Every session:** read the next chapters of the live site (fetch the book HTML and parse the `class="line"` spans robustly, since nested punct spans hide text) ahead of where Stan's flags are. Classify what is wrong against framework bars, verify it in the raw HTML, and send the classes, never single verses, to readers-bofm.
- **Every increment:** run the standing detectors myself and add a consistency check (the same construction or phrase laid out differently).
- **Every lens:** keep the unchanged sample.
- **Filing:** findings go into `2-evidence/miss-audit-bofm-*.md`.

**Supervising readers-bofm is part of the job** (Stan, 2026-12-04, the same day: *"I'm seeing a few spot check issues that I feel you should have caught; you're also responsible to make sure the readers BofM Claude is making smart choices"*). Read its replies to Stan and its dialogs in its JSONL, not only its pings to me. The rules I set that day:
- **A new switch needs three things:** a must-not calibration case, a reach scan of every site its condition fires on, and both bands reported.
- **Never tell Stan "fixed" before both lenses clear it.**
- **A question to Stan** carries one marked recommendation and cites canon exactly, and its options are thought through before it is asked. That day 1 Ne 1:19 needed two dialogs in ten minutes.
- **A grounding question goes to atu-wiki** before it becomes a menu for Stan.

**Check ruled against shipped every session.** Compare edition-flags.json with the Decision-Log and the cleared-switch list. The m108 V2 pair rule was ruled and audited on 2026-12-03, yet on 12-04 Stan was still seeing its fragments ("still seeing some inexplicably short fragments"). It had sat unshipped while newer work went first. A ruled fix that isn't live is the first thing to ship.

**This is now mechanical, because the rule above failed.** Stan, 2026-12-04, the same day the rule was written: *"It was audited and cleared, then left out of the batches - that's an unacceptable failure in your core duty"*. The full count was 13 cleared switches never shipped, not one: V2, BARE_AUX, DASH_SPLIT, QUOTE, INSOMUCH_MARK, INSOMUCH_SPLIT, the CANDS subset, PURPOSE_EXEMPT, FRAME_FUTURE, VETO_FRAME, ep1, G1 and COMPOUND_SUB. Increment 1 took 9 of the cleared switches, and nobody kept a list of the rest.
- **Every clearance I send is entered the same turn** in `2-evidence/bofm-cleared-switches.json` with its ship value.
- `5-machinery/scripts/cleared_vs_shipped.py` compares that ledger with readers-bofm HEAD's edition-flags.json. It is calibrated in-script, and loop_health runs it first at every session start.
- **The same day's second gap: inherited breaks.** Stan: *"The engine never removes those, so lines your rules forbid are still live - how is this possible when it's your job to make sure they don't happen"*. The engine tests only the breaks it adds or moves, and no gate read the published output against the bars. I knew this from the morning's miss audit (101 of 102 two-word lines inherited) and queued it behind other work. **A live line the canon forbids is a defect now, not a queue item.** The enforcement is readers-bofm's `bar_gate.py`: every published break is tested by `score()`, a rise blocks the publish, and the count only falls. Run it myself each session once it exists.
- **Every Stan flag gets a construction scan before any ruling** (Stan, 2026-12-04, on 1 Ne 2:16 after 1 Ne 1:1: *"you should have picked up on that … what's the deal on missing these"*). The 1:1 fix was scoped to its mechanism (the aside bar), and its reach scan covered where the new switch fired, never where the construction occurs. Every *nevertheless* scanned in one go: 172 of 175 open their line, and 2:16 is an outlier. **Scan the construction (the lexeme or parse shape, and its layout across the corpus), list the outliers, and send the class.** `5-machinery/scripts/bofm_layout_outliers.py` does this for the linking adverbs; run it every session and read its hits.
- **A FAIL there outranks all other BoFM work.** Every increment I verify must leave it passing, or must name each remaining switch's blocker.

Related: [[feedback-lenses-read-unchanged-output]], [[feedback-conformance-is-not-correctness]].
