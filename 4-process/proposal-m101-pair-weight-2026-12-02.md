# Proposal: a step-3 weight that holds a verb pair under one shared modal or auxiliary

**Decision:** m101 (decided under Stan's delegation; applied only after the two-lens §7.3 audit passes, with the joined sites in hand)

**Status:** revision 1, waiting for readers-bofm's list of the sites it joins.

**Why:**
- Stan's Mosiah 18 reaction (readers-bofm f6c4129) wants "that ye will serve him and keep his commandments" (18:10) kept on one line.
- No grammar bar holds it. Neither verb is bare: framework §2.1 defines a bare coordinated verb as having "no complement or adjunct of its own". So m37 (c)'s shared-auxiliary bar does not fire. (atu-method withdrew a contrary reading on 2026-12-02 after readers-bofm's pushback.)
- In readers-bofm's simulation (05a652c), the break scores 5 against a threshold of 5: S-b 1, own dependent 1, a67 1, pressure 2.
- m92 fits the BoFM numbers to Stan's own lines first, and always by a criterion, never by a fix to one verse.
- The narrowest criterion readers-bofm found is a −1 weight on a two-verb pair under one shared modal or auxiliary with neither verb bare. It holds 18:10 (5 → 4). It does not hold a longer line that carries the same shape: 18:23 "observe the sabbath day, / and keep it holy" goes from 6 to 5 and still splits. It costs 128 lines book-wide, out of 26,606.

**Grounding:** Marschall's phrase-côla include members "grouped by two", and her examples keep coordinated pairs whole (Marschall 2024, 152–153). Framework §2.1 already cites this as a fair analogue for m84's variant (ii). The transfer from nominal pairs to verb pairs in English narrative is `[ours]`.

## §2 step 3, "Weights tagged `[ours]`": one bullet added

> - a pair of verbs under one shared modal or auxiliary, neither of them bare, joined by one coordinator: −1 (m101; Marschall 2024, 153, "grouped by two"; Mosiah 18:10 "that ye will serve him and keep his commandments"). A series of three or more members is not a pair; w48 and the series motivation govern it. Like every weight here, it acts only below the clause and never crosses a guard.

## What it does not do

- It never joins at a clause seam (S-a): step 3 lets no weight join there.
- It does not touch m37 (c)'s bar, which still holds every pair or series with a bare member.
- It does not reach m84's candidate class, which is still not admitted.

## Audit plan

The two lenses run in parallel, on the bullet and on readers-bofm's list of joined sites:
- over-merge: does any joined line hold two complete parts that Stan's own lines elsewhere split?
- atomicity: can the engine detect the bullet's terms deterministically?

The weight is adopted only if both lenses pass.
