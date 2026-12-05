---
name: feedback-compound-not-add
description: Stan's standing test for BoFM work - fixes must compound (parse first, fold and retire, one rule source), measured as a curve, not as commit or class counts
metadata:
  type: feedback
---

Stan, 2026-12-04: *"get the parsings right, make sure you're critically examining decisions, figure out how to get ballooning data implemented, consolidated, retired, or whatever needs to happen; there should be compounding improvement; ... if you're just not doing it, lock in."*

**Why:** the self-audit that day measured the work as additive.
- Published-vs-Skousen F1 rose 0.722 → 0.745 across 26 increments, against 0.597 → 0.722 from one ruling.
- framework.md tripled in four days.
- seam_sim had 129 switches.
- 605 audited parse corrections sat unapplied.
- A second 287 KB canon still drove 25 validators.

Each class added a switch, a ledger entry and a canon amendment. Nothing folded, and nothing retired.

**How to apply:**
- **Parse first.** A misparse is fixed in the parse (a61 / lever 2 → v0-cache, gate m135), never by an engine switch that routes around the label.
- **Retire as you add.** A live switch folds into the code's default (empty v5 diff). A superseded rule, validator or canon passage is deleted, not left beside its replacement. framework.md is the only rule source.
- **Examine before clearing.** Quote the rule against the case. Don't relay a peer's "barred (l.NN)" unread ([[feedback-canon-citation-requires-verbatim-read]]).
- **Measure the curve:** witness_trend F1, parse precision, open classes, seam_sim size, framework bytes. Agreement up while the stores shrink or hold is compounding; more commits is not.
- Plan: `4-process/consolidation-plan-2026-12-04.md`. Related: [[feedback-relay-only-audited-wiki-answers]].
