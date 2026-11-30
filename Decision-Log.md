# Decision Log — atu-method

The record of decisions Stan has made. Open questions live in
[`Pending-Decisions.md`](Pending-Decisions.md); when one is decided it leaves that file and
is entered here under the **same ID** (`m1`, `m2` …), so a ruling can always be traced back
to the question it answered. The full reasoning of each closed entry stays in git history
(the queue as of commit `e926d68`).

One row per decision, oldest first. Where a ruling still has work to follow, the last
column says so — a logged decision is *decided*, not necessarily *carried out*.

| ID | decided | ruling | recorded in · what follows |
|---|---|---|---|
| **m1** | 2026-08-07 | **Ruled:** allow restoring a shared subject and modal, not only a gapped finite verb (non-finite predication, §2.1 reconstruction). | `4-process/proposal-2026-08-06-criterion-reconstruction.md` · **not executed:** §7.3 audit + gold-yardstick measurement still to run; central to m14. `readers-bofm` logs it as a6. |
| **m2** | 2026-08-07 | **Decided:** build the per-violation set-diff before touching the four `readers-bofm` validator regressions (rule_12 +2, rule_15 +3, rule_19 +10, rule_29 +1); never `--update-baseline`. | `readers-bofm` a7 · **not done** as of 2026-11-30; the regressions still block committing the bofm hook fix. |
| **m3** | 2026-08-07 | **Denied:** both drafted retraction promotions. | `4-process/draft-promotions-2026-08-07.md` · the counting question it raised is open as m10. |
| **m4** | 2026-08-07 | **Overtaken (done):** repos reorganized into numbered tiers. | five-tier shape in every reader repo, commits 2026-08-08..10. |
| **m5** | 2026-08-09 | **Adopted:** the work is tracked as `colometry-project` — colometry is the deliverable, ATU the contested explanation. | the GitHub board `@colometry-project`. |
| **m6** | 2026-08-09 | **Done:** a GitHub Project corrals the repos. | board live 2026-08-09; Claude can edit it via `gh` since 2026-11-30. |
| **m7** | 2026-08-09 | **Done:** build the reproducibility gate before any architecture decision. | `5-machinery/scripts/decision_log.py`; first real run 2026-11-30 — `2-evidence/finding-bofm-reproducibility-2026-11-30.md` (437 / 6,604 BoFM verses diverge). What to do about them is m15. |
| **m8** | 2026-08-11 | **Overtaken:** the Hardy-derived data was removed rather than published or attributed. | `readers-bofm` `6014b49` · still in git history. |
| **m17** | 2026-11-30 | **Approved, all four:** (1) repoint GNT's pre-commit gate `v4/` → `v1.5/` (tracked + installed copy); (2) rewrite the tanakh/gnt/lxx/vulgate CLAUDE.md stubs on bofm's "Work here. Do not hand off." pattern; (3) widen the pointer lint to reader CLAUDE.md files + indexes, with a calibration pole; (4) a hook-wiring check in `loop_health.py`, both poles. | `2-evidence/finding-meta-wiki-adoption-2026-11-30.md` · **carried out 2026-11-30:** (1) readers-gnt `3d73a245`; (2) tanakh `3a5bf2065`, gnt `6dd3ea50`, lxx `c671536`, vulgate `372b21e`; (3) atu-method `f85377f` + index repairs tanakh `4fadcf8c9`, gnt `7b556d34` (first run: 13 real dead pointers); (4) `loop_health.py check_hooks()` — proven against GNT's pre-repair hook (all 5 dead paths caught). Known consequence: the repaired GNT gate may block corpus commits until GNT's stale baseline is settled (same class as m2). |
| **m21** | 2026-11-30 | **Approved:** run the health checks on GitHub on a schedule (weekly + on push, report-only, never blocks a deploy), each checker's calibration first; start with atu-method + readers-bofm. | **not yet built.** Design constraint carried from the entry's cons: a check that fails every week for a known reason trains Stan to ignore the email, so known failures (the 61 pre-existing hub doc-path breaks; bofm's four validator regressions, m2) need a dated, committed waiver list and the run fails only on something NEW. |
| **m18** | 2026-11-30 | **(b) — Claude applies both user-level hook edits.** | **carried out 2026-11-30:** `~/.claude/settings.json` gains the `loop_health.py --brief` SessionStart hook (matcher `startup|resume|compact`); `~/.claude/hooks/inject_standing_defaults.py` reads atu-method/CLAUDE.md first (old file kept as fallback). Verified by behaviour: settings parse; the resume hook emits the 8 standing defaults for a family cwd and is silent for turkish-wiki; `loop_health check_hooks()` now runs the hook and checks its output (negative pole proven on a broken copy). **Both live in machine-local state — a reinstall wipes them again; recorded in the fresh-machine list in `memories/operational/_deferred_queue.md`.** |
| **m19** | 2026-11-30 | **Yes, after m14:** plant 2–3 known over-merges, drawn from Stan's own rulings, in every over-merge audit; a clean verdict counts only if every plant is caught. | not built — waits on m14 (plants must come from rulings that survive the criterion decision); Stan approves the seed set once. |
| **m20** | 2026-11-30 | **Yes:** record the corpus commit each `2-evidence/` measurement was taken on; report staleness as "N files changed since" (`git diff <sha>..HEAD`), not file age. | not yet built. |
| **m16** | 2026-11-30 | **(a) — one sitting.** Claude prepares the four open lessons and the one retraction sub-pattern at threshold as yes/no items; Stan rules each; (b) retire-the-loop is decided on what the sitting shows. | sitting opened as **m23–m27** in `Pending-Decisions.md`. |
