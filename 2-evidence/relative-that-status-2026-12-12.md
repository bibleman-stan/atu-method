# Relative 'that': what the grammars and UD say (2026-12-12)

**Why it was asked:** the held-out token 2 Ne 24:28 id 4 'that' ("In the year that king Ahaz died") is an obl PRON in the audited fold table and a mark SCONJ in the live parse. The corpus labels 'the year/day/time that' relatives 45 mark SCONJ against 33 obl PRON (readers-bofm count on the live parse, acl class), so the parse is inconsistent either way. Read by a delegated agent from Quirk-1985.pdf and Huddleston-2002.pdf (atu-nlp-wiki raw/); I re-checked four of its quotes in the extracted text (marked below). Pages are PDF pages (Quirk printed = pdf minus 18; Huddleston printed = pdf minus 20).

## The two books disagree

- **CGEL (Huddleston 2002), relative 'that' is a subordinator with no function in the clause** (checked): "We take that in [ii] to be a clause subordinator, not a relative pronoun as in traditional grammar. It is the same marker of clause subordination as we find in content clauses" (pdf 1054, printed 1034). For time and place relatives the adjunct inside the clause is an unmarked gap: *the day [when/(that) Kim was born]*, with *that* optional (pdf 1073, printed 1053; §3.5.6 pdf 1076-1077). Not verified here: the agent's quote of argument (a) at pdf 1077 ("that relatives do not contain any overt pro-form linked to the antecedent").
- **Quirk 1985, relative 'that' is a relative pronoun that fills a clause function** (checked): "The relative pronoun that, which can often replace wh-pronouns, is a subordination marker in restrictive relative clauses ... The relative pronoun is to be distinguished from the subordinator that, which does not operate as an element in the subordinate clause" (pdf 1024, printed 1006, §14.20 (ii)). The non-functional subordinator is the appositive and content-clause one. For time relatives Quirk's pattern 7 is "antecedent + that + zero preposition: the day that she arrived" (pdf 1272, printed 1254, §17.18; checked), so the relative element is still an adverbial of the clause.
- **Both agree** that time, place, reason and manner relatives alternate between *that* and zero, and that *how* is not a relative word.
- **UD English** (fetched by the agent; its summary came through a small model, so cite only after a fresh read of the pages): pronominal relativizers (that, which, who) fill roles (subject, object, oblique); wh-adverbs take advmod; the pages as summarised have no stated rule for 'the day that' with an adverbial gap.

## What it means for the parse

- Under the Quirk and UD line a role-filling 'that' is obl, nsubj or obj PRON; under CGEL it is a mark with a gap.
- The live parse mixes both (45 mark, 33 obl PRON in time-and-place relatives), so a TF query on relative words (the relative-word tagging prep) cannot treat the corpus as one analysis today.
- Which analysis the parse layer follows is a theory choice, not a build one: atu-nlp-wiki arbitrates (lane m51). Until it rules, nothing changes in the parse; the token 2 Ne 24:28 stays at its live value; the relative-word tagger records 'that' under both readings.
