---
name: feedback_one_recommendation_per_entry
description: When revising a Pending-Decisions recommendation, replace the old Recommendation line; an entry carries exactly one live recommendation
metadata:
  type: feedback
---

A Pending-Decisions entry carries exactly **one** live recommendation. When new evidence revises it, replace the old **Recommendation** line in place, and note the change on that line if it matters ("revised 2026-12-03 from (a): …"). Never insert a "Revised recommendation" above the old one and leave both standing.

**Why:** on 2026-12-03, m110 carried "Revised recommendation: (b) for now" *and*, lower down, the original "Recommendation: (a), decided on the measurement". Stan ruled "a" from the entry, then corrected himself once I restated (b): *"if you rec b, let's do b; i thought you said a"*. Two recommendations in one entry made his ruling ambiguous.

**How to apply:** every edit that changes a recommendation in `method-pending-decisions.md`. Before committing, grep the entry for more than one `Recommendation` line. Related: [[feedback_concise_cite_and_decide]].
