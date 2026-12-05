# Self-audit, 2026-12-04: are the rules, the approach and the output converging?

Stan asked (2026-12-04): *"Conduct a self audit to determine whether our rules set, approach, and output are getting more cohesive, consistent, and in line with our stated objectives."* Every figure below was measured this day from git, not recalled. The scripts are named so the numbers can be rerun.

**Verdict:**
- The **output** moved toward the outside witness, and one decision did almost all of it.
- The **rules** got better grounded and less cohesive at the same time.
- The **approach** is now limited by bookkeeping and by my own relay errors more than by the rules.

## Output: published lines against Skousen's lineation

`5-machinery/scripts/witness_trend.py`. It is calibrated in-script: Skousen scored against itself gives 1.0, and one line per verse gives recall 0. About 6,596 verses are compared; the 7–9 whose words differ are skipped. Skousen is a witness, not gold (§2), so the trend matters more than the level.

| published at | precision | recall | F1 |
|---|---|---|---|
| 2026-11-30 (first v5) | 0.907 | 0.435 | 0.587 |
| 2026-12-02, before the w37 ship (caafa66) | 0.817 | 0.470 | 0.597 |
| 2026-12-03, w37 seam edition (2b7a325) | 0.785 | 0.668 | 0.722 |
| 2026-12-04 11:15 (ab0e6e1) | 0.809 | 0.687 | 0.743 |
| 2026-12-04 21:02, increment 26 (9b35094) | 0.813 | 0.688 | 0.745 |

- **One step did most of the gain.** Stan's 2026-12-03 ship of the w37 seam edition raised F1 from 0.597 to 0.722. All 26 increments since then added 0.023 more, mostly in precision: the joins removed breaks Skousen does not make. On 2026-12-04, atu-method made 152 commits and readers-bofm 149, and F1 rose 0.002 after 11:15.
- **Recall, 0.69, is the open gap.** Skousen breaks in about 6,900 places where we do not. Some of those are deliberate departures, such as frames joined by a73/w54. How many are the over-merges that are Stan's red line has not been measured. That is the next question to measure, not another one-verse class.
- **The a55 step (f099986, 2026-12-01) cut precision from 0.91 to 0.82.** It put "And it came to pass" on its own line, a deliberate departure from Skousen. This is the curve showing a choice, not an error.

## Rules: `1-method/framework.md` at four points

| | 11-30 | 12-02 | 12-04 morning | 12-04 night |
|---|---|---|---|---|
| bytes | 45,713 | 73,088 | 119,876 | 140,219 |
| source citations (Quirk, Levelt, Hoek, Skousen …) | 1 | 26 | 57 | 79 |
| `[ours]` (our own reading, no source) | 0 | 16 | 35 | 45 |
| passages anchored on a Stan line (grep "Stan's line" etc.) | 0 | 0 | 0 | 7 |
| "review", "until …" (holds, deferrals) | 8 / 0 | 11 / 1 | 18 / 4 | 32 / 9 |
| "superseded" / retired text | — | — | — | 1 |

- **Better grounded.** Source citations grew from 1 to 79, faster than `[ours]` (0 to 45).
- **Less cohesive.** The text tripled in four days. Holds and deferrals quadrupled, and only one passage was ever retired. Rules accrete; amendments are written on top of the old text rather than replacing it. Line 80 is the clearest case: one bullet now carries the bar, its w88 position limit, the w87 (b) length weighting and the pronoun-head lean.
- **Seven passages anchor a rule on one Stan line,** for example Mosiah 18:25 for the w61 carve-out. That is the "single instance" pattern Stan warned against. Each is labelled, so it is visible, but none has been measured against the class it governs.
- **One contradiction was removed: the length question.** w102 sets a 35-syllable outer bound. One was added back, labelled: the interim 25-word proxy, W102 (B).
- **Canon and engine disagree in one known place.** framework l.80 says a defining relative is barred "only inside its clause"; one that ends its clause "is a seam whose pull rises with line length" (w87 (b)). The engine still returns a hard bar for every identified relative, wherever it falls: readers-bofm `seam_sim.py` l.2163, `if ck in IDENTIFIED: return "[grammar] a relative that defines its noun …"`. It is tracked as W88_NOT_BUILT. readers-bofm's where-relative a70-round report (its evidence folder, l.31) still argues the superseded reading ("barred from its head (l.80), so the line joins"), with no correction note. That page's 1 Ne 5:20, 3 Ne 27:3 and four other "after" layouts were shipped and then reverted (increments 23, 24).

## Approach

- **Relay errors are the largest source of inconsistency, and they are mine.** On 2026-12-04 I cleared or relayed four claims without reading the cited line against the case:
  - the six where-relative joins as "barred (l.80)";
  - W75 "not built";
  - "drop the future-frame exemption";
  - the "published break" at Moroni 5:2.

  The rule already exists (`memories/operational/feedback_canon_citation_requires_verbatim_read.md`: "'Barred' requires naming the framework line, read this turn"). It is stored, not enacted, so a stored rule is not the fix. The fix is mechanical: a clearance entry in the ledger must carry a verbatim canon quote, and a check confirms the quote exists in `framework.md`. That is a new guard, so it goes through the audit gate first. It is owed, below.
- **The open-work count was overstated.** Loop_health counted 57 open defect classes, but four of them record DONE, FIXED or CLOSED: STAN_LINE_GUARDED_BY_GATED_ASSERT, DASH_HELD_NOT_A_HOLD, W75_POINTING_HEAD_WEIGHT_NOT_BUILT and RULE15_VALIDATOR_SUPERSEDED. Fixed today: they moved to `defect_classes_closed`, and the count is now 53. The class statuses are free text, so nothing stops this drift from returning.
- **What works:**
  - Increments ship small and get verified on the live page (22–26 this day).
  - readers-bofm treated Stan's 1 Ne 5:11 flag as a class to measure, not a one-verse fix.
  - readers-bofm traced the 14 lone addresses to parse labels instead of patching verses.
- **Commit volume does not track outcome.** 87 of atu-method's 152 commits today were ledger-only. The ledger is necessary, but its cost now exceeds the work it records.

## Owed (findings convert to edits)

1. **Done today:** `witness_trend.py` (outcome instrument), the ledger closed-class split, `4-process/maturation-loops.md` History plus a Gap 1 update.
2. **readers-bofm:** put a superseded note on its where-relative a70-round report, l.31 (sent).
3. **Next measurement, before more classes:** sample the recall gap, Skousen breaks we lack, for over-merges against the canon. It tells whether the remaining work is rules or departures.
4. **Guard, after the audit gate:** a verbatim canon quote on every new ledger clearance, checked against `framework.md` at HEAD.
5. **Consolidation pass on `framework.md` after W102 ships:**
   - fold each amendment into the rule it amends;
   - retire superseded text;
   - two-lens audit (no change of force).
