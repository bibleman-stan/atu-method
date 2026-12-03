---
name: feedback_check_skousen_before_answering
description: Before answering, ruling, auditing or filing anything about a Book of Mormon line, read Skousen's lineation for that verse and cite it beside Stan's marks
metadata:
  type: feedback
---

Before answering a question about a Book of Mormon line, writing a ruling or a Pending entry about one, or briefing an audit of changed lines, read Skousen's lineation for the verse. It is at `readers-bofm/data/text-files/v1-skousen-breaks/<nn>-<book>-2020-sb.txt`. Cite it beside Stan's marks. It is evidence, never grounding: a Skousen break that a bar forbids is witness divergence (framework §2 step 4), not a miss.

**Why:** atu-nlp-wiki w73, Stan 2026-12-03: *"i agree w/the skousen insight; this seems like both a validation of skousen as an external check and a failure to have done so"*. Framework step 4 already named Skousen as an outside witness. Yet on Ether 1:43 atu-method answered readers-bofm's engine question, filed m116 and probed the seams, and the wiki wrote w72, all without opening Skousen's lines. Skousen had the very break ("/ upon") under debate, plus one more ("/ which") that Stan then ruled into the verse.

**How to apply:**
- Every reply on a BoFM verse, every per-verse ruling or anchor, and every two-lens audit brief on BoFM line changes: open the Skousen file for the verse first, and quote its lines.
- Ask readers-bofm for a Skousen column in every simulation report (w73).
- Related: [[feedback_canon_citation_requires_verbatim_read]], [[feedback_conformance_is_not_correctness]].

**Caveat (2026-12-03): the derived Skousen file can be wrong.** `readers-bofm/data/text-files/v1-skousen-breaks/` glues words joined by "--" into one token ("people--Repent"), so Skousen's break before the quotation is shifted after it (Alma 8:29 reads "saying--Repent / ye,"; Skousen-2009 has "saying: / Repent ye,"). A count from that file that touches a dash site, or a line that looks odd (a lone "ye,"), is checked against `atu-nlp-wiki/raw/Skousen-2009-full.pdf` (`pdftotext -layout`) before it is relied on. A witness file is a detector too: calibrate it.
