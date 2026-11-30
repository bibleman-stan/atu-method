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
