# w313: content-clause sites by verb class and length (2026-12-13)

**For:** atu-nlp-wiki w313 (wiki b1502d1), which asks whether an *optional* content clause (CGEL: *know, see, remember, understand, perceive*, the asking verbs) should keep the any-length stay-with-verb rule of w282 (a), or take w121 (b)'s weighted join, so that a long one may break before *that*. The wiki asked atu-method for option (b)'s reach (m190: atu-method measures).

**Source:** the live parse (`data/parses/v0-cache/`) and the published edition (`v5-published/`), both from the export of readers-bofm 241c830. Script: `5-machinery/scripts/w313_sites.py`. Its calibration passes: the must-find is 1 Ne 4:17 *knew / that*, joined (framework l.120). Two planted copies must behave: one with the lemma changed to *go* must not be counted, and one with a planted break must read as broken. Site keys are in the private reviews folder (`w313-2026-12-13/w313-sites.tsv`, sha256 prefix in the commit); counts only here.

**What is counted:** a `ccomp` under a verb in either class, placed after its verb. Length is the clause's words, punctuation excluded. "Broken" means the published edition starts a line at the clause's first word.

| Optional class (know 366, see 215, remember 55, perceive 19, ask 16, understand 13, inquire 7) | joined | broken |
|---|---|---|
| 1–8 words | 252 | 2 |
| 9–13 | 153 | 1 |
| 14–17 | 80 | 2 |
| 18+ | 200 | 1 |

| Required class (say 689, suppose 99, believe 64, think 25, tell 25, pray 17, trust 12, hope 4) | joined | broken |
|---|---|---|
| 1–8 words | 227 | 6 |
| 9–13 | 175 | 3 |
| 14–17 | 112 | 6 |
| 18+ | 380 | 26 |

**What this says about option (b)'s reach:**
- It is an upper bound, not an engine reach. 280 optional-class clauses of 14 or more words are joined today (80 + 200). Under (b) each becomes a candidate for w121 (b)'s long-clause release; how many actually break depends on the weight, and those past the outer bound go to review (w103 (d)). A true reach needs an engine variant, and SEAM_W121 is not that variant (see below).
- 14 is the clause length at which the engine's W121_CLAUSELEN drops its release threshold (seam_sim's JD_ONSET, marked `[ours]` in its comment), used here as the band edge.
- The published edition almost never breaks before a content clause of either class (6 of 691 optional, 41 of 935 required), as the bar predicts.
- The counts differ slightly from the wiki's v0-cache-conllu figures (know 366 here, 385 there). The CoNLL-U file is an export of the live parse and can drift from it (settled routes).

**Caveats for the wiki:**
- *see* includes the imperative *see that ye …* (ensure that), a different sense. Whether it is optional under w260 is the wiki's to test; it is not split out here.
- The required class includes 26 published breaks in the 18+ band. These are long-line cases, most likely past the outer bound, where w103 (d) sends a line to review.

**SEAM_W121 as built is not option (b).** seam_sim l.4322 implements w121 (b)'s "heavy join-default weighed by length" for speech verbs (the required class), and keeps a cognition frame barred (l.14691). w282 (a) withdrew that release for required clauses (framework l.120), so the switch must not ship as built. Option (b) would need it rebuilt for the optional class.
