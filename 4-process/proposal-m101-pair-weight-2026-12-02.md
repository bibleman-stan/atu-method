# Proposal: a step-3 weight that holds a verb pair under one shared modal or auxiliary

**Decision:** m101 (decided under Stan's delegation; applied only after the two-lens §7.3 audit passes, with the joined sites in hand)

**Status:** revision 2. Round 1 (on revision 1 and readers-bofm's site list): over-merge FAIL, atomicity FAIL. Revision 2 tightens the wording; the simulation is re-run and re-audited before anything is adopted.

**Why:**
- Stan's Mosiah 18 reaction (readers-bofm f6c4129) wants "that ye will serve him and keep his commandments" (18:10) kept on one line.
- No grammar bar holds it. Neither verb is bare: framework §2.1 defines a bare coordinated verb as having "no complement or adjunct of its own". So m37 (c)'s shared-auxiliary bar does not fire. (atu-method withdrew a contrary reading on 2026-12-02 after readers-bofm's pushback.)
- In readers-bofm's simulation (05a652c), the break scores 5 against a threshold of 5: S-b 1, own dependent 1, a67 1, pressure 2.
- m92 fits the BoFM numbers to Stan's own lines first, and always by a criterion, never by a fix to one verse.
- The narrowest criterion readers-bofm found is a −1 weight on a two-verb pair under one shared modal or auxiliary with neither verb bare. It holds 18:10 (5 → 4). It does not hold a longer line that carries the same shape: 18:23 "observe the sabbath day, / and keep it holy" goes from 6 to 5 and still splits. Its cost is to be re-measured under revision 2 (round 1 found the first count unreliable).

**Grounding:** Marschall's phrase-côla include members "grouped by two", and her examples keep coordinated pairs whole (Marschall 2024, 152–153). Framework §2.1 already cites this as a fair analogue for m84's variant (ii). The transfer from nominal pairs to verb pairs in English narrative is `[ours]`.

## §2 step 3, "Weights tagged `[ours]`": one bullet added

> - a pair of verbs that share one auxiliary or modal, where the second verb's object refers back to the first's: −1 (m101; Marschall 2024, 153, "grouped by two"; Mosiah 18:10 "that ye will serve him and keep his commandments"). All of these must hold:
>   - both verbs are non-finite and governed by the same auxiliary token: a base form after a modal or *do*, or a participle after *have* or *be*;
>   - there are exactly two members, joined by one coordinator. The second member has no subject, auxiliary or clausal complement of its own;
>   - neither verb is bare (§2.1). Only each verb's own dependents after it count; an object after the second verb, when the first verb has none, is shared and does not count for the first;
>   - the second member's object, or its possessor, is a pronoun that refers back to the first member's object or oblique: the same pronoun lemma, or a third-person pronoun agreeing in number with that object's noun. A pronoun that only refers back to the subject does not count. Mosiah 18:9, "that ye may be redeemed of God, / and be numbered with those of the first resurrection", fails this condition and stays split as published.
>
>   It acts only on the break between the pair. It never acts at a clause seam (S-a), nor on a conjunct opened by a stand-alone *behold* or *yea* (S-e). A series of three or more members is not a pair: w48 and the series motivation govern it. Like every weight here, it never crosses a guard.

## What it does not do

- It never joins at a clause seam (S-a): step 3 lets no weight join there.
- It does not touch m37 (c)'s bar, which still holds every pair or series with a bare member.
- It does not reach m84's candidate class, which is still not admitted.

## Audit plan (round 2)

The two lenses run in parallel, on the bullet and on readers-bofm's list of joined sites:
- over-merge: does any joined line hold two complete parts that Stan's own lines elsewhere split?
- atomicity: can the engine detect the bullet's terms deterministically?

The weight is adopted only if both lenses pass.

## Audit responses

**Round 1 (revision 1 → 2): both lenses FAIL.** The bullet could be repaired; the simulation's detector did not implement it.

| Finding | Response |
|---|---|
| Over-merge D and atomicity 1–2: the weight fired at clause seams and joined independent sentences (1 Ne 4:32; Ether 2:22; 3 Ne 19:30) | Wording now excludes S-a and S-e conjuncts explicitly; readers-bofm to gate the code |
| Atomicity 3, 4 and 8: "shared" was untested ("did stand … and began"); a repeated auxiliary slipped through; an adjective head matched | Adopted: both verbs non-finite under the same auxiliary token; no auxiliary on the second |
| Atomicity 5 and 6; over-merge (2 Ne 26:5, Hel 13:24): chained series, and a missing coordinator | Adopted: exactly two members, one coordinator |
| Atomicity 7 and over-merge C: "neither bare" was implicit, and inherited the m37 (c) bar's miss (1 Ne 1:14) | Adopted: bareness stated, counting each verb's own dependents after it. The bar's own miss goes to readers-bofm as a fix to the bar |
| Over-merge B: 16 joins where the second verb brings a new idea (2 Ne 8:9; Jacob 3:9; Mosiah 17:1); the published 18:9 split under one *may* | Adopted: the narrowing where the second verb's object refers back to the first's. 18:10 passes; 18:9 fails and stays split |
| Over-merge: changes elsewhere in the verse (S:1430, S:1456, S:1009) | Adopted: it acts only on the break between the pair |
| Atomicity 9: the receipts disagreed (128 / 123 / 119); rebreaks were counted as joins; a held top seam blocked lower seams | readers-bofm to report the net line change and the site count separately, rebreaks apart. The held-seam behaviour is a general simulation fix |
