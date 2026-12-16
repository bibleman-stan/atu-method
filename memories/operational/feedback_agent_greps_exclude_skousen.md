---
name: agent-greps-exclude-skousen
description: Every agent spec that lets an agent search readers-bofm text files must name the Skousen folders as excluded from greps and globs, not just "never open"
metadata:
  type: feedback
---

When an agent may search readers-bofm's text, its spec must say: exclude `data/text-files/v1-skousen-breaks/` and `data/text-files/v0-skousen-restorations.json` from every grep, glob and directory walk. Do not search `data/text-files/*` wholesale. "Never open Skousen files" is not enough.

**Why:** 2026-12-15, the whole-verse review agent obeyed "never open Skousen files", yet a broad grep over `data/text-files/*` printed the v1-skousen-breaks lines for 1 Ne 3:21. It used nothing from them and reported the slip itself. Skousen's line data is licensed, local-only material (counts and yes/no only). A grep is reading, so a ban on opening files does not cover it.

**How to apply:** in agent prompts, name the allowed paths positively (v5-published, v5-pregold, v4-assembled, data/parses/…) and list the Skousen paths as excluded from searches. Prefer `--glob '!*skousen*'` or explicit file lists for searches across text-files.

Related: [[feedback_subagent_specs_require_receipts]].
