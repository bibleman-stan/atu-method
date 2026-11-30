# Finding — what the reader repos should take from meta-wiki (Karpathy's LLM-wiki model)

**Date:** 2026-11-30. **Asked by Stan:** *"consider what (if any) best practices from karpathy's llm wikis model ought to be adopted in the reader repos"* (`C:\Users\bibleman\work\meta-wiki`).
**Method:** three read-only agents in parallel — (1) a practice catalog of meta-wiki's templates and synthesis pages (91 practices, each graded TESTED / ADOPTED-UNTESTED / PROPOSED / REJECTED and mechanism vs policy); (2) the evidence layer — Karpathy's gist verified against the wiki's summaries, the gist field reports, Stan's deployment reports; (3) an inventory of what atu-method and the five reader repos already have and already tried. Then two critics in parallel over all three — an advocate and a hostile critic — each spot-checking receipts against the files (14 and 17 checks; all confirmed except one wrong line number). Reports archived in the session scratchpad, not the repo.

## Answer

**Adopt no new wiki machinery. The transferable parts of meta-wiki are already canon here; what keeps failing is something else.** Both critics, from opposite briefs, converged on this.

- **Converting any repo into an LLM-wiki stays ruled out.** Stan ruled it for atu-method on 2026-08-06 (`.archive/_WAKEUP-DIRECTIVE-2026-08-06.md:40`: canon is *"normative and authored … not compiled from sources"*), and meta-wiki's own log independently records the same rejection (`meta-wiki/wiki/log.md:559`). The reader repos are code + data + gates; Stan has no deployment of a wiki next to code, and the field evidence that *does* come from code repos says per-file mirror pages and a copied `raw/` layer fail there (`raw/comments/comment-blurman-wiki-economics.md:9` "the 28-page wiki saved nothing"; pradocabrero:14 "stale by construction").
- **Almost every wiki-loop practice has already been tried here and stalled or been refuted** — the decision queue (stale three months), learnings→3-recurrence promotion (31 retractions, 0 promotions), file-back (*"Capture works; integration does not"*, `4-process/improvement-loops.md:174`), the clocked audit (ran 0 times in 108 days), the hand-written log (*"abandoned within the hour"*, `build_log.py:4-5`), the link-density growth metric (refuted, `proposal-loop-2.md` F4/F5), and three Karpathy-style redesigns (`proposal-loop-1/2/3.md`, nothing adopted).
- **What does transfer — mechanism over prose, calibrated detectors, loud failure — is already canon:** CLAUDE.md #6 (both poles in-script), `loop_health.py check_environment()`, the git-derived log.

## What is actually failing (verified)

1. **Safeguards that are installed but not firing** — meta-wiki's most-repeated lesson (*"reported as installed … never observed running"*, `meta-wiki/wiki/log.md:421`), and true here in three places:
   - **GNT's commit gate has been blind since 2026-05-24.** Every corpus trigger in `readers-gnt/.git/hooks/pre-commit` matches `data/text-files/v4/…` (hook lines 43, 72, 85, 150, 176); `v4/` was relabelled to `v1.5/` in `b3e2547c` and does not exist. 11 commits have touched `v1.5/` since, none gated.
   - **The resume hook injects nothing.** `~/.claude/hooks/inject_standing_defaults.py:15,18` reads `"## STANDING BEHAVIORAL DEFAULTS"` from `~/.claude/CLAUDE.md`; that section now lives only in `atu-method/CLAUDE.md`, so the hook exits silently.
   - **The `loop_health` SessionStart hook is gone** (lost in the 2026-08-16 reinstall; restoring it is Stan's — Claude's edit was blocked).
2. **Four reader CLAUDE.md files send every session to an orchestrator that no longer exists** — tanakh `:5`, gnt `:3-5`, lxx `:3-4`, vulgate `:3-4` ("hand off … to a vault-Claude window at `C:\Users\bibleman\`"; that file does not exist), plus dead `~/repos/atu-method/docs/` paths. The pointer lint cannot see them: `check_broken_pointers.py` skips `readers-`/`repos/`/`~` prefixes and scans only atu-method.
3. **Promotion waits on Stan and nothing puts the backlog in front of him** — retractions and lessons are captured and detected (`loop_health` already prints *"promotion has no trigger"*) but never ratified. Pending-Decisions **m16**.
4. **Machine-local state is unrecorded**, so a reinstall breaks things silently (junctions, `pip install -e`, stanza models, global hooks).

> **Status later the same day (2026-11-30).** 1a fixed — GNT's gate repointed to `v1.5/` (`readers-gnt` `3d73a245`); 1b and 1c fixed — the resume hook reads atu-method's CLAUDE.md and the `loop_health` SessionStart hook is registered again (m18); 2 fixed — the four reader CLAUDE.md files rewritten (m17) and the pointer lint now scans reader orientation files; 3 — the promotion backlog went to Stan and fired (m16, m27); 4 — recorded as reinstall notes in `memories/operational/_deferred_queue.md`.

## Recommended, in order

| # | Action | Kind | Cost |
|---|---|---|---|
| 1 | Repoint GNT's pre-commit hook `v4/` → `v1.5/` (tracked copy + installed copy); repoint `inject_standing_defaults.py` to the file that holds the defaults; restore the `loop_health` SessionStart hook | fix | small — global-hook edits are Stan's to approve |
| 2 | Rewrite the four stale reader CLAUDE.md stubs on `readers-bofm`'s "Work here. Do not hand off." pattern; keep lxx/vulgate's "fabric first" lines verbatim; no copied counts | fix | small |
| 3 | Add a hook-wiring check to `loop_health.py` (installed hook == tracked hook; every path a hook gates exists; the injector's marker exists) and widen the pointer lint to reader CLAUDE.md/indexes — both with calibration poles | mechanism | small–medium |
| 4 | Decide m16: one promotion sitting, or retire the retraction→promotion loop | Stan | one sitting |
| 5 | *Candidate, after m14:* plant 2–3 known over-merges (from Stan's own past rulings) in every over-merge audit Workflow; a clean verdict counts only if every plant is caught. Meta-wiki's fault injection is TESTED (`wiki-template-v28.md:317` *"Without a plant, 'the auditor found nothing here' and 'the auditor cannot see' are indistinguishable"*) and it is detector calibration (#6) applied to the over-merge red line | mechanism | medium |
| 6 | *Candidate:* record the corpus commit each `2-evidence/` measurement was taken at, and report staleness as "N files changed since" (`git diff <sha>..HEAD`) instead of file age — the one code-repo practice from the field reports with no local precedent (pradocabrero:19-20) | mechanism | small–medium |

**Explicitly not adopted:** three-layer raw/wiki/schema; raw hash manifests; Reading spine and front doors; claim typing; judgment-license archetypes; source-fidelity/render-don't-grep; file-back changes; growth metrics; Stop-gate and constitution-guard hooks; decision queues in the four quieter repos (their decisions go to atu-method's m-queue tagged with the repo — one place to look); a scheduler for the audit clock. Each is either pure-knowledge-wiki machinery, already tried here, or a surface nobody maintains through a dormancy.

**Where the critics disagreed:** fault injection (#5) — the hostile critic folded it in with "fresh-context audits", which `proposal-loop-2.md:103` refuted (*"Fresh context is not independence"*). They are different: a fresh context is a second reader; a plant is a known-bad the reader must find. Kept as a candidate, sequenced after m14 because the plants must come from rulings that survive the criterion decision.
