---
name: feedback_pending_is_not_a_log
description: method-pending-decisions.md holds only open decisions; anything decided, including decisions made under Stan's delegation, lives in method-decision-log.md only
metadata:
  type: feedback
---

`method-pending-decisions.md` holds **open** decisions only. When a decision is made, by Stan or by Claude under his delegation, its entry leaves Pending in the same commit and lands as a Decision-Log row. Any later status (audit rounds, supersession, "applied") goes on that row. Never keep a "decided", "resolved" or "standing unless overruled" section in Pending, even as a convenience list. A decision is overruled by its ID, which the Log carries.

**Why:** Stan, 2026-11-30: *"pending-decisions doesn't get a 'resolved' section; this is a decisions document; the resolved should be in a log somewhere."* Despite that, a "Decided under Stan's delegation (2026-12-02)" section survived in Pending for two days. It held 15 decisions (m90–m106) that duplicated their Log rows, and three of its bullets had drifted ahead of the Log (m106's audit rounds, m101, m90). On 2026-12-03 Stan asked: *"is there some concern about the … section? if so, let's revisit; if not, remember that the pending decisions is not the place for the decisions log"*.

**How to apply:**
- Every Pending edit: an entry with a ruling or a delegated decision moves out to the Log in the same commit.
- Updates to a decided item go on its Log row, never back into Pending.
- Related: [[feedback_one_recommendation_per_entry]].
