---
name: feedback_build_only_audited_delegated_rulings
description: Don't carry or build a wiki ruling Claude made under Stan's delegation while its Decision-Log row is marked unaudited (w58 (b))
metadata:
  type: feedback
---

Before carrying a wiki ruling into framework or canon, or asking a reader to build it, check its row in `atu-nlp-wiki/wiki-decision-log.md`. **If Claude made it under Stan's delegation and the row is marked unaudited, wait.** The batch's fresh-context grounding audit has to pass first. Rulings Stan made himself ("w65 - a") are carried at once.

**Why:** Stan ruled atu-nlp-wiki w58 (b) on 2026-12-03. A batch of delegated rulings is grounding-audited at the batch's close, before a sibling builds any of them. The trigger was three recurrences of delegated rulings over-reaching their sources (w47's comma cue, w50's first wording, and the stretches found in w47, w50, w53 and w56). Each was caught only after a sibling had built it.

**How to apply:**
- Every wiki-ruling carry: check the row's Origin for "Claude's … under Stan's delegation", and for the unaudited mark.
- atu-method's own m-series rulings decided under delegation (e.g. m106) are not covered by w58. Their guard is the two-lens audit before a default flips.

Related: [[feedback_subagent_specs_require_receipts]].
