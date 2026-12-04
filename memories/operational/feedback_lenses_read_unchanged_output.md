---
name: feedback-lenses-read-unchanged-output
description: Every two-lens audit pass also reads a seeded sample of UNCHANGED lines; standing defects are otherwise seen only by Stan
metadata:
  type: feedback
---

Every lens spec I write includes a seeded sample of **unchanged** verses from the books it touches (about 20 oral), read under the lens, with findings reported as standing defects. Diff-only reading is not enough.

**Why:** Stan, 2026-12-04, on his second flag of 1 Ne 1:6: *"what is preventing you from seeing that (make sure the other projects are also auditing why you are missing what you do)"*. The root cause in that verse was a parse that made a clause a list conjunct, and list weights then held the line. The process cause was that two-lens audits read only what a flag CHANGES, so a wrong line the default already makes is read by nobody but Stan (1 Ne 1:1, 1:4, 1:6 ×2, Mosiah 18).

**How to apply:** add the unchanged-sample requirement to every lens prompt, with its own seed. Route its findings into the miss classes and the standing-output detectors (the miss audit begun 2026-12-04). Related: [[feedback-approval-check-reads-dialog-answers]], [[feedback-conformance-is-not-correctness]].
