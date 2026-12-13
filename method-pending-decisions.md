# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m174**)

## Open

### m173 — Complement-wh class: which sub-classes go to the audit gate as silver label candidates

**Ask:** readers-bofm's class brief (private; counts only) splits the complement-wh both-differ items into A (free-choice words: whosoever, whoso, whatsoever; all read as free relative; Stan judged 44, sided with the readers on 43), B (which/whom/who under a ccomp head, read as relative on a noun; judged 13, readers 12) and C (what; judged 4, split 2 and 2; no rule). Note: for 94 of the 130 the parse says nothing about relative-clause kind (the default label), so those are not true disagreements. Which sub-classes go to the over-merge and atomicity audit as silver label candidates (correction-log layer only, no change to the live parse)?

**Options:** (a) A and B go to the audit, C does not; (b) A only; (c) none yet, a second judge first.

**Recommendation:** (a), correction-log layer only. Applying to v0-cache, a binding rule or any line change is a separate ruling and needs the owed check of whether the break engine reads ccomp versus acl:relcl for these clauses, and an a32 test on the two items with 'that' before the clause (w298).

**Why:** A is the clearest rule on the parse's own labels (marker and head deprels, a word list only nominating) and covers all 93 with no agree or unsure items; B is a ccomp-to-relative repair with a noun check; C is per-item judgment.

**Cons:** 69 of the 130 were not judged by you; the audit samples those first. The parse was built on punctuated text.

**Wiki read (not a ruling, 2026-12-12):** agrees with (a); FW-BAR-LINEEND bars by word class, so labelling A free relative moves no line end through it; w298 keeps silver in a correction log but a live relabel needs your ruling; a32 does not touch A or B directly (the 2 'that' items stay listed as untested); the break engine does read ccomp versus acl:relcl (branches keyed on it in bofm_generate.py, grep only), so B is not a harmless live relabel and the count of verses whose lines move under B is owed; complement-wh does not wait on w300, the relative-that class does. **Evidence:** readers-bofm private complement-wh class brief; result section of `2-evidence/c5c6a-bom-run-results-and-slice-protocol-2026-12-12.md`.

### m166 — How to read the single-remnant exception in framework 2.1 (three 3 Ne 19 verses wait on it)

**Ask:** the framework's single-remnant exception lets a remnant stand when "it and its parallel member each carry a clause or full complement of their own", glossed as "two parallel heavy members" (Mosiah 18:2). The two lenses on the 334-fold release read it literally and passed 3 Ne 19:23, 19:28 and 19:29; under the stricter "two heavy members" reading all three would be stranded fragments. Which reading governs?

**Options:** (a) the strict reading (two heavy members): the three verses stay at their published lines; (b) the literal reading: they ship as the lenses passed them; (c) no ruling now, the three stay held.

**Recommendation:** (c) until you rule, which is also what happens by default under w244 (where unsure, no break), and it costs nothing: the fold's data applies either way and the three verses stay at published lines under a named hold. If you rule, (a) is the safer reading for the red line.

**Why:** a build needs it only to lift three holds; no other release waits on it.

**Cons:** (a) may strand real clause-bearing remnants; (b) risks the over-merge red line on a contested reading.

**Evidence:** readers-bofm private fold334-2026-12-12 folder (lens-overmerge.md, lens-atomicity.md, moved-combined.md); framework 2.1 text at the single-remnant bullet.
