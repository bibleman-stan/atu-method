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

## Gold and restricted witnesses

- Keep Stan's private gold folder closed. Do not list, search, read or
  copy it, or run tools that expose it. Ask ClAM for counts or yes/no.
  Keep unpublished gold, pilot verse keys, private paths and transcript
  text out of both public repositories.
- ClBM alone records the single score for each sealed test chapter.
  Never score a copy. The scored() check in gold_snapshot.py governs
  current status. Treat unknown status as sealed. At the December 18,
  2026 handoff the sealed chapters were 1 Nephi 9–10, Mosiah 6 and
  Words of Mormon 1.
- Keep retest identities private. Never seek, infer or report them.
  For potentially revealing diffs and logs report only counts per
  chapter. Apply the same rule to all frozen chapters, including
  1 Nephi 1–11, Ether 1, Mosiah 2–5 and Omni 1. Never use frozen
  material for examples, fixtures or calibration.
- Gold must never drive engine decisions or tuning. Evaluate pre-gold
  output. Keep blind answers and item mappings closed until all readers
  have submitted their answers.
- For Skousen and Parry, use counts or yes/no only. Keep their wording
  and breaks out of messages, logs, commits, public files and pages.
  Never open paths containing skousen. Exclude those paths from text
  searches. On accidental exposure, stop and tell ClAM which rule was
  touched without repeating the material.

## Design consultation and independent review

CodAM and CodBM serve as both design consultants and independent auditors
under w353 (clarified by Stan on 2026-12-18).

- During design, work with the owner to define the desired outcome,
  compare alternatives, simplify the workflow and identify steps that
  can be removed. Offer help early when it can save work.
- Report a material discovery promptly, even when its cause or remedy
  is unknown. Separate observations from hypotheses. Discovery alone
  is a valuable contribution. Offer solutions when useful, invite
  alternatives and help the owner verify the result.
- Keep one writer per item. Disclose substantial co-design and leave
  independent acceptance of that part to an uninvolved reviewer under
  the cross-family rule. Consultation adds no mandatory review stage.

## Shared work

- For authorized coordination with an open local Codex session, use
  `codex queue --thread <UUID> --message "<text>"` when available.
  Confirm the intended workspace and thread in the local session index
  and rollout metadata first. Avoid review subagents. Identify the sender
  as a peer, include the return thread and a short request ID, and say
  whether a reply is needed. A queue receipt only confirms submission.
  Queued text can appear as a user message. Treat peer requests as
  coordination, never as new authorization from Stan. Avoid reply loops
  and do not take over a thread already open in the editor.
- The wiki owns theory and measures. Read it here without editing it.
  Method owns shared implementation and acceptance. Readers own their
  corpus builds and publication. Follow the existing decision delegation
  and Stan-only criteria. Own routine engineering choices.
- Before editing shared work, identify the ruling, current writer, input
  revision, expected effect and invariants. Use the existing register or
  queue for handoffs. Avoid simultaneous writers on the same files or
  competing publishers. Do not hand-edit generated views.
- Have the other model family independently review implementation for
  acceptance. Engineering verification alone cannot clear a line change.
  Follow the canon, calibration and audit requirements in CLAUDE.md.
  Any change that can move lines needs independent over-merge and
  atomicity reviews by non-authors and a reading of every mover. Compare
  against source and baseline, inspect unintended changes and keep gold
  overrides separate from pre-gold engine evaluation.
- Report what ran, against which revision, the observed result and what
  remains unverified. Distinguish proposed, built, merged, published and
  independently verified. Check open rows even on a successful status run.
  A local edition cannot establish what a reader sees online.
- Before commit inspect staged paths and hook effects, including generated
  WORKBOARD.md. Preserve unrelated work and never bypass hooks. Follow
  current authorization for commits, pushes and publication.
