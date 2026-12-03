# Proposal: framework §2 takes in wiki w52 (S-h adjunct phrase), w53 (*even*-phrase afterthought) and w54 (where a time discontinuity scores)

**Decision:** m100 (decided under Stan's delegation; applied only after the two-lens §7.3 audit passes)

**Status:** revision 3, **APPLIED** to `1-method/framework.md` on 2026-12-02. Final confirm round: guard-integrity PASS, atomicity PASS. The history below is kept as the audit record.
- Round 1 (on revision 1): guard-integrity PASS-WITH-FIXES, atomicity PASS-WITH-FIXES, no guard relaxed. Revision 2 took those fixes and added w54.
- Round 2 (on revision 2): both PASS-WITH-FIXES (minor). Revision 3 takes those fixes.

**Source rulings:** atu-nlp-wiki w52 and w53 (commit 4a22cd8) and w54 (commit cda1397), in `atu-nlp-wiki/wiki/seam.md` §§ "Which insertions count as S-c", "An *even*-phrase that adds to a filled slot (decision w53)", "S-h Adjunct phrase (decision w52)", and the Framing motivation. All three came from Stan's Mosiah 18 reactions, which readers-bofm recorded in f6c4129:
- break at 18:9 "/ even until death";
- break at 18:10 "/ as a witness before him";
- no break at 18:7 "after many days / there were".

**What changes:** the licence in step 1, and one motivation in step 3. No guard (step 2) is relaxed. Both new seams sit below the clause, so a break at either is taken only when a motivation or size pressure carries it past the corpus's threshold (m87).

## §2 step 1, S-c: sentences added

Current text ends: "It is also the seam before a vocative, but the vocative stays on its clause's line, as the form-of-address rule below says (m65)."

Add after it:

> It is also the seam before an *even*-phrase that adds to a slot already filled: an afterthought, at whatever distance it stands from the phrase it adds to (w53, `[ours]`; Mosiah 18:9 "at all times and in all things, and in all places that ye may be in, / even until death").
> - The slot is judged in the clause of the earlier filler, looked for in the *even*-phrase's own clause and the clauses it is embedded in. It is one of a closed per-corpus list (time, place, manner, extent), keyed on the preposition and the head noun. An *until* or *till* phrase counts as the time slot. Where the list cannot place the slot, the case goes to v3/v4 (m41).
> - Where *even* focuses a phrase that fills an empty slot, or a word inside a constituent (*not even one*), it opens no S-c seam; a heavy phrase may still open S-h.
> - When a registry marker opens the *even*-phrase (*yea, even*), the seam falls before the marker, never between them (1 Ne 5:14 "a descendant of Joseph; / yea, even that Joseph").
> - Inside a subject, or a fronted object whose verb is still to come, the w53 case opens no seam; m40, m93, m97 and the bare-pronoun bar (S-g) decide as they stand. This admits nothing of the a63 candidate.
> - w53 adds no §2.2 marker, and readers-bofm's a2 (*even* is an amplifier like *yea*) is untouched.

## §2 step 1: S-h added after S-f

> - **S-h adjunct phrase** (w52; `[ours]`: carrying Marschall's T3(b) over to English narrative): before a phrase that depends on its clause's predicate as an adjunct, placed after the predicate and everything it requires, when the phrase has a dependent of its own beyond its head word (T3(b); Levelt-1989 p.304). Its clause may be finite, non-finite or copular. Mosiah 18:10 "being baptized in the name of the Lord, / as a witness before him that ye have entered into a covenant with him". Lowest rank.
>   - **What counts as a dependent:** a modifying noun or prepositional phrase, a relative or other clause, a numeral, a compound.
>   - **What does not count:** the preposition itself (*according to* included), a determiner, a possessive, a focusing word, or a later coordinated member. An attributive adjective does not count until m84's redraft settles the count.
>   - **What the predicate requires** is read off a closed per-corpus list of verbs that take a prepositional complement. It is the same list that feeds the bar on an obligatory prepositional complement (§2 step 2 (a)), and it is calibrated before use (m23) with a known-bad case from that bar.
>     - It includes verbs whose place or direction phrase is obligatory (*put*, *set*, *lay*). 2 Ne 8:23 "I will put it / into the hand of them that afflict thee" is barred.
>     - On a listed verb, the complement is required and S-h does not open before it. On any other verb, a prepositional phrase is an adjunct.
>     - An S-h break before a required complement of an unlisted verb is a defect, never a licensed seam: the bar at §2 step 2 (a) still holds, and the fix is to add the verb.
>   - **Where it does not open:**
>     - before a bare phrase ("until death", "according to his works");
>     - before a phrase on a noun;
>     - anywhere inside a subject, or inside a fronted object whose verb is still to come (m40, m97);
>     - before the predicate of an absolute clause (w51). Detection is the corpus's closed list of distributives. Any other *every* / *each* + noun + phrase sequence that is not the object of a verb or a preposition goes to v3/v4 (m41). A governed one ("render to every man according to his works") is an ordinary adjunct site (w51).
>   - In BoFM, readers-bofm's BOFM-EP-1 weighs whether it is used before *according to*.
>
>   No reader applies S-h or the w53 case until its per-corpus calibration (§7.3 #11). BoFM's calibration is the w37 simulation. It passes when the simulation reproduces the breaks at Mosiah 18:9 and 18:10, and makes no break after the frame at 18:7, after *every one* at 18:27, or before "according to his works".

## §2 step 1, the ranking sentence

"Seams are ranked after Levelt-1989 p.304: the end of a clause, then the end of a sentence constituent, then the end of a phrase." becomes "… then the end of a phrase (S-h, ranked lowest)."

## §2 step 3

- "**At a seam below the clause (S-b to S-g)**" becomes "**At a seam below the clause (S-b to S-h)**".
- The first motivation, "discontinuity of time, place, participant or action (matrix D3);", becomes:

> discontinuity of time, place, participant or action (matrix D3). A discontinuity of time scores the break before a point of departure, never the break between the frame and the clause it opens. A point of departure here is an S-d fronted adverbial whose slot, on the slot list above, is time. The S-d seam after such a frame stays licensed and is taken only on size or another motivation (w54; Levinsohn-2000 §2.2; Mosiah 18:7 "after many days there were"). A frame that is a clause keeps S-a's default (§2 step 3);

## Collision check against atu-method rulings

- **m40 / m93 / m97:** S-h does not open inside a subject or a fronted object. The w53 case defers to them there (in the canon text).
- **Class 1 (vii) / m80:** a w53 break opens an S-c aside. Unless the aside ends its sentence, the break after it must be licensed and guarded. At 18:9 that break is "even until death, / that ye may be redeemed", an S-a seam.
- **§2.2 registry / readers-bofm a1 and a2:** no marker is added. The *yea, even* order is fixed: the seam falls before the marker.
- **Grammar bars:** S-h opens only after everything the predicate requires, so the bar on an obligatory prepositional complement is untouched. A line ending on *even* stays barred (the focusing-word bar).
- **w51:** absolute predicates are excluded by name, and undetected cases go to v3/v4.
- **m84:** the adjective count follows m84's open question.
- **m99:** untouched.
- **w54:** narrows where D3 scores. The S-d seam is not removed. No published line changes automatically (m41).

## Audit responses

**Round 1 (revision 1 → 2)**

| Finding | Response |
|---|---|
| Guard 1: "*even* is not a §2.2 marker" overreaches and collides with readers-bofm a2 | Adopted: "w53 adds no §2.2 marker; a2 is untouched" |
| Guard 2: a seam between *yea* and *even* (1 Ne 5:14) | Adopted: the seam falls before the marker |
| Guard 3: the subject note was only in the collision list | Adopted: moved into the canon text; a63 is not admitted |
| Guard 4: `[ours]` tags and per-corpus gating were missing | Adopted, for both |
| Guard 5 / Atomicity 1: the dependent count was undefined | Adopted: what counts and what does not; the adjective follows m84 |
| Guard 6 / Atomicity 7: dropped clause "a heavy phrase may still open S-h" | Adopted |
| Atomicity 2: adjunct vs complement | Adopted, with the direction corrected. A closed list of verbs that take a prepositional complement marks complements; off the list, a phrase is an adjunct. The auditor's "off the list → v3/v4" would send nearly every site to review. |
| Atomicity 3 and 4: the slot test; misattachment at 18:9 | Adopted: a closed slot list; judged in the earlier filler's clause; *until*/*till* is time; else v3/v4 |
| Atomicity 5: "baptized / in the name of the Lord" also qualifies as S-h | Not adopted as a must-not: Stan has not ruled it. Step 3 decides it by motivation or pressure, and the simulation sheet will show it |
| Atomicity 5: non-finite and copular clauses | Adopted |
| Atomicity 6: detecting absolutes | Adopted: the closed distributive list, else v3/v4 |
| Atomicity 8: the scope of the subject exclusion | Adopted ("whose verb is still to come") |

**Round 2 (revision 2 → 3)**

| Finding | Response |
|---|---|
| Guard (b)1: verbs with an obligatory place phrase (*put*, 2 Ne 8:23) would open S-h | Adopted: the list includes them; it is the same list as the complement bar; a missing verb is a calibration defect and the bar holds |
| Guard (b)2: the w54 "taken only" could override a clause frame's S-a default | Adopted: a frame that is a clause keeps S-a's default |
| Atomicity (a)2: one list for S-h and the complement bar, with a known-bad case | Adopted |
| Atomicity (a)3–4: how far back the earlier filler is looked for | Adopted: the *even*-phrase's own clause and the clauses it is embedded in |
| Atomicity (a)5: list "baptized / in the name of the Lord" as a named row | Passed to readers-bofm for the simulation sheet |
| Atomicity (a)6: a governed *every man* would go to review | Adopted: a governed sequence is an ordinary adjunct site (w51) |
| Atomicity (b)1: "govern" was unclear inside a subject | Adopted: the w53 case opens no seam there |
| Atomicity (b)4: the gate had no pass condition | Adopted: the five Mosiah 18 and w51 cases |
| Atomicity (b)6: "point of departure" was undefined for the engine | Adopted: an S-d fronted adverbial whose slot is time |
