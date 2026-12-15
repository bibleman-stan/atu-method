# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m201**)

## Open

### m200 — How many tokens may the describe-or-identify readers spend?

**Ask.** The engine holds every break before a participle or relative clause that might either describe its noun or identify it, until two automated readers (a70) agree it describes. Outside the Mosiah and relative-clause rounds, nobody has read that queue: 1 Nephi alone has 247 cases (ledger A70_QUEUE_UNREAD). Since 2026-12-15 the readers' prompt has been repaired four times with the wiki (w337), and the wiki has set a pass rule a noisy reader can meet (w337 (3) as amended, atu-nlp-wiki c1430b0). The next step spends tokens, and the wiki left the spend to you.

**Costs so far and ahead.**
- Spent so far: about 1.5M tokens, no usable verdict (three calibration failures, each one fixed in the prompt).
- The estimation run w337 (3b) requires before any use: 8 calibration-only batches per reader at batch 16, about 0.8M tokens.
- In use: about 6.5k tokens per case at batch 21, which failed; about 14–15k per case at batch 16, two readers. The 60-case pilot inside your gold chapters is about 0.9M; 1 Nephi's 247 cases about 3.6M; the whole book several times that.

**Options.**
- **(a) Fund the estimation run (about 0.8M).** If it passes, a separate ask comes with the pilot's figure before the pilot runs.
- **(b) Fund the estimation run and the 60-case pilot (about 1.7M),** then decide scale from the pilot's agreement with your gold.
- **(c) Stop the route.** The queue stays held, so those clauses stay joined to their nouns, and your gold settles them chapter by chapter as you go.

**Recommendation: (a)** (moderate). It is the cheapest step that shows whether the readers can be trusted at all. Your gold agrees with the readers' joint "identifies" in most cases so far (43 of 48 in the last run, not used), which suggests the route is worth one more measured step, not a blank cheque.

**Nothing waits on it but this route.** Until you rule, nothing runs and the queue stays as it is.

### m196 — Do your typed reasons stay in the public commentary?

**Ask.** Under m195 the commentary's private tier carries your typed reasons (your answers on the challenges page and in sessions). When the public tier is built, do they appear there too? You left this for later (2026-12-14: "whether i retain my notes once it's public can be decided later"). Nothing is public yet, so nothing waits on it.

**Options.**
- **(a) Yes, verbatim,** dated and attributed.
- **(b) Paraphrased** into the criterion they state, without your wording.
- **(c) Not shown;** the public tier gives only the criteria and the decision.

**Recommendation:** none yet. Decide when the private tier has a few chapters and you can see what the reasons look like beside the criteria.

**Deferred by Stan** (typed in the atu-method session 2026-12-14: *"m196 - let's wait"*). It stays open until the public tier is built; nothing is public before then.

