# Relative 'that' in four more grammars (delegated read, partly re-checked) — 2026-12-12

**Status: INCOMPLETE.** Stan (via the wiki session): "method failed to go broadly enough in the raw". The wiki is scanning all 304 PDFs in raw/ for the stems and will send per-file hits. Until that list is in, this file and [[2-evidence/relative-that-status-2026-12-12.md|relative-that-status-2026-12-12.md]] are not complete; no tagger convention or parse change until Stan rules w300 (wiki lane).

**Scope searched (so the wiki can check it):** four PDFs in `atu-nlp-wiki/raw/`, text layer via `pdftotext -layout`: Biber-1999 (LGSWE), Halliday-2014 (IFG4), Abbott-1884, Gorlach-1991. Stems: `relativ`, `that.*relative`, "the time/day/way/reason/place/year that", `relative adverb`, `conjunctional affix`, "in which / at which / for which". NOT searched: the other ~300 PDFs, including Halliday-1967/1976, Jespersen, Visser, Denison, Rissanen (the delegated agent's `find_reference.py` run showed none of the last four).

## Results (agent's report; page = printed, pdf offsets Biber −32, Halliday −20, Abbott −28)

- **Biber 1999 — relative pronoun (Quirk side), preposition omitted.** Relativizers have "a syntactic role as clause element", unlike subordinators (p. 87-88). "the time that I began; the day that he left" are the "preposition omitted" variant of adverbial-gap relatives (p. 624-625); `that` substitutes for the NP only, where/when/why for a whole adverbial. "there is no relative adverb for manner adverbials: *the way how I look at it" (p. 624).
- **Halliday & Matthiessen 2014 — a third analysis.** Relative `that` is a TH- relative item, kept apart from the "binder that" of fact clauses (fn. 17, p. 493). In "the day (that) you came" the circumstance is carried by the head noun, not by anything in the clause: "you cannot say the day which you came" (p. 500). Not a subordinator with an adjunct gap, not a clause-role filler.
- **Abbott 1884 — historical.** `that` is the old relative ("in which", "at which time") and a "conjunctional affix"; the relative drifts toward conjunction (§284, §287-288, p. 193-198). Names no adjunct gap.
- **Görlach 1991** — lists `that` among relative pronouns (p. 124); no theory.

Count: Biber, Görlach, Abbott side with Quirk on status (a relative item); Halliday differs on where the circumstance sits; none states the Huddleston–Pullum subordinator-with-gap analysis.

## Re-check by me (this turn, fresh text extraction of the four PDFs)

Found verbatim: Biber "simply to omit the preposition altogether, providing no" and "there is no relative adverb for manner adverbials: *the way how I look at it"; Halliday "relative that must be distinguished from the binder that" and "you cannot say the day which" (line-wrapped); Biber "the time that I began" (case-insensitive). **Not found by my search, unverified:** Abbott "In the day that thou eatest thereof" and "That = 'in which'" (OCR text layer is noisy; cite only after reading the page image). Other quotes in the report not re-checked.
