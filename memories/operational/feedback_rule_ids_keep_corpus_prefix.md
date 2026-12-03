---
name: feedback_rule_ids_keep_corpus_prefix
description: Always write rule IDs with their corpus prefix (BOFM-R7, GNT-R7, HEB-B11, LXX-B8), never bare "R7", in messages, pages and commits
metadata:
  type: feedback
---

Write every rule ID with its corpus prefix: `BOFM-R7`, `GNT-R7`, `HEB-B11`, `LXX-B8`. Never write bare `R7` or `B8`. On first mention in a message to Stan, also give where it lives, e.g. BOFM-R7 (`readers-bofm/5-machinery/scripts/seam_sim.py` r7_site; `readers-bofm/1-method/colometry-canon.md`).

**Why:** on 2026-12-03 I wrote a bare "R7" in a message to atu-nlp-wiki. The wiki repeated it, and Stan had to ask what it was and where it lived: *"you see why i wanted prefixes?"* readers-gnt also has a GNT-R7, so the bare form is ambiguous across the readers.

**How to apply:** every message to Stan or to a peer session, every Pending-Decisions / Decision-Log entry, and every commit message. Decision IDs already carry their family letter (a = readers-bofm, m = atu-method, w = atu-nlp-wiki), so a71 and m108 are fine. Rule IDs and env flags need the corpus prefix. See [[feedback_gate_must_block_commit]] for the related sibling-path prefix rule.
