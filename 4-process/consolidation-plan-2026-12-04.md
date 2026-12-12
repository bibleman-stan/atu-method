# Consolidation plan, v2: parse first, build before ruling, one rule source, retire what is superseded (2026-12-04)

Stan, 2026-12-04: *"get the parsings right, make sure you're critically examining decisions, figure out how to get ballooning data implemented, consolidated, retired, or whatever needs to happen; there should be compounding improvement."* The self-audit ([[2-evidence/self-audit-2026-12-04.md|self-audit-2026-12-04.md]]) measured the problem.

v1 went to two Opus audits the same day: a strategic one ("sound with changes") and a tactical one ("not safe as written": two blockers, four fix-befores). v2 takes every finding. What changed is under each step, marked **(audit)**.

Two rulings already govern this plan:
- **m135:** a parse correction or a rule-decided line change ships on two agreeing blind readers, atu-method's full read and both audit lenses.
- **w111 (b):** the gold pilot's places are frozen until outside readers score them. They are listed only in the wiki's local `admin/gold-pilot/pilot-places.tsv`.

## Why the work is additive (measured 2026-12-04)

| store | now | what goes wrong |
|---|---|---|
| ledger classes | 54 open | the largest group is **rulings never built**: 13 open `_NOT_BUILT` classes. The canon runs ahead of the engine. **(audit)** |
| `1-method/framework.md` | 140 KB (46 KB on 11-30) | each ruling is written on top of the rule it amends. About 360 live `l.NN` cites across atu-method, readers-bofm and the wiki go wrong whenever lines move. |
| readers-bofm's colometry canon | 287 KB, BOFM-R1–R29 | a second rule source, enforced by 25 validators. Some are superseded but still enforced (R6's "own line", R7's motion list). Some carry ruled force the framework never states (R18a triad, R23 colophon). **(audit)** |
| readers-bofm `seam_sim.py` | 7,416 lines, 129 `SEAM_*` reads | live switches are never folded into the code. Some are workarounds for misparses. |
| parse fixes | C2: 605, a61: 55 | blocked until m135; being applied now |

## The steps

**1. Parse first** (running).
- A misparse is fixed in the parse (a61 round or lever-2 class → `v0-cache/`), never by a switch that routes around the label.
- Measure parse precision on a held-out sample after each fold.

**2. Build before ruling: a work-in-progress limit** **(audit)**.
- No new or amended framework text lands for BoFM unless its build ships with it, or it enters the ledger in a structured `ruled-unbuilt` state.
- The 13 open `_NOT_BUILT` classes are worked before any new wiki ruling is carried, except a ruling that fixes a live canon violation.
- `ruled-unbuilt` is reported as a metric.

**3. Fold switches, by kind** **(audit: blocker)**.
- First sort each live switch into one of two kinds:
  - a **rule**: canon on a correct tree. It is folded.
  - a **parse workaround**, e.g. SEAM_CONJ_PART. It waits for its parse fix, then is deleted.
- Fold gate, in one commit per switch:
  - (a) the raw seam_sim output, both bands, before pins and holds, is identical before and after;
  - (b) `grep SEAM_<X>` over every script and validator returns 0. Known second readers: `publish_edition.py` (SEAM_REL_END re-holds Ether 1:43 when the flag is absent), `bofm_generate.py` (SEAM_M119), `seam_probe.py` (SEAM_G7, SEAM_WO_CLAUSE);
  - (c) the ledger marks the switch `folded` in the same commit, so `cleared_vs_shipped` stays true.
- The v5 republish diff is **not** the gate, because holds mask it.

