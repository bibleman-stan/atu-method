---
name: feedback-canon-citation-requires-verbatim-read
description: "canon citations (framework.md §X.Y, binding-rules-*.md, §v1.x) are external-artifact state and require fresh `Read` of cited section + 30 lines downst"
metadata:
  node_type: memory
  type: feedback
---

> **LOST FILE — STUB ONLY (2026-08-06).** The full original was deleted with the `~/.claude/projects/C--Users-bibleman/memory/` namespace and was NOT recoverable from file-history, jsonl-archive Writes/Edits/Reads, or Dropbox backups. Everything below is the surviving index one-liner from the recovered `MEMORY.md` (@v44, 2026-06-15) — an inference-bearing summary, NOT the original record. Do not cite this as the warrant file.

canon citations (framework.md §X.Y, binding-rules-*.md, §v1.x) are external-artifact state and require fresh `Read` of cited section + 30 lines downstream + verbatim quote of the firewall in the artifact. 2026-06-05 anchoring failure: Alma 34:7 PP-conj rule cited framework.md:103-111 §2.2 in its comment while §2.2(ii) firewall at lines 113-117 EXPLICITLY forbids the shared-PP elision the rule restored; rule shipped + regen + +30 validator regressions before Workflow §7.3 audit caught it.

**Addendum 2026-12-03 — a ruling is not its first entry.** Before citing a decision as governing (a33, a21, …), grep the Decision-Log for every *later* entry that names it (narrowed, revised, lifted). I told atu-wiki that a33 ruled Alma 12:21; a52 (Stan, 2026-12-01) had narrowed a33 to word-for-word citations, and Alma 12:21 is a paraphrase. The conclusion survived by luck, not by check. **How to apply:** `grep -n "a33" method-decision-log.md` and read every hit, not just the `| **a33** |` row.

## Extension 2026-12-04: rulings sent to a peer session are covered too

In one session atu-method sent readers-bofm three canon claims it had not read that turn, and each started or steered a build:
- verse references struck as "guesses" that were real (Hel 16:5, 3 Ne 1:22);
- "framework l.85/l.86" for the line-end bars, which are l.73/l.74 (the numbers came from a scratch file's display);
- "passive agent cut" listed as a barred live line. The canon has no such bar: the break before a by-agent is a licensed S-h, as the ledger's own PASSIVE_AGENT_CUT entry says.

**Why:** a ruling relayed to readers-bofm is what it builds from, so a recalled bar becomes engine code. The verbatim-read rule was worded for code edits and let message rulings through.

**How to apply:** every bar, line number or verse reference named in a message to a peer is quoted or grepped from canon or the source in the same turn. "Barred" requires naming the framework line, read this turn. If it can't be found, say "possible issue, unverified", never "barred".

## Extension 2026-12-06: "what kind of change is this" is a canon claim too

In one session atu-method classified fixes from data, without reading the rule that says what data may decide:
- W87B: Skousen joins 25 of 29 short describing relatives, so atu-method called the engine fix "a calibration under w87 (b), not a new rule" and sent readers-bofm to build it. FW-GAUGE says a curve sets only how strongly a weight pulls, never "which way each leans", and FW-ACT keeps the clause default before a describing relative. It was a new join-default that needed Stan. The gate's atomicity lens caught it after the build.
- The same day: 1 Ne 10:9 called "a one-off engine miss" from published lines, without asking what fired; 10:11's relative called unruled when w87 (b) governs it.

**Why:** the classification (calibration / new rule / one-off / unruled) decides whether Stan is asked at all, so a wrong one skips the ruling step silently.

**How to apply:** before calling a fix a calibration, a one-off, or unruled, grep the framework for the rule that governs that kind of fix (FW-GAUGE for anything Skousen-sized; FW-ACT for clause defaults; the class's own FW line) and quote it in the message. A count that points one way is evidence for a ruling, not a ruling.

**Recurrence 2026-12-16 (rulings to a peer session):** two rulings sent to readers-bofm cited canon from memory and needed corrections afterwards. One cited "gates sec. 64" for the a21 stack precedent; it is sec. 37. The other said w342 keeps pronoun-head relatives in review; w342 says that only of a *second* relative on the same noun. In both cases the grep came after the send. **How to apply:** a ruling that goes to another session is an artifact, the same as a commit. Every section number, ID or quoted clause in it is grepped *before* the SendMessage, not after.
