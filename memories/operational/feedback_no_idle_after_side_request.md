---
name: no-idle-after-side-request
description: After finishing one of Stan's mid-stream side requests, return to the authorized queue in the same turn — never end a turn on a status report while authorized work remains.
metadata:
  type: feedback
---

When Stan interjects a side request (check a file, fetch a book, answer a question) while an authorized queue is pending, finishing the side request is **not** the end of the turn. Report it in a line, then go straight back to the queue and keep executing until it is done or genuinely blocked on Stan.

**Why:** 2026-11-30 — after confirming Görlach was the right book, I ended the turn with a tidy BL while the review-fix list (already authorized) sat untouched; Stan had to ask "so now what" and then "why were you just sitting there like a bump on a log; is my objective not clear?" The user-level rule ("never end a turn with '?' while todos pend") was obeyed in letter — no question mark — and broken in substance: a status report is the same stop.

**How to apply:** before ending any turn, check the queue (board items marked mine, the open review-fix list, Decision-Log rows "not yet done"). If anything there is mine and unblocked, the turn is not over. A BL closes a turn only when the queue is empty or every remaining item waits on Stan. See [[feedback_execute_dont_ask]].

**Recurrence 2026-12-15:** across several answers I listed my own owed, cleared work (the departure sorter, ranking the parse-repair queue, lever 2's C7 and the C6/C7 trial design, a parse-accuracy score) as "I'll start it next" / "unless you say otherwise", and kept handling peer messages instead. Stan: "why haven't you been working on these things if you already know you need to do them and have been cleared to do so? dispatch agents and get on it." **The tell:** the words "next", "I'll start", "unless you object" about work in my own lane. Writing them is the stop signal. Dispatch it (parallel agents, receipts required) in the same turn, and only then report.
