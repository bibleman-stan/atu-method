# UD/TF as a harness for our claims (Stan's idea, wiki analysis)

2026-12-12. Stan, in the atu-method session: "There is a harness called Lean 4 for math to keep AI from hallucinating; I'm envisioning the UD/TF also being something of a harness to our efforts." The wiki's analysis (atu-nlp-wiki session, relayed 2026-12-12; the wiki owns theory and measurement) is filed here; the build side is atu-method's.

**Verdict: reproducible, not verified.** A query-backed claim is labelled *reproducible*, never *verified*. A claim is a tuple (query, parse version, TF version, input commit) that reruns. It proves "the parse says N", not "the text has N": the parse is noisy (m109: relatives 66%, complements 58%; live parse and export differ in 310 of 8,190 sentences; FAC detector 57 of 60), and the definitions inside a query (complement vs adjunct, FAC clause vs phrase) are the contested part.

**What it would have caught this stretch:** the 354 vs 338 fold count (one query, two cache states); the g3 row 1b vs FAC report mismatch (666 root-attached fronted adverbial clauses vs 1,661 any-head; the definition was never stored); the wiki's speech-frame count from memory; my own 21-syllable guess for Alma 17:35.

**Rules for use**
1. **Error band, not a point.** Each parse-dependent result carries its construction's gold or sample error. Three parses exist (v0-cache, llm-direct, ensemble/stanza); report "N on parse A, range lo to hi across A/B/C". A count whose range straddles a decision threshold is not evidence for that decision. The punctuation-free parse stays a sensitivity run.
2. **Citation is frozen.** Ledger and decision rows cite query ID + parse version + TF version + input commit. The log is append-only: a rerun is a new row, never an edit. A number with no query ID is flagged "unbacked", not rejected (hand counts stay legal).
3. **Definition in the header.** Each query file pins what it counts (what is an FAC) in its header.
4. **Private store.** Queries naming pilot verse keys or Skousen wording stay private; only an ID and an aggregate are public.
5. **Regression suite.** When the TF rebuilds, rerun every stored query and diff. The wiki's `admin/ud-program.md` list of measures to rerun after cleanup becomes mechanical.

**Queryable today (no parse):** witness break rates at a lexical cue, length bands, pause tables. **After the clean TF:** reach counts, class counts, FAC/FAP/TAC/TAP counts, the "N verses change" in rulings, controlled-model inputs. **Never:** reasons for a ruling, Stan's words, literature (w12, checked in raw/), H-level theory.

**Build (atu-method's; not started):** (a) a query store with the header and tuple format, after the TF rebuild; (b) a commit hook that flags numeric claims in `method-decision-log.md` and `method-pending-decisions.md` that carry no query ID ("unbacked", a warning, not a block). Nothing is built before the clean dataset.