**4. Stable rule IDs, inline, with no rewrite** **(audit: replaces v1's 98 KB rewrite and provenance sidecar)**.
- Each existing bullet in §2 and §2.1 gets an inline ID tag on the line it is already on, so no line moves. The tag is in a form `rule_index.py` can match, extended first: framework.md is added to its `SOURCES`, and its pattern accepts the new IDs.
- Freeze a SHA, and generate an `l.NN@sha → rule ID` map from it.
- **Measured 2026-12-04 (`rewrite_fw_cites.py`): only cites carrying a quote can be rewritten safely.** Of 113 live cites in atu-method, 5 qualified. A cite names the line *as it stood the day it was written*, so the pinned map is wrong for older cites. Dating each cite (pickaxe birth, framework.md just before it) recovered the framework's own drifted cites, but a 12-cite ledger sample still got 2 wrong: one cite was wrong the day it was written, and one matched only on words common to many rules. The tool rewrites a cite only when a quote of six or more words after it is found verbatim in exactly one rule's text. That also corrected this plan's own 7acc536 hand rewrite ("l.149's positive signs" is FW-CALIB, where the signs are listed, not FW-SIZE-JDSIGNS). Every other old cite stays as written, read as `l.NN` at its date, and `--propose` prints its dated suggestion. The lint stops new ones. Peers run the same tool on their own live files.
- (Original plan, superseded by the measurement above) Rewrite **live** cites to IDs by script: the ledger, `rulings-execution.json`, `method-pending-decisions.md`, seam_sim, `edition-flags.json` holds, `publish_edition.py`, `bofm_generate.py`, the validators, readers-bofm's Open-Work file, the wiki's seam and boundary-decision-matrix pages, and the readers-tanakh and readers-gnt cites.
- **Archival** files are never rewritten; they are read as `l.NN@<sha>`. That covers Decision-Logs, `.archive/`, `_old/`, `4-process/records/`, dated `2-evidence` reports, and the wiki's `_retired/` and `admin/` folders.
- The heading text of §2, §2.1 and §2.2 stays byte-identical, because 45 anchor links target §2.1.
- A health_ci lint then rejects any new `framework l.NN` cite in a live file.
- Ruling chains move out of a rule's text only when that rule is next amended, folded into the rule they amend (as w110 was at l.35, 01185ed). There is no big-bang rewrite.

**5. One rule source, with four outcomes per BOFM-R rule** **(audit)**.
- Each rule gets one of these:
  - **(a) absorbed:** the framework states it at the same force. The R-section becomes a pointer, as R10 is already.
  - **(b) superseded:** the framework rules otherwise. Retired.
  - **(c) BoFM-only fact:** a formula or lexeme list, kept and pointed to.
  - **(d) ruled per-corpus rule:** e.g. R18a's internal-span bar (w67 (a)) or R23's weight. It is kept at its ruled force under a new framework clause that admits per-corpus closed-list rules.
- **Any force mismatch between an R-rule and the framework is a question for Stan, never a silent mapping.** For example, R12 (b) is a "join weight" while framework l.87 says "a bar by m37 (c)".
- Sources a live engine rule still reads stay until that rule is folded or re-sourced. Example: R7's motion list feeds `R7_MOTION` via `validate_rule_07_inf_merge_ud.py`.
- Validators are retired only through `run_all.py`'s `RETIRED` set, keeping their filenames, because baselines are keyed by filename. Each retirement lands in the same commit as the canon's §6 edit.
- The instantiation file is added to the pre-commit filter and to `check_canon_extensions.py` CANON_FILES.

**6. Conservation check, for when a rule's text is amended or moved** **(audit)**.
- It compares (rule ID, token) **pairs within that rule's own entry**. Tokens are:
  - decision IDs with their subparts (`m37 (e)`, `w66 (6)`, case folded);
  - anchor verses, with follow-on refs expanded (`Moroni 4:3, 5:2` → two refs) and book names normalised (Hel = Helaman);
  - (author, page) pairs;
  - `[ours]`;
  - every `until / unless / pending / review` clause.
- It compares counts, not sets. Provenance may absorb decision IDs only.
- Calibrated in-script: must-find a lost subpart, a lost follow-on ref, a lost `until` clause, and text pasted into provenance; must-not an unchanged copy.

**7. Clearance guard** **(audit)**.
- A clearance in the ledger records:
  - the rule ID and the framework SHA;
  - a verbatim quote of at least 8 words, from inside that rule's entry;
  - the case verse;
  - the rule's test applied to that case;
  - a check against the pilot list (w111 (b)).
- health_ci verifies the quote at the recorded SHA, after normalising: `*`/`_` stripped, quotes and dashes folded, whitespace collapsed.
- New clearances only; historical ones are not re-checked.

**8. Ledger.**
- Structured `state`: open / held / ruled-unbuilt / folded / closed.
- Closed classes move out (57 → 53 done today).
- Classes cite rule IDs.

## How compounding is measured **(audit)**

Reported each increment, as a curve:
- **witness agreement** against Skousen (`witness_trend.py`);
- **the recall gap sorted:** a sample of Skousen breaks we lack, split into canon departures and over-merges. Over-merge is the red line, and F1 cannot see it.
- **spillover:** verses fixed outside the class a parse or rule fix targeted. This is the direct sign of compounding.
- **parse precision** on a held-out sample;
- **counts, not bytes:**
  - rules, and holds and deferrals, in framework.md;
  - `SEAM_*` reads;
  - `ruled-unbuilt`;
  - validators enforcing a rule the framework does not state.

**Compounding means:** agreement and spillover rise while ruled-unbuilt, switches and holds fall. An open-class count alone is not a measure, because it rises with discovery.

## Order

1. Running now:
   - parse fixes in (C2, the a61 fold);
   - the pilot freeze;
   - the switch sort (rule or workaround).
2. Extend `rule_index.py`; freeze the SHA and build the `l.NN → ID` map; tag the IDs inline (no line moves).
3. Script the cite rewrite across the live files, then the `l.NN` lint.
4. Switch folds under the step-3 gate, each with its ledger mark.
5. The R-rule mapping (four outcomes, force mismatches to Stan), and validator retirement through `RETIRED`.
6. The conservation check and the clearance guard, both calibrated, before the next amendment that uses them.

The work-in-progress limit (step 2) applies from now.

## What this does not do

- It changes no rule's force and makes no ruling. Mismatches go to Stan or the wiki.
- It does not edit other corpora's canons. Their cites into framework.md are re-pointed only.
