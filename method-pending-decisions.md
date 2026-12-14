# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m199**)

## Open

### m198 — The per-break rule trace for your commentary: ship a provisional version first, or wait for the raw engine?

**Ask.** Your commentary (m195) needs a per-gap rule trace: for every break, which rule took or refused it (gold-study build plan (a), which you approved under w303). The plan asks for the engine "run unheld and unpinned", and for that the build needs one switch that turns every protection off. That switch does not exist: pins and holds live in many places (the engine's own hold lists, each publish step's lists, the hand overrides). readers-bofm's step-provenance record, now on design v4, can say which rule made each break with those protections still on, and can mark every verse and seam a protection touched.

**Options.**
- **(a) Two stages.** (a1) Ship the trace on the provenance record now, labelled "provisional: engine literals on". Protected verses and seams are marked, and kept out of the headline numbers (fixes per verse, κ); pre-fill from a protected verse is flagged as not raw. (a2) The raw trace follows once a shared off-switch is designed and built.
- **(b) Wait for the raw trace.** Nothing ships until the shared off-switch exists.

**Recommendation: (a).** Most verses carry no protection, so the provisional trace already says why each break fell for them, and every protected one is marked as such. The scorer section of the plan already accepts a provisional "engine literals on" run (the build plan's scorer section). *Cons:* two traces to keep apart; until (a2), the commentary's rule line is silent or marked "protected" on verses with a pin or hold.

### m196 — Do your typed reasons stay in the public commentary?

**Ask.** Under m195 the commentary's private tier carries your typed reasons (your answers on the challenges page and in sessions). When the public tier is built, do they appear there too? You left this for later (2026-12-14: "whether i retain my notes once it's public can be decided later"). Nothing is public yet, so nothing waits on it.

**Options.**
- **(a) Yes, verbatim,** dated and attributed.
- **(b) Paraphrased** into the criterion they state, without your wording.
- **(c) Not shown;** the public tier gives only the criteria and the decision.

**Recommendation:** none yet. Decide when the private tier has a few chapters and you can see what the reasons look like beside the criteria.

**Deferred by Stan** (typed in the atu-method session 2026-12-14: *"m196 - let's wait"*). It stays open until the public tier is built; nothing is public before then.

