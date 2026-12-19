# The 1830 base text: plan and migration checks (w272, m219)

Owner: atu-method. Builder and publisher: readers-bofm. Order: text, then parse, then rules, then measurement (m219). The list of dependencies and the checks are CodAM's review of 2026-12-19, taken at readers-bofm d147f1c.

## Where it stands

| Step | Who | Target | State 2026-12-19 |
|---|---|---|---|
| Align the 1830 transcription with the current text | atu-method | done | 4,589 differences; 2,930 of 6,604 verses differ |
| Classify the differences | atu-method | done | 1,111 in 928 verses are doubtful and need the page |
| Read the doubtful ones against the 1830 page images | atu-method | done 2026-12-19 | 1,438 readings settled in `2-evidence/align-1830/proofread.tsv`: the transcription was wrong in 19, the printer in 183 (165 letter slips, 18 wrong or skipped words under w280) |
| Build the text in verses, with the one word table | atu-method (`build_1830_base.py`) | done 2026-12-19 | 6,604 verses, 268,345 words; manifest b5fb2e27736a, which replaces 654c06a8c392 (two lost "&c.", a page number, a doubled stop, *governor*, *Zenos*; found after CodAM's review). Kept outside every repository until Stan has seen it |
| Put in the readings of w364 (Stan, 2026-12-19: Skousen's accepted reading settles a text-critical question) | atu-nlp-wiki makes the list, atu-method builds (`--readings`, private) | done 2026-12-19 | 365 places in 331 verses; 268,462 words; text manifest 712c260e62d9. The list stays private, and nothing in it publishes unless it is on the public list (w366) |
| Raw machine parse, no hand corrections | atu-method (`parse_1830.py`) | done 2026-12-19 | of the private text 712c260e62d9; manifest b1eeff8ea512; every word, span and tree checked (`--check`) |
| The same parse without punctuation, for one row of the EDU test | atu-method (`parse_1830.py --no-punct-from`) | done 2026-12-19 | same words and sentences; manifest d8f17a5ad2bb |
| Build the public text for the site (w366: only readings we can source ourselves), with its own parse and gold move list | atu-nlp-wiki makes the list, atu-method builds | done 2026-12-19 | first list: 125 readings, and 4 earlier corrections left out; text manifest 421c584d69b7, parse manifest 807ee3f54fac. One rebuild is still to come, after Stan has checked more places in the printed manuscript volumes: the list then has at least 147 readings, and Alma 26:27 "thee" and Alma 38:1 "cut" go back in. Until then this text and its parse stand. Questions to Stan about returned verses come from this text only |
| Make it the base in the engine | readers-bofm | when m217 is live, no later than 2026-12-21 | |
| Stan sees the changed wording | Stan | page ready 2026-12-19 | nothing publishes before it (w272) |
| Move the hand corrections onto the new parse | readers-bofm | when the public text is final | by word alignment, checked by the word itself |
| Test the EDU parsers as a possible baseline (a test; adopting one is Stan's decision) | atu-nlp-wiki | when the raw parse exists, no later than 2026-12-23 | scores the raw and the corrected parse apart |
| First rules on the new base: w361 (b), w143 (b), two *lest* verses | readers-bofm builds, atu-method gates | dated from the EDU test | |
| Purge code and rules that only kept pinned verses in place | readers-bofm lists and removes, CodAM audits, atu-method decides | after m217 is live | must not delay the text |
| Move the frozen marks to the 1830 words (w346 (a), ruled 2026-12-19: where a changed word stands beside one of Stan's breaks, the verse goes back to them) | atu-method lists (`gold_move_1830.py`, private), atu-nlp-wiki puts the questions on the page, readers-bofm moves the marks | list done 2026-12-19 | of 382 verses, 212 keep the same words, 150 move (11 of them after Stan's "Keep them", 2026-12-19) and 20 go back to them, on the text with w364 in it. Another 69 await a blind retest and are listed apart |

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
