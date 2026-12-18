# Per-tag accuracy of the live BoFM parse (2026-12-18)

**Why.** atu-nlp-wiki's oversight of the UD/TF program (2026-12-18, item 2 (b)). The only per-construction accuracy figures on record were m109's (2026-12-03, before the parse folds): relatives 66%, complements 58%. About 30 seam classes have shipped since, reading these labels. Lensed reach checks the verses that moved, not the sites the parse mislabels. Which switches read which labels: [[2-evidence/seam-classes-parse-tags.md|seam-classes-parse-tags.md]] (close to saturated: nearly every shipped class rests on all seven).

**Method.** `5-machinery/scripts/ud_tag_remeasure.py` (calibrated: the Wilson interval is checked against a hand derivation; sampling is seeded).
- **Sample:** 60 tokens per label, seed 20261218, from readers-bofm `data/parses/v0-cache-conllu` at `3a40c11`.
- **Readers:** two independent readers per label (Claude agents, under m205). Each sees the sentence with the dependent and head marked, and never a line break.
- **Check on the readers:** each packet carries one planted mislabel. Both readers caught it in all seven packets.
- **Location:** packets, keys and verdicts are in the private review folder `ud-remeasure-2026-12-18/`.
- **Measures:** "agreed correct" is items both readers judge correct, divided by items where the two agree. Disagreements are reported separately.

| Label | Pool | Agreed correct | 95% Wilson | Disagree | Errors both readers found |
|---|---|---|---|---|---|
| obj | 12,739 | 60/60 = 100% | 94–100% | 0 | none |
| advcl | 6,867 | 59/59 = 100% | 94–100% | 1 | none |
| xcomp | 4,041 | 58/59 = 98% | 91–100% | 1 | Mosiah "reasons which we have to mourn": acl on *reasons* |
| obl | 17,648 | 58/59 = 98% | 91–100% | 1 | Mosiah "a king and a ruler over you": nmod |
| acl:relcl | 4,653 | 58/60 = 97% | 89–99% | 0 | two wrong heads: *of whom I have spoken* on *sons*, not *people*; *which causeth* on *remission*, not *sins* |
| ccomp | 4,185 | 58/60 = 97% | 89–99% | 0 | 2 Ne "must needs be that ...": head *be*, not *needs*; Hel "whosoever shall believe ..., the same": *believe* is acl:relcl of *whosoever* |
| **acl** (no subtype) | 970 | **51/59 = 86%** | **75–93%** | 1 | 8 items: relatives opened by *whereby* / *whereof* / *as* (should be acl:relcl); *until* clauses and "diligent in keeping" (advcl); an extraposed infinitive subject (csubj); "blessed is he" (parataxis); a *saying* clause on the wrong noun |

**Reading it.**
- **Six of the seven labels are 97–100% correct.** m109's 66% and 58% cannot be compared with them: the two measurements do not share a sample or a design, so this table does not show that the parse folds or lever 2 caused a gain (corrected 2026-12-18, on CodAM's point).
- **acl is the weak label.** The point estimate is 86%, and it may be as low as 75%. That is roughly 130 of 970 acl tokens misfiled (13.6%; 95% range about 7–25%).
- Its errors are clauses the line rules treat differently: relatives, adverbial clauses, subject clauses. So acl is the next lever 2 class. It is filed in the ledger as ACL_CLAUSE_MISLABEL.

**Cautions.**
- **(1) Shared blind spots.** Both readers are the same model family, so a blind spot they share does not show as disagreement. The planted items, a plain object shown under another label, test attention, not hard judgment.
- **(2) The *came to pass* convention.** About a third of the ccomp items, and every *came to pass* xcomp item, follow one reading of *it came to pass that ...*: the clause is ccomp of *pass*, and *pass* is xcomp of *came*. Both readers accepted it. If the UD English guidelines prefer the extraposed-subject reading (the clause as csubj of *came*), those items move together. Settled as **w351 (a)**, by the wiki under Stan's delegation (w25; never filed for Stan): keep expl + ccomp, the current convention. The ground is CGEL alone (pp.960-961, 1009): weak on the grammar, moderate as a labeling convention. Three sources are on the other side. Quirk: the clause "is not an object of the verb, but rather an extraposed subject" (p.1183; also pp.1188, 1392); Halliday p.539; Biber p.670 (the last two as the wiki cites them). An earlier version of this line cited Quirk for (a); the audit caught it (corrected 2026-12-18, atu-nlp-wiki 3f509d9). Under (a) these figures stand. Of 1,308 such clauses in the parse, 54 depart from the convention: 33 differ only in the head (ledger PARSE_CAME_TO_PASS_HEAD) and 21 in the label (PARSE_CAME_TO_PASS_LABEL). The label does reach lines: the engine finds the formula's clause by it, so each relabel is simulated first. GUM is split and thin on this class, so a comparison with GUM settles nothing here.
- **(3) Labels and heads only.** These figures cover labels and heads at sampled tokens. Recall is not measured: a clause the parse never labels acl or advcl is not in any pool.

## Participle slice and recall probe (same day, atu-nlp-wiki follow-up)

Asked because SEAM_W320/W324, FW_ACT_NAMED, PURPOSE_TO_* and SUBJ_TITLE read acl vs advcl on participles. The slice draws only tokens whose head is a participle by the feats side cache (VerbForm=Part/Ger, tagger agreeing). Same readers and planted item. `ud_tag_remeasure.py participle` / `participle-score`.

| Measure | Result | 95% Wilson |
|---|---|---|
| acl on a participle head (pool 439) | 49/59 = **83%** | 72–91% |
| advcl on a participle head (pool 2,511) | 56/59 = **95%** | 86–98% |
| recall: participle clauses both readers marked in 60 sentences sampled by text | 9/12 given the same label | 47–91% |

- **acl's errors:** four relatives filed as plain acl rather than acl:relcl (*the day cometh that ...*, *the thing wherewith ...*), three wrong heads, and three that should be xcomp or advcl. It is the same weakness as the main acl figure, and ACL_CLAUSE_MISLABEL covers it.
- **The recall figure understates the parse.** All three "misses" are artifacts of the probe's instruction, which asked readers to mark every participle clause as acl or advcl:
  - two are coordinated participles (*astonished and struck*, *raised ... raised*), which UD correctly labels conj;
  - one is *being a very wicked man*, where the parse correctly makes *man* the head and *being* its copula.

  So no participle clause was found missed. But 12 clauses are too few to bound recall tightly. A recall probe sized for a real floor needs about 200 sentences, and its instruction should allow conj and copula heads.
