# Relative 'that' in four more grammars (delegated read, partly re-checked) — 2026-12-12

**Status: raw/ scan folded in below, including the 39 image-only PDFs via OCR text.** Stan (via the wiki session): "method failed to go broadly enough in the raw". The wiki then scanned all 304 PDFs in raw/ (section at the end). [[2-evidence/relative-that-status-2026-12-12.md|relative-that-status-2026-12-12.md]] is still the two-book note and should be read with this one; no tagger convention or parse change until Stan rules w300 (wiki lane).

**Scope searched (so the wiki can check it):** four PDFs in `atu-nlp-wiki/raw/`, text layer via `pdftotext -layout`: Biber-1999 (LGSWE), Halliday-2014 (IFG4), Abbott-1884, Gorlach-1991. Stems: `relativ`, `that.*relative`, "the time/day/way/reason/place/year that", `relative adverb`, `conjunctional affix`, "in which / at which / for which". NOT searched: the other ~300 PDFs, including Halliday-1967/1976, Jespersen, Visser, Denison, Rissanen (the delegated agent's `find_reference.py` run showed none of the last four).

## Results (agent's report; page = printed, pdf offsets Biber −32, Halliday −20, Abbott −28)

- **Biber 1999 — relative pronoun (Quirk side), preposition omitted.** Relativizers have "a syntactic role as clause element", unlike subordinators (p. 87-88). "the time that I began; the day that he left" are the "preposition omitted" variant of adverbial-gap relatives (p. 624-625); `that` substitutes for the NP only, where/when/why for a whole adverbial. "there is no relative adverb for manner adverbials: *the way how I look at it" (p. 624).
- **Halliday & Matthiessen 2014 — a third analysis.** Relative `that` is a TH- relative item, kept apart from the "binder that" of fact clauses (fn. 17, p. 493). In "the day (that) you came" the circumstance is carried by the head noun, not by anything in the clause: "you cannot say the day which you came" (p. 500). Not a subordinator with an adjunct gap, not a clause-role filler.
- **Abbott 1884 — historical.** `that` is the old relative ("in which", "at which time") and a "conjunctional affix"; the relative drifts toward conjunction (§284, §287-288, p. 193-198). Names no adjunct gap.
- **Görlach 1991** — lists `that` among relative pronouns (p. 124); no theory.

Count: Biber, Görlach, Abbott side with Quirk on status (a relative item); Halliday differs on where the circumstance sits; none states the Huddleston–Pullum subordinator-with-gap analysis.

## Re-check by me (this turn, fresh text extraction of the four PDFs)

Found verbatim: Biber "simply to omit the preposition altogether, providing no" and "there is no relative adverb for manner adverbials: *the way how I look at it"; Halliday "relative that must be distinguished from the binder that" and "you cannot say the day which" (line-wrapped); Biber "the time that I began" (case-insensitive). **Not found by my search, unverified:** Abbott "In the day that thou eatest thereof" and "That = 'in which'" (OCR text layer is noisy; cite only after reading the page image). Other quotes in the report not re-checked.

## Wiki's all-raw scan (2026-12-12; read by the wiki, quote re-checked by me)

Full method, stems and file lists: `atu-nlp-wiki/admin/homework-2026-12-11/relative-that-raw-scan-2026-12-12.md`. Covered the text layer of all 304 PDFs in raw/ (first 1,500 pages each). Stems: relative / relativizer / relativizing within 60 characters of *that*; *that* within 40 characters of relativizer, relative pronoun / marker / clause / word / particle, complementizer, subordinator; *that-relative*, *relative that*, *that as a relative | subordinator | complementizer*. 106 files matched the loose pattern (mostly noise); plausible ones read. **Image-only PDFs (39, incl. Halliday-1976, Haspelmath-1995, Dooley-2023):** searched through `atu-nlp-wiki/derived/ocr/text/` (OCR, search aid only; any quotation needs the rendered page); nine files matched, all incidental, no relative-that analysis. PDFs past page 1,500 were not read. Jespersen, Visser, Denison and Rissanen are not in raw/.

- **Diessel 2001, PDF p.3 note 6 (verified here):** relative clauses "may also include a relative marker that, unlike the gap or relative (pro)noun, is not co-indexed with the head noun. Such nonreferential relative markers are sometimes classified as complementizers." He excludes that case from his definition and does not rule for English. It names a typological category close to Huddleston's reading.
- Hooper-2026 (PDF p.7) and Fromkin-2014 (PDF p.161) call 'that' a complementizer, not for relatives.
- No relative-that analysis found in Shopen-2007, Keenan-1984, Lehmann-1988, Croft-1991, Langacker-1991, Lambrecht-1994, Li-1976 or Givon-2001a by the tight pattern.

The picture is unchanged: Quirk, Biber, Görlach and Abbott take a relative item; Halliday takes a relative item with the circumstance in the head noun; Huddleston takes a subordinator with a gap, and Diessel names the same category without ruling. The wiki's w300 recommendation (a) stands; the choice is Stan's via the wiki. Status: scope is all of raw/ (text layer plus OCR text); Jespersen, Visser, Denison and Rissanen are absent from raw/.

## Ruled: w300 (a), Stan, 2026-12-12 (typed in the wiki session)

The parse follows UD's stated test, the role in the clause, for relative *that*. An argument gap (subject, object, stranded-preposition oblique) makes *that* a PRON with nsubj, obj or obl; an adjunct gap (time, place, reason, manner) makes it a SCONJ mark with an unfilled adjunct. Under it the live majority for time and place relatives (45 mark of 78) is the rule and the 33 obl PRON are the corrections; argument relatives keep PRON. It departs from Huddleston 2002 for subject and object *that* (the wiki's analysis: UD's test applied to a case its pages do not discuss). Consequences recorded by atu-method: the 33 corrections go to the correction log as silver first (w298) before any live-parse change; the relative-that class of the C6a slice (27 of 28 judged for the readers) can go to Stan as candidate corrections read against this convention; nothing is applied until Stan rules the corrections.
