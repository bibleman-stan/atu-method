---
name: feedback_gate_must_block_commit
description: health_ci must stop the commit when it fails; cite sibling-repo files with their repo prefix
metadata:
  type: feedback
---

Run `health_ci.py` so that a FAIL stops the commit, e.g. `python 5-machinery/scripts/health_ci.py | tee out; ! grep -q '^FAIL' out && git commit …`. Never pipe it through a display-only `grep` inside an `&&` chain.

When citing a file from a sibling repo in atu-method prose, write `readers-bofm/2-evidence/…`, not bare `2-evidence/…`. The pointer checker resolves bare paths against atu-method.

**Why:** on 2026-12-03 I made the same mistake twice in one session (m110, m111). Each time I cited a readers-bofm path without its prefix. The gate flagged it, but my `&& grep` only displayed the FAIL, so the commit went through. I then needed a fix-up commit each time.

**How to apply:** every Pending-Decisions / Decision-Log edit that cites another repo's file. See [[feedback_claude_commits_and_pushes]].
