---
name: feedback-vault-annotations-workflow
description: Stan reads and annotates copies of atu-method + readers-bofm files in the Obsidian vault C:\yogurt-vaults\bom-reader; his notes are in ALL CAPS; Claude carries them into the repo only when he says to. The repo stays the source of truth.
metadata:
  type: feedback
---

**The setup (Stan, 2026-11-30):** a `readers-bofm` session copied atu-method and readers-bofm files into an Obsidian vault at **`C:\yogurt-vaults\bom-reader\`** (subfolders `atu-method\` and `readers-bofm\`, same relative paths as the repos) so Stan can navigate them and annotate. *"note that readers-bofm put files from the atu-method repo into an obsidian vault so that i can more easily navigate them and make annotations/etc. that you should examine when i tell you to for possible updating into the repo"* — and: *"i'm making my annotations/feedback in ALL CAPS."*

**Format (Stan, 2026-11-30, later the same day):** *"i'm going to put my observations in [ALL CAPS] so that it's even a bit clearer where i'm weighing in"* — new notes are `[BRACKETED ALL CAPS]`; the first two (in `framework.md`) predate that and are unbracketed. **And: "that goes for the current version; if i'm annotating an older version, that's a problem"** — so the vault must never lag the repo.

**The mechanism — use it, don't sync by hand:** `atu-method/5-machinery/scripts/sync_vault.py` (calibrated, 9 poles incl. Stan's real note shapes). It classifies every vault file against the CURRENT repo file: IN-SYNC / NOTES (vault = repo + caps notes) / STALE (vault = an older committed version) / STALE+NOTES (notes made on superseded text — the case Stan named) / DIFFERS. Brackets alone don't identify a note — the repo already holds ~168 `[OURS]`/`[UNPROVEN]`-style labels — so a note is caps text present in the vault and absent from the repo.
- After **any** edit to a mirrored repo file: `sync_vault.py --push <repo file>` (overwrites that one vault file, verifies).
- To catch up everything safely: `sync_vault.py --refresh` (copies only STALE files without notes; never touches NOTES / STALE+NOTES / DIFFERS).
- When Stan says to look at his notes: `sync_vault.py` (no flags) lists every NOTES file with line numbers and the note text.
- First run 2026-11-30 found **8 vault files stale** (atu-method files edited that day, never re-copied) — the failure this exists to prevent. Refreshed.

**The vault is the conversation (Stan, 2026-11-30):** *"obsidian is the back-and-forth (my responses, your responses to my responses)."* So Claude's answers to his notes go **into the vault**, as a response file beside the work (first instance: `2-evidence/framework-notes-answers-2026-11-30.md`, copied to the same path in the vault), not only into chat. When an annotated file is then changed in the repo, Claude **archives the annotated vault copy verbatim** to `atu-method/.archive/vault-notes/<file>-annotated-<date>.md` and **overwrites** the vault copy with the new repo version (`sync_vault.py --push`) — Stan confirmed: *"you'll just over-write it, right?"* The notes survive in the archive and are answered in the response file.

**How to apply:**
- **The repo is the source of truth; the vault is Stan's reading-and-markup copy.** Never edit the vault to change content; never treat a vault-only edit as canon until it is carried into the repo.
- **Only examine the vault for annotations when Stan says to.** Then: diff vault vs repo per file with line endings normalised (`scratchpad`-style `difflib`, not a byte compare — the vault copies are CRLF), list each difference, and separate **Stan's ALL-CAPS notes** from any other drift.
- **An ALL-CAPS note is an instruction or a question, not text to paste.** Situate it (for canon: the read-canon-then-situate rule, CLAUDE.md #8), propose the repo change, apply it in the repo, and only then re-sync the file to the vault — which removes the note because it has been answered.
- **Keep the vault current after repo edits** the way the `readers-bofm` session does: copy the changed file to the same relative path under `C:\yogurt-vaults\bom-reader\`, and verify the copy. A vault copy older than the repo is how a note gets made against superseded text.
- **Don't confuse it with the second clones** at `C:\Users\bibleman\Documents\GitHub\{atu-method,readers-bofm}` (created 2026-10-12, clean, behind origin) — those are git working copies, not the annotation vault.

**First use, 2026-11-30:** `atu-method/1-method/framework.md` carried exactly two notes, at line 22 (*"THOUGH THESE MIGHT OFTEN OVERLAP, PRAGMATICALLY"*, after "not the atomic predication") and line 33 (*"[NEED A CITATION AS TO WHY WE BELIEVE THIS TO BE THE CASE, AND ALL OTHER ASSERTIONS; THEY'RE EITHER "CHAFE-1983, p. 322," OR "MY THEORY"]"*, in §2.1 forward closure). Everything else identical to the repo. Related: [[framework-claim-inventory]] already types every framework assertion OURS/SOURCED/UNPROVEN — the line-33 note asks for exactly that, inline.
