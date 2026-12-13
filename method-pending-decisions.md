# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m182**)

## Open

### m179 - What the public TF is protecting against, given the curated lists are already public

**Ask:** m176 (a) assumed which verses are held, pinned or overridden is private. The audit found it is not: readers-bofm is a public repo and tracks `held-lines.json` (1,798 verses), `final-pins.json` (408), `stan-overrides.json`, `edition-flags.json`, the `*-held.txt` lists and the published text, so anyone can recompute every curated verse. What should the TF's privacy bar be?

**Options:** (a) the TF adds nothing that is not already derivable from the public files, and adds no Skousen or Parry wording or reason text; tested by recomputing the public label from the tracked files and requiring an exact match (replaces the membership-inference test, which cannot pass on the coarse field); (b) move the curated lists out of the public repo (a history rewrite is not available for tracked files already pushed; this protects only future commits); (c) drop the coarse field and publish the richer labels, since the identity is public anyway.

**Recommendation:** (a). It states the real bar, is testable, keeps the coarse field (so the TF adds no new surface), and costs nothing in the published reader. (b) cannot undo what is already public; (c) adds surface for no gain.

**Why:** a privacy test that cannot fail, on a premise the repo contradicts, protects nothing.

**Cons:** (a) accepts that curated identity is public via the repo; if you want it private, that is a repo decision (b), not a TF decision.

**Evidence:** `2-evidence/tf-1-1-design-v4-audit-2026-12-12.md` (blockers 1 and 2).

### m180 - Skousen-derived wording in a tracked, public file

**Ask:** `edition-flags.json` in the public readers-bofm repo carries 6 hold entries with Skousen-derived wording (found earlier, 63 holds in the file; the audit confirms the file is tracked). Your standing rule is Skousen lines local only, wording never public. Do you want readers-bofm to scrub that wording from the tracked file going forward (replace with a manuscript or edition citation, as w280 requires) and report what the commit history already holds?

**Options:** (a) scrub going forward and report the history exposure to you (no history rewrite without your say-so); (b) leave as is, counts only recorded; (c) scrub and then ask separately about a history rewrite.

**Recommendation:** (a). It enforces your own rule at once and puts the history decision, which is irreversible and public-facing, in your hands with counts in front of you.

**Why:** the rule was stated for public files; the file is public.

**Cons:** (a) leaves the old wording in history until you decide.

**Evidence:** audit note above (blocker 1, second finding); readers-bofm tracked-file listing (`git ls-files`, verified this session).

