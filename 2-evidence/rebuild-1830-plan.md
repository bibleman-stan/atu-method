# The 1830 base text: plan and migration checks (w272, m219)

Owner: atu-method. Builder and publisher: readers-bofm. Order: text, then parse, then rules, then measurement (m219). The list of dependencies and the checks are CodAM's review of 2026-12-19, taken at readers-bofm d147f1c.

## Where it stands

| Step | Who | Target | State 2026-12-19 |
|---|---|---|---|
| Align the 1830 transcription with the current text | atu-method | done | 4,589 differences; 2,930 of 6,604 verses differ |
| Classify the differences | atu-method | done | 1,111 in 928 verses are doubtful and need the page |
| Read the doubtful ones against the 1830 page images | atu-method | 2026-12-20 | under way, eight readers |
| Build the base files | readers-bofm | 2026-12-21 | waits on the readings |
| Stan sees the changed wording | Stan | 2026-12-21 | nothing publishes before it (w272) |
| Parse again; move the hand corrections | readers-bofm | 2026-12-22 | |
| Test the EDU parsers as a possible baseline (a test; adopting one is Stan's decision) | atu-nlp-wiki | date owed | needs only the proofread text |
| First rules on the new base: w361 (b), w143 (b), two *lest* verses | readers-bofm builds, atu-method gates | dated from the EDU test | |
| Purge code and rules that only kept pinned verses in place | readers-bofm lists and removes, CodAM audits, atu-method decides | after m217 is live | must not delay the text |
| Frozen chapters | Stan | waits on w346 | 174 verses change, before proofreading |

The proofreading is blind: each reader sees the words either side of a gap and copies what the page prints there. Neither the transcription nor the current text is shown. Eighty places of known kinds (*which/who*, *saith/said*) are mixed in, to catch a reader who writes from memory. Any answer that differs from the transcription is read again. Differences first filed as spelling are read too, except the well-known older spellings (*judgement*, *travelled*). Sixteen whole pages, drawn at random, are copied out and compared with the transcription, because a place where the transcription wrongly agrees with the current text appears on no list of differences.

## Before the text is swapped

1. m217 is finished. Its output is the reference edition on the current text.
2. The source, parse, engine and output revisions are recorded as one baseline.
3. The engine checks which text it is reading. `read_v0()` in bofm_generate.py must not rebuild the text from the parse cache when the source folder is missing: that could bring the old wording back unnoticed. The edition is named and its digest must match.
4. Every hand correction to the parse is accounted for: carried over unchanged, remapped and checked, obsolete, or unresolved. None is moved by verse and word number alone.
5. The plan for the audio is settled. The recordings speak the current wording (239 chapters, a paid text-to-speech service), so changed verses would be read aloud differently from the page until they are recorded again.
6. The wording restorations that `read_v0()` lays over the current text are retired or checked one by one. On the 1830 base, a departure is made only under w280 and w281, and each is listed.

## What is tied to the current words

| What | Files | Treatment |
|---|---|---|
| Word identity and position | data/parses/v0-cache, v0-cache-conllu, v0-feats | regenerate together |
| Corrections to single words | audited-tokens.json, audit-exceptions.json, 5-machinery/parse/ledger.jsonl, lemma-corrections-tokens.tsv, a61-parse-overlay.json | remap, check each |
| Word lists and permissions | lemma-corrections.tsv, normalizer-table.json, did-chain.json, suffer-permission.json, prep-list-membership.json | keep the policy, recompute where it applies |
| Judgments keyed by clause text | describe-identify.json, participle-supplement.json | at risk even where the clause itself is unchanged, because the key includes the sentence around it |
| Test fixtures | anchor-registry.json, ruled-cases.tsv, the calibration files, phrases inside seam_sim.py | separate the historical ones from those that must pass on the new text |
| Built output | v4-assembled, v5-published, step provenance, the next TF release, pages, search | rebuild; older TF releases stay as they are |
| Audio | 239 chapter timing files (text, verse, line number) | see step 5 above; a new layout alone can put the highlighting out of step |

## Measurement

Measured apart at each stage: the text change, the new parse, the transfer of corrections, the rules. Otherwise a gain in one stage can hide a loss in another. Set point 1 of the parse study waits for the new parse (atu-nlp-wiki). The first build on the new text is made from scratch, not from saved output, and saved output must be refused when one word of the source changes.
