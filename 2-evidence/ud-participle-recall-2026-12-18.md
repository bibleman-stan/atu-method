# Participle-clause recall in the live BoFM parse (2026-12-18)

**Why.** atu-nlp-wiki asked for it (2026-12-18). The label-accuracy remeasure ([[2-evidence/ud-tag-accuracy-2026-12-18.md|ud-tag-accuracy-2026-12-18.md]]) samples by label, so it cannot see a clause the parse never labels as one. Shipped switches read acl vs advcl on participles (SEAM_W320/W324, FW_ACT_NAMED, PURPOSE_TO_*, SUBJ_TITLE).

**Method.** `5-machinery/scripts/ud_tag_remeasure.py recall` / `recall-score`:
- 200 sentences sampled by text (seed 20261219) from the live parse at readers-bofm HEAD, in four packets of 50.
- Two independent line-blind readers per packet, told to mark every participle clause: its head, acl / advcl / conj, and what it attaches to.
- The instruction allows conj for coordinated participles and copula heads for *being* + predicate; the 60-sentence pilot showed both are needed.
- Packets, keys and marks are in the private review folder `ud-remeasure-2026-12-18/recall200/`.

**Result.** Both readers independently marked the same 45 participle clauses.
- **Seen at all:** the parse treats all 45 as clauses (advcl, acl, xcomp or conj); none is parsed as an adjective, object or noun. So recall in the sense of a clause the parse fails to see is **45/45** (Wilson 92–100%).
- **Same label:** 38/45 = **84%** (Wilson 71–92%); label and head 37/45 = 82% (69–91%).
- **The seven label mismatches are mostly convention:**
  - four are about which participle in a coordinated series heads the others (advcl vs conj);
  - two are depictive participles after motion verbs (*returned rejoicing*, *went forth ministering*), which the parse calls xcomp and the readers advcl; UD English allows both;
  - one is acl vs advcl (*goodness ... in showing me*).

**What it means for the switches.** The parse does not hide participle clauses from the engine; recall is not the problem. What matters is how it labels coordinated series and motion-verb depictives. A switch that treats conj, xcomp and advcl participles alike is safe; one that keys on advcl alone can miss the coordinated and depictive members. That is a question for each switch's code, not for the parse.
