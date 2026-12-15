# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m202**)

## Open

### m201 — Should the 5-minute gold-publish check keep running on your machine?

**Ask.** You said on 2026-12-15 (atu-method session): *"i don't want you doing more automated hourly checks on things; that's a resource drain on my machine, and changes will only happen when i'm already flagging them for you."* atu-method's hourly gold snapshot is now disabled. One scheduled task remains, and it is readers-bofm's, not atu-method's: "readers-bofm gold publish" starts Python every 5 minutes, looks for a new freeze, and publishes it. It is how your m193 ruling works ("i hit the "freeze this chapter" button, i expect it to go live"). Switching it off is yours to decide, because it changes m193.

**Options.**
- **(a) Keep it.** Freeze goes live within 5 minutes with no message from you. Cost: a short Python run every 5 minutes while you are logged on (it logs nothing when nothing is frozen).
- **(b) Turn it off; publish on your word.** When you freeze, you say so in any session (as you did today, "done"), and bofm-reader publishes. No background runs.
- **(c) Slow it down,** to every 30 or 60 minutes.

**Recommendation: (b)** (moderate). It matches your rule that changes happen when you flag them, and you already tell a session when you freeze. The cost is one line from you per freeze.

### m196 — Do your typed reasons stay in the public commentary?

**Ask.** Under m195 the commentary's private tier carries your typed reasons (your answers on the challenges page and in sessions). When the public tier is built, do they appear there too? You left this for later (2026-12-14: "whether i retain my notes once it's public can be decided later"). Nothing is public yet, so nothing waits on it.

**Options.**
- **(a) Yes, verbatim,** dated and attributed.
- **(b) Paraphrased** into the criterion they state, without your wording.
- **(c) Not shown;** the public tier gives only the criteria and the decision.

**Recommendation:** none yet. Decide when the private tier has a few chapters and you can see what the reasons look like beside the criteria.

**Deferred by Stan** (typed in the atu-method session 2026-12-14: *"m196 - let's wait"*). It stays open until the public tier is built; nothing is public before then.

