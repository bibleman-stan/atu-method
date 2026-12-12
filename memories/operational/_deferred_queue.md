---
name: deferred-queue
description: "RETIRED as a work queue 2026-11-30 (m29): deferred work lives on the colometry-project board. This file keeps only reference notes that are not work — what to redo after a machine reinstall."
metadata: 
  node_type: memory
  type: project
  originSessionId: 87af68a0-0291-4910-962f-d0913b5722e6
---

# Deferred queue — moved to the board (2026-11-30, decision m29)

**Deferred and parked work now lives on the [colometry-project board](https://github.com/users/bibleman-stan/projects/1)** — one place for work, with `method-pending-decisions.md` holding only rulings Stan must make (m29). Every live item that was here went onto the board on 2026-11-30 by `5-machinery/scripts/board_sync_2026_11_30.py`; items already done were dropped. The full prior text is in git history (`git log -- memories/operational/_deferred_queue.md`), including the long enumerations (the 18 bare-`that` cross-verse verses, the Aramaic port-readiness recon, the parked μέν…δέ and B7 §7.3 findings) that the board items point back to.

**Do not add work here.** Add a board item (skill: `colometry-board`).

## Reference, not work — redo after any machine reinstall

Verified 2026-11-30, after the 2026-08-16 fresh install silently broke each of these:

- **`~/.claude/settings.json` (machine-local):** a second `SessionStart` entry, matcher `startup|resume|compact`, command `py -3 C:/Users/bibleman/repos/atu-method/5-machinery/scripts/loop_health.py --brief`; the PreToolUse entry for `atu-method/5-machinery/hooks/session_pitfalls.py` (matcher `PowerShell|Edit|Write|MultiEdit`); `~/.claude/hooks/inject_standing_defaults.py` reading atu-method's `CLAUDE.md` first (m18).
- **`private/` junctions:** `readers-bofm/private` and `readers-gnt/private` are directory junctions into `Dropbox/bom-reader-private` / `Dropbox/gnt-reader-private` (procedure: `readers-gnt/4-process/03-architecture.md`). A fresh install leaves them as empty plain folders. `loop_health.py check_environment()` now FAILs on that.
- **Python:** `pip install -e ../atu-method` (the `*_ud.py` validators import `atu_method`; without it 23 validators PARSE-FAIL), and `stanza.download('en', processors='tokenize,pos,lemma,depparse')` for stanza 1.11 (Skousen-affected verses re-parse live).
- **Git + GitHub CLI:** `winget install Git.Git GitHub.cli`; `gh auth login`, then `gh auth refresh -s project` (the board needs the `project` scope, which login does not grant), then `gh auth setup-git`.
- **Pages:** each reader publishes only the files in `.github/site-files.txt`; a new reader-fetched file must be added there or it 404s.
