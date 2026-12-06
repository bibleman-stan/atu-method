# Retraction log — atu-method (hub)

Claims this repo made and later withdrew. **Cross-corpus and methodology retractions belong here**; corpus-specific ones stay in the reader repo that made the claim.

Created 2026-08-11. The hub had no retraction log while three reader repos did — `readers-bofm` 16 entries, `readers-gnt` 10, `readers-tanakh` 5 — which meant the repo that authors the methodology was the one repo not recording when its methodology claims failed.

## What belongs here

A retraction, not a correction. The distinction that matters: a **correction** fixes a mistake in doing the work and belongs in [[4-process/lessons.md]]; a **retraction** withdraws a claim that was published, believed, and acted on. If nothing downstream ever depended on it, it is a correction.

## Format

Each entry: what was claimed, where it was published, what falsified it, what replaced it, and what downstream work rested on it while it stood.

## The loop this feeds, and its current state

Retractions are supposed to accumulate until a *pattern* earns a standing rule — the same shape as [[4-process/lessons.md]] → the standing defaults in [[CLAUDE.md]], which fired on 2026-08-09.

**As of 2026-08-11 that promotion had never fired for retractions:** **31 entries across three repos, zero promotions, corpus-wide.** `loop_health.py` reports it every session.

Two readings, and they need different responses:

1. **The loop is broken** — entries accumulate and nothing ever reviews them for a pattern.
2. **The threshold is honest** — no retraction has yet recurred often enough to earn a rule, and firing would manufacture doctrine from noise.

The count alone cannot distinguish these, and guessing would be worse than waiting. **Open for Stan.**

**Update 2026-11-30 — Stan ruled.** A strike is a distinct event, not a log entry (m10), and the first promotion fired: *rhetorical-figure smuggling*, narrowed to "cues activate, grammar licenses" (m27), recorded as a `DISCIPLINE PROMOTED` block in `readers-bofm/2-evidence/retraction-log.md` and `readers-gnt/2-evidence/retraction-log.md`. For every other sub-pattern reading 2 held: none has reached three distinct events (`5-machinery/scripts/retraction_threshold.py`).

---

## Retractions

- **2026-12-05 — clefts "not ruled anywhere".** Claimed in ledger PARSE_IT_CLEFT (0bce994) and to atu-nlp-wiki. Falsified by framework FW-BAR-CLEFT ("cut a cleft"), which atu-nlp-wiki quoted back (its be8285d). Replaced in 6e796de: the cleft bar holds; the open work is the parse. Nothing was built on it.
- **2026-12-05 — R-REL to fire only on "a noun head + *of*".** An instruction to readers-bofm. readers-bofm showed that 28 genitive *of him / them that* repairs it would have undone were right. Replaced by readers-bofm's partitive-only guard (98 → 82 firings; 3 Ne 19:36 the must-not). Nothing shipped on it.
- Both, with the 2026-12-02 Mosiah 18:10 definition and the "length limit" correction, are one sub-pattern (canon or code stated from recall): see [[4-process/lessons.md]] 2026-12-05 and Pending-Decisions m137.

Prior withdrawals predating this file, recorded here as pointers rather than backdated entries:

- **2026-08-08 — `4-process/records/master-proposal-rebuild.md`, WITHDRAWN.** Eight false claims, listed in a table in the document itself: it measured HTML renderers and called them rule code, proposed porting that the canon records as already tried and failed, scored a component absent when 62 YAML specs implement it, and counted 92 HTML files where there are 1,045. Withdrawn in place rather than deleted, so the reasoning stays inspectable. Superseded by [[4-process/records/master-proposal-v3.md]].

## 2026-12-05 — "the FW-BAR-CLEFT detector keys on acl:relcl and must accept advcl:relcl"

Written into the PARSE_IT_CLEFT ledger note and `ud-english-it-cleft-analysis.md` (commit 4bf7760) from memory of an earlier summary, without reading the code. Read before relaying it: `readers-bofm/5-machinery/scripts/seam_sim.py:2239` tests `"relcl" in deprel`, so advcl:relcl already matches. Corrected in both files the same day, before it reached readers-bofm. Same class as the m137 entries (an artifact claim made from recall); caught by reading before the peer message, not by the hook, which covers only negative canon claims.

## 2026-12-06 — "2 Ne 15:20 *and sweet for bitter* is S-b, licensed, not taken"

My lens verdict of 2026-12-04 on the SEAM_CONJ_CLAUSE gate. readers-bofm calibrated it as that switch's must-not (F2 removed), so it stood as an engine assertion until now. Falsified by the canon it should have been checked against: {FW-WT-PAIR} "It never acts at a clause seam (S-a), a gapped conjoin included (3 Ne 9:15 "I am in the Father, / and the Father in me")", and FW-SEAM-SA m37 (a). A two-remnant gapped conjoin is an elliptical clause, so the seam is S-a. Replaced 2026-12-06: ORPHAN_GAP's S-a typing stands, subject to its two-lens gate, and the must-not is to be replaced (sent to readers-bofm with the gate-misreads results). What rested on it: SEAM_CONJ_CLAUSE's must-not, and SEAM_ORPHAN_GAP held from shipping. The canon text predates the verdict (14b1dff, 2026-12-03). No published line changed because of it. Same sub-pattern as the 2026-12-05 entries: a canon call made without reading the canon that turn.

## 2026-12-06 — "PAIR_BARE treats the particle as not of its own, so it joins"

In my FW-WT-PAIR scope question to atu-nlp-wiki (Q1). The direction is reversed. The shipped closed-class test (SEAM_PAIR_VARIANT V1 / V2) already joins a pair whose first verb takes a particle (*went forth and*); the default-off SEAM_PAIR_BARE (readers-bofm a3ec128, `seam_sim.py` l.2490) splits it (Alma 8:32 and 17:34 split under it). Caught by the wiki's researcher before anything was built on it; the instruction that went with it (PAIR_BARE stays off) was right. Same sub-pattern as the 2026-12-05 entries: a code claim stated from a summary, not read that turn.
