# Codex in atu-method

Use [CLAUDE.md](CLAUDE.md) as the shared project instructions. This file
adapts the workflow for Codex. Keep methodology, decisions and project state
in their existing homes. Direct instructions from Stan and applicable
runtime instructions take precedence.

## Start and resume

1. Read CLAUDE.md and follow its mandatory orientation and trigger reads,
   including the user defaults when accessible, the operational memory
   index, settled decisions and recent Git history. Report missing context.
2. Read [WORKBOARD.md](WORKBOARD.md) and run `git status --short`.
   Check relevant sibling commits and current source artifacts before
   relying on a queue entry. Preserve other sessions' changes.
3. For a cross-session handoff use [.claude/skills/jsonl/SKILL.md](.claude/skills/jsonl/SKILL.md).
   Distinguish Stan's requests from agent messages, tool output and hooks.
   Use transcripts for intent, verify execution on disk, and keep private
   transcript content out of tracked files. Check unfinished work after
   interruptions. Never infer success or failure from an ETA.

Claude hooks, skills, session memory and model names do not automatically
transfer. Read relevant repo skill files explicitly. Use available tools
and report any unmet gate. If independent reviews are required, obtain
them under the current delegation rules before applying changes. One
reviewer taking two passes cannot satisfy that requirement.

## Shared work

- The wiki owns theory and measures. Read it here without editing it.
  Method owns shared implementation and acceptance. Readers own their
  corpus builds and publication. Follow the existing decision delegation
  and Stan-only criteria. Own routine engineering choices.
- Before editing shared work, identify the ruling, current writer, input
  revision, expected effect and invariants. Use the existing register or
  queue for handoffs. Avoid simultaneous writers on the same files or
  competing publishers. Do not hand-edit generated views.
- Follow the canon, calibration and audit requirements in CLAUDE.md.
  For a binding change preserve both independent review lenses. Compare
  against source and baseline, inspect unintended changes and keep gold
  overrides separate from pre-gold engine evaluation.
- Report what ran, against which revision, the observed result and what
  remains unverified. Distinguish proposed, built, merged, published and
  independently verified. Check open rows even on a successful status run.
  A local edition cannot establish what a reader sees online.
- Before commit inspect staged paths and hook effects, including generated
  WORKBOARD.md. Preserve unrelated work and never bypass hooks. Follow
  current authorization for commits, pushes and publication.
