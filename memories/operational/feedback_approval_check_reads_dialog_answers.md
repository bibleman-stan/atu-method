---
name: feedback-approval-check-reads-dialog-answers
description: Before saying Stan did NOT approve something in another session, search its JSONL tool_results for AskUserQuestion answers, not only typed user turns
metadata:
  type: feedback
---

A check of whether Stan approved something in another session must read **AskUserQuestion answers** as well as typed user turns. His approvals often arrive as a dialog choice, which the JSONL stores as a `tool_result` ("…"="Yes, re-baseline and ship (Recommended)"). A scan filtered to user-turn text sees none of these.

**Why:** On 2026-12-04 I told Stan that readers-bofm's increment-1 re-baseline (1a1e3de) lacked his OK. My scan read only typed turns. He had in fact approved it through the dialog at 03:58Z, and I had to correct a negative claim I had put in front of him. Negative claims carry the highest verification bar (verify-don't-recall).

**How to apply:** grep the whole JSONL for the decision's keywords, `tool_result` lines included (e.g. `grep -o '.{0,200}re-baseline.{0,200}'`), before asserting that an approval is absent. Related: [[feedback-verify-deploy-state-never-assert]], [[feedback-code-path-diagnoses-require-running-the-code]].
