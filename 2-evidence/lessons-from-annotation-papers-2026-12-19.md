# What the vault's corpus-building papers say about how we work

**Asked by Stan, 2026-12-19:** "Are there lessons from some of the research papers in the vault that explicitly or implicitly describe the process of computational linguistic analysis in ways that should inform or refine our workflow?"

**How it was answered.** Claude read the process passages in the papers; CodAM looked at the engineering side first, without seeing Claude's view. The quoted pages were opened on 2026-12-19. The papers are in atu-nlp-wiki `raw/`. Measures of our code are from readers-bofm d147f1c. What to do about it is decision **m216**.

**Corrected the same day** after the wiki's review: lesson 1 and step 2 were wrong about what we already knew, and two quotations needed their full context.

## What they already support

| Our practice | Source |
|---|---|
| Grammar rules on top of a standard parser, then a few word-based rules, leaning toward fewer breaks | Tofiloski-2009 pp.78, 80 |
| Correcting a good parser's output instead of marking from nothing | Reported in Zeldes-2025 p.41, citing Mikulová et al. 2022, in a passage on finding connectives: correcting strong automatic output "outperforms purely manual annotation due to tool consistency" |
| A sealed test part, scored once; repairs chosen from a separate part | Jurafsky-2026 p.45: "we only want to run our model on the test set once, or a very few number of times" |
| The person who marks the gold isn't the one who builds the engine | Tofiloski-2009 p.78: the annotator "was not directly involved in the coding of the segmenter" |
| Form before interpretation, small units before large | Kingham-2018 pp.4-6 |

## Five lessons we have not taken

**1. Find out which layer an error comes from.** The segmenter papers score the same rules on an automatic parse and on a better one:
- Two older systems gained under two points from a perfect parse (84.41 to 86.07; 83.1 to 84.7; Tofiloski-2009 p.77, reporting Subba and Di Eugenio 2007 and Soricut and Marcu 2003).
- Tofiloski's own system scored .83 with one parser and .80 with another (Table 1, p.79).
- In the 2025 shared task the mean was 91.57 with treebank parses and 87.38 on plain text (Braud-2025 p.1). Part of that gap is sentence splitting, which the plain-text track also lacked (p.8).

So the parse matters, but most of the error in those systems lay elsewhere.

**We already had part of our own answer**, and the first version of this file missed it. `bofm-parse-accuracy-2026-12-15.md` checked 69 places where Stan's lines differ from the engine's. Four were confirmed parse errors (5.8%, 95% interval 2.3 to 14.0), and allowing for ones the check could miss, at most about 11 (about 16%). None of the confirmed errors had yet been shown to move a line. The rest are rules and judgment. What we don't know is how that larger part divides: a wrong rule, a missing rule, a rule that is built but doesn't fire, or a line that could go either way.

**2. One stage, one kind of decision.** Text-Fabric keeps the text's skeleton apart from each feature, "isolated as a kind of module" (Roorda-2026 p.7). The Amsterdam Hebrew database generates its combined form from separate analysis files (Kingham-2018 p.6). Ours has run together:
- `seam_sim.py` has 37,489 lines. Its 71 calibration functions are about 40% of it, so tests and rules live in one file.
- A hand sample of 92 parse corrections (substrate.md section 2) held 27 that were line rulings written into the parse.
- The publisher starts the engine a second time to recheck the edition (m215).

For scale, the published segmenter is 12 syntactic rules and a few word lists (Tofiloski-2009 p.78), in a program of 1,131 lines. It does a coarser job, so this is a comparison of shape and not a target.

**3. Give a doubtful class one default, and publish what is known to be uneven.** The Penn historical corpora "avoid subjective judgments"; in doubtful cases they leave the structure out "or we use default rules to decide the case for search purposes"; and they want revisions "always to add information, never to change it" (Santorini-2022, general introduction). They also publish a page of known inconsistencies and release anyway. Their defaults make a corpus searchable; they don't show that a default is right for a reader. And we can't leave a case out, since a line must either break or not. Hoek-2018 (p.383) adds a third way: have the program flag the constructions it can't settle, so that "only the crucial parts" go to a person. UD's authors add that "it is very easy to come up with a proposal that improves UD on one of these dimensions" (de Marneffe-2021 p.303). We store doubt verse by verse: 1,731 of 6,604 verses (26%) carry a hold (1,337) or a pin (395; one verse has both), and 158 classes of defect are open, 131 of them with no count of the verses they reach.

**4. Settle the rules, then measure.** Adding rules while the data are being marked breaks the first condition for showing that others would get the same result (Artstein-2008 p.574, after Krippendorff). Refining the manual by discussion is normal, but as its own phase (Marcu-1999; Zeldes-2025 pp.41-42, where a second trial followed the revision). Carlson-2003 (sec. 3.1) did it in three steps: a preliminary corpus of 100 documents, a one-month reassessment that measured consistency and refined the rules, then the tagging itself, with the 100 done again. Our framework grows as gold is read, so a score should name the framework version it was made under. The parse test set has this limit too: its main readers marked under sheet 1.0 and the key was settled under 1.2.

**5. Someone else has to be able to apply the rules.** Tofiloski's guidelines went to two graduate students with "no direct knowledge of the project": kappa .85 across the three (p.78). Artstein-2008 (p.575) warns that experts who have worked together may agree because they know the purpose, not because the instructions are clear. This is the wiki's w347, which waits for Stan. Nothing here decides it.

## Where they do not help

- None of them says where an ATU line should break. Their units serve discourse relations or search, not reading aloud.
- Their figures can't be set beside ours: other texts, other units, other scoring.
- They don't settle the repository layout, the choice of parser, or who builds what.

## What follows (m216)

In this order, one change at a time. None of them may move a published line except through the usual gate.

1. **Finish the speed work already under way** (m214, m215): the engine's output is kept and reused, and the edition is checked after the engine.
2. **Sort the departures by cause** (the wiki's design; how we measure is its call). Take every place where the engine's line differs from Stan's frozen line in the development chapters. Never use a sealed chapter; verses waiting for a blind retest are counted, never shown. Two readers of different model families sort each one without seeing the engine's reason:
   - the parse is wrong;
   - the parse is right, and a rule is wrong or missing;
   - a rule is built but doesn't fire;
   - Stan's line goes against a ruled rule;
   - either line is defensible.

   Where the parse is wrong, correct it, rerun, and record whether the line changes. Report how often the readers agree, intervals by chapter, and places helped and places hurt, not only the difference. Start from the sorting of 2026-12-15. This replaces the first plan, a run on the 40 hand-checked sentences with the live and the corrected parse. Only 4 of their 76 clause-seam arcs are wrong, so that run would have found little whatever the truth; and the rules were tuned on the live parse, which counts against a corrected one.
3. **Sort the open classes four ways:** fix, give one default, flag for a reader, or accept and list. A class goes to "accept" only if no ruling is broken. Accepted ones go on one known-issues page. Any new default is a rule, so it goes to the wiki and then Stan first.
4. **Parse corrections as a layer of their own:** parser output kept as it was, one file of corrections tied to fixed words, and the working parse generated from the two. Line rulings may not enter it. First step: build the next approved class both ways and require identical results.
5. **Tests out of the engine file,** one family at a time, with the same cases passing and the same planted faults caught. Shipped switches are retired along the way.

CodAM designs 4 and 5. Claude does 2 and 3. CodBM builds, readers-bofm reviews and publishes, on the w353 terms.
