# Convention sheet for the parse test set

**Version 1.2 (2026-12-18).** Version 1.0 (555bbb7) was passed by atu-nlp-wiki, and both main readers mark under it. Version 1.1 adds entries 28 to 44 for cases the Claude readers met that 1.0 does not cover; atu-nlp-wiki passed them with five changes, all in. Version 1.2 adds entries 45 to 57 and narrows entry 19, as atu-nlp-wiki ruled on the constructions the third reader met (wiki 7d50b5c, `admin/parse-eval-sheet-1.2-rulings.md`). Only the third reader uses 1.1 and 1.2; a case that 1.2 changes is revised in the key and marked as revised. The main readers and the audit readers of both families use 1.0, so that a difference shows a miss and not a change of rule. **Not caught:** a case where both main readers agreed against an entry of 1.1 or 1.2, except in the sentences searched by their words for entries 45, 46, 49, 52 and 54. Treebank counts in section 4 are atu-nlp-wiki's, from EWT and GUM. A later change gets a new version, and the key is rescored under it. Design: atu-nlp-wiki `admin/parse-eval-design.md`.

Each convention names its ground. Readers get a copy without the grounds (`parse_eval.py sheet`), because a count such as "188 of 195" would tell them what the parse does. The grounds:
- **UD:** the Universal Dependencies English or universal page for that label, read 2026-12-18.
- **Ruling:** a wiki ruling.
- **Parse:** the choice the live parse already makes most of the time, where UD allows more than one. Counts are from readers-bofm `data/parses/v0-cache` at 9c2cefc, gold chapters left out.
- **Ours:** atu-method's choice, with nothing above to settle it.

An entry that names no ground applies UD's definitions as section 3 gives them.

## 1. What to mark

For each sentence, mark every clause. A clause is a predicate with its dependents: a finite verb, an infinitive, or a participle that has its own clause role. For each clause give three things:

- **head:** the number of its head word;
- **label:** one from section 3;
- **to:** the number of the word it attaches to (0 for the root).

Every sentence has exactly one root. Use the bare words only. The sentence limits are fixed; do not split or join sentences.

**Do not mark:**
- a participle or adjective that only describes the noun after it (*a broken heart*);
- an *-ing* word used as a noun (*the shedding of blood*);
- a participle used as a preposition (*according to*, *concerning*, *touching*);
- an address, a name set beside a noun, or *behold*, *lo*, *yea*, *verily*, *amen*.

If the words allow two readings, give the better one first and the other in `"or"`: a list of `{"label", "to"}` for the same head. If you cannot decide, add `"unclear": true` to that clause. Do not guess.

## 2. Finding the head

| Case | Head | Ground |
|---|---|---|
| *it must needs be that …* | *be* | Ruling w108 |
| Ordinary clause | the main verb, never a helping verb (*have*, *do*, *be*, *shall*, *may*, *did*) | UD |
| *be* + noun, adjective or phrase | the noun, adjective or the phrase's noun; *be* is not the head (*he **was** a wicked **man***: *man*) | UD csubj: "the root of the clause is the complement of the copular verb" |
| *being* + noun or adjective | the same: the noun or adjective | UD |
| *there was* / *there were* + noun | *was* / *were* | UD |
| *if it so be that …* | *so*; the *that* clause is csubj of *so* | project convention, 2026-12-05 |
| Clause with its verb left out | the first word left that would have depended on the verb, in this order: subject, object, other | UD |

## 3. Labels

`root`, `conj`, `parataxis`, `advcl`, `acl`, `acl:relcl`, `ccomp`, `xcomp`, `csubj`.

Two subtypes are folded in: `csubj:pass` counts as `csubj`, and `advcl:relcl` counts as `advcl`.

| Label | Use | Attaches to |
|---|---|---|
| `conj` | a clause joined to an earlier clause by *and*, *but*, *or*, *nor*, *neither*, at any level (two roots, two relatives, two participles). A joined noun or adjective is not a clause unless it has a subject, a helping verb or *be* of its own; leave it out. | the **first** clause of the set, not the nearest (UD: the first conjunct is the parent) |
| `parataxis` | a clause set beside another with no joining word; an inserted clause; *said* inside its quotation | the head of the clause it stands beside or interrupts |
| `advcl` | a clause that modifies a predicate: time, reason, condition, purpose, result, manner, comparison | the predicate it modifies |
| `acl` | a clause on a noun that is not a relative: content (*the commandment **that they should go***), infinitive (*power **to speak***), participle | the noun |
| `acl:relcl` | a relative clause: the noun has a role inside the clause | the noun or pronoun |
| `ccomp` | a clause that is the complement of a verb or adjective and has its own subject | the verb or adjective |
| `xcomp` | a complement that takes its subject from the clause above, and a predicate complement (*made him **king***) | the verb or adjective |
| `csubj` | a clause that is the subject, including one postponed behind *it* | the predicate |

## 4. Settled constructions

### The formula
1. ***It came to pass that …*:** *pass* is `xcomp` of *came*; the clause after *that* is `ccomp` of *pass*. The same without *that*. *Ground: Ruling w351. For the form without "that": Ours, on the Parse (63 of 94).*
2. **A time clause in the formula.** Before *that* (*it came to pass **when he had spoken** that they …*), it is `advcl` of *pass*; *came* is also accepted. After *that*, it is `advcl` of the main verb of the *that* clause. With no *that* at all, either is accepted. *Ground: Ours, on the Parse (26 on the formula, 11 on the other clause).*

### Clauses behind *it*
3. **Postponed subject** (*it is expedient **that ye should know***, *it must needs be **that …***, *it was told them **that …***): `csubj` of the predicate. After *it seemeth* and *it appeareth*, `ccomp` is also accepted. *Ground: UD, its example "Did it bother you that it was raining?"; w108 and w344, which call the clause a postponed subject; w351 for the split on "seem".*
   **A cleft is not this.** *It was by faith **that they obtained** …*, *it is I **that** …*: one part of a plain sentence is put after *it is* for stress (*they obtained by faith*). The clause is `advcl` of the stressed word; `acl:relcl` is also accepted. Write "cleft" in the note. Compare *it is wisdom **that** …*: `csubj`. *Ground: UD acl:relcl page, advcl:relcl on the stressed word (page marked under revision).*

### Infinitives
4. **Complement or purpose.** *began to speak*, *commanded him to go*, *let us go*, *caused them to flee*: `xcomp`. An infinitive that says why something was done (*he went up **to speak***): `advcl`. *Ground: UD: xcomp is for "complements … rather than adjuncts/modifiers, such as a purpose clause".*
5. **A command or speech verb with no person named** (*he commanded **to slay** them*): `ccomp`; `xcomp` is also accepted. *Ground: UD.*
6. **On a noun** (*power to speak*, *a desire to know*): `acl`. Where the noun has a role inside the infinitive (*things **to do***: they do the things), `acl:relcl` is also accepted. *Ground: UD for both ("a bagel to eat" is acl:relcl); the first answer follows the Parse, 218 of 276.*

### Participles
7. **Joined participles** (*having seen … **and knowing***): the second is `conj` of the first.
8. **After a verb of motion** (*came **running***, *went forth **preaching***): `advcl` of the motion verb. *Ground: Parse (113 of 142).*
9. **Set beside a subject or after a clause** (*I, Nephi, **having been born** …*; *and he departed, **taking** his family*): `advcl` of the main predicate. *Ground: UD: loose depictives are advcl, no longer acl.*
10. **On a noun, telling which one** (*the words **spoken** by him*, *a people **called** …*): `acl`.
11. ***saying*** **before a quotation:** `advcl` of the verb before it; the quotation is `ccomp` of *saying*. *Ground: Parse (188 of 195).*
12. **Preposition + *-ing*** (*by **keeping** the commandments*): `advcl` when it modifies a predicate, `acl` when it belongs to a noun (*the manner of **worshiping***).
13. **After seeing, hearing, finding** (*I saw him **coming***; *they heard him **speak***): `xcomp` of the verb when the event is what was seen or heard; `acl` when the participle only tells which person. If both fit, give both. *Ground: Ours; UD's pages are silent.*

### Relatives
14. ***who*, *which*, *that*, *whom*, *whose*, *whereby*, *whereof*, *wherewith*, *whereunto*, *in which*, *as* after *such* or *the same*, and *when* or *where* after a noun (*the time **when** …*, *the place **where** …*):** `acl:relcl` of the noun they point to, not the nearest noun. *Ground: UD.*
15. ***he who*, *they that*:** `acl:relcl` of the pronoun.
16. ***whosoever*, *whoso*, *whatsoever*, *what* (= that which):** the word fills its place in the clause above, and its clause is `acl:relcl` of it. *Ground: UD for "whatever"; Parse (121 of 122).* An indirect question (*he knew not **what they said***) is `ccomp`. Where both fit, it is the question. *Ground: UD: the interrogative reading is "the default reading if both readings are plausible".*
17. ***where* or *when* with no noun before it** (*he went **whither he would***): `advcl`.
18. ***which* pointing to a whole clause** (*and they repented, **which** caused great joy*; *which thing …*): `advcl` of that clause's head.
19. ***the time cometh that …*, *the day that …*:** either `acl` or `acl:relcl`, on *time* / *day*, is accepted, where *that* has no role inside its clause. Where *that* is its subject or object (*the day **that** cometh*), entry 14 applies: `acl:relcl` only. *Ground: Ours for the first, where UD is silent and the Parse is split, 78 and 131; UD for the second, relativizers "fill roles such as subject, object, or oblique".*

### Other adverbial clauses
20. ***for* giving a reason:** `advcl` of the predicate it explains. When *For* opens the sentence, its clause is the root. *Ground: Parse (1,034 of 1,073).*
21. **Comparison and degree.** ***as … as*, *so … as*, *than*:** `advcl` of the word compared (*more **righteous** than they were*: *righteous*). ***so … that*, *such … that*:** `advcl` of the word that *so* or *such* modifies; the predicate of that clause is also accepted. ***insomuch that*:** `advcl` of the predicate. *Ground: UD comparatives page for the first ("a dependent of the content word whose degree is being assessed"); the rest Ours.*
22. ***save*, *except*, *unless*, *lest*, *until*, *inasmuch as*, *notwithstanding*, *seeing (that)* with a clause:** `advcl`. ***save it were* / *save it be* + noun:** the noun is the head.

### Speech and content
23. **Quotation after or before its verb:** `ccomp` of the verb of saying. **Verb of saying inside the quotation:** the quotation keeps its place, and *said* is `parataxis` of its head. Judge by this sentence alone: *saith the Lord* at its end counts as after the quotation, even if the speech runs on. *Ground: UD.*
24. **More than one independent clause in a quotation:** the first is `ccomp`; a later one is `conj` of it with a joining word, `parataxis` without one.
25. ***I would that ye should …*:** *would* is the main verb and the clause is `ccomp` of it. *Ground: Parse (67 of 67).*
26. ***cause that*, *grant that*, *see that*:** `ccomp`.

### Side by side
27. ***therefore*, *wherefore*, *thus*, *nevertheless* without *and* or *but*:** adverbs, so the clause is `parataxis`. ***yea* + a clause that says it again:** `parataxis`; `conj` is also accepted.

### Added in version 1.1
28. **A joined set.** Every later member is `conj` of the first, also where *and* stands only before the last. **A smaller set inside a larger one** (two verbs that share a subject, a helping verb or an object of their own): the later member goes to the first of the smaller set; the first of the whole set is also accepted. *Ground: UD conj page, which hangs C on B in (A, (B, C)); the second answer Ours.*
29. **A clause with *therefore* or *wherefore* after a joined set:** on the first clause of the set; the clause just before it is also accepted. *Ground: Ours.*
30. **Also helping verbs:** *ought*, *need* and *durst* before a bare verb (or *ought to*), and *get* before a passive participle. The verb after them is the head. *Need to* and *dare to* are main verbs. *Ground: UD AUX page; "ought to" Ours.*
31. ***be about to* + verb:** *about* is the head; the verb is `xcomp` of it. *Ground: treebanks, 10 of 10 for the head.*
32. **A clause or infinitive that is the predicate of *be*** (*his design was **to destroy** them*, *the cause is **that they fell***): its own head is the head of the whole sentence part, and *be* is not. Do not mark it a second time. *Ground: UD, "does double duty as the head of the outer copula construction".*
33. ***be* left out** (*great their joy*): the adjective, noun or phrase that *be* would have joined to the subject is the head. *Ground: UD simple-syntax page, "the predicative nominal is treated as the head of the clause".*
34. **A helping verb or *do* standing alone for a whole predicate** (*as they **did***): it is the head. *Ground: UD.*
35. ***be* with no predicate, or meaning *exist*:** *be* is the head. *Ground: UD.*
36. **A clause behind an object *it*** (*they thought it wisdom **that** …*, *… **to go***): a *that* clause is `ccomp` of the verb; an infinitive is `ccomp` of it, and `xcomp` is also accepted. *Ground: UD for the that clause ("I find it offputting that he's so self-satisfied"); treebanks for the infinitive, 8 ccomp and 2 xcomp on the verb.*
37. ***-ing* with its own object and no *of*** (*the **keeping** the commandments*, *his **slaying** them*): a clause, whatever stands before it. Label it by its place: `csubj`, `ccomp`, or `advcl` / `acl` after a preposition. In a list of plain nouns it is left out. *Ground: with a possessive, treebanks (8 cases, all clauses) and Quirk 17.54; with "the", Ours.*
38. ***as if*, *than*, *as*, *rather than* + a phrase with no verb:** no clause. With any verb, `advcl`; but ***rather than* + a verb** is `conj` of the clause it is weighed against, and `advcl` is also accepted. *Ground: UD comparatives page; for "rather than", treebanks, 12 conj and 5 advcl.*
39. **Predicate complements after *as*, and after *have* or *get* with an object** (*esteemed them **as dross***, *had it **written***): `xcomp`. *Ground: UD xcomp page, "I regard her as honest". The treebanks mark a noun after "as" obl, so no clause, in 102 cases; the report gives the cases on this entry apart.*
40. **Two adverbial clauses with no joining word:** both on the same predicate. If the second only makes sense as serving the first, it goes on the first. *Ground: Ours.*
41. **A main clause after its condition, opened by *and then* or *then*:** still the main clause; the *if* clause is `advcl` of it. *Ground: Ours.*
42. **No main clause in the sentence:** the root is the head of the first clause or phrase that depends on nothing else there. A subject begun and then begun again is one clause. *Ground: Ours; UD asks only for exactly one root.*
43. **Content after *bear record*, *give commandment*, *make known* and the like:** `acl` of the noun; `ccomp` of the verb is also accepted. **A clause that spells out *this* or *all*:** `acl` of that word. *Ground: UD acl page, "the fact that nobody cares", and treebanks, 29 to 1; the second half Ours.*
44. **Two verbs of saying on one quotation** (*the words which he spake, **saying** …*): the quotation is `ccomp` of the one nearest before it. *Ground: Ours.*

### Added in version 1.2
45. **A bare *nay*.** Before a clause of the same reply it is left unmarked, like *yea*; the clause is `ccomp` of the verb of saying, and where it opens with *for*, `advcl` is also accepted. With nothing after it, *nay* is the quotation: `ccomp`. *Ground: UD, "Quoted content is considered to be ccomp even if it is a sentence fragment"; treebanks, 12 ccomp, 5 discourse, 3 other.*
46. **A pronoun or adverb as the predicate of *be*** (*so was it*, *he **that** it was*): it is the head, never *be*. **An adverb before a place phrase** (*they were **there** in the wilderness*): the adverb is the head, not the noun of the phrase. *Ground: UD cop page; treebanks, 26 to 1 for "here / there" and a phrase.*
47. ***Wo be unto* + person:** the person is the head. ***Wo unto* + person, with no *be*:** *wo* is the head. Entry 33 does not reach it. *Ground: UD cop page for the first; the second Ours.*
48. ***Like unto* + noun after *be*:** *like* is the head. ***Like* + noun without *unto*:** the noun is the head. *Ground: Ours for the first; treebanks for the second, 35 of 35.*
49. **A content clause joined by *and* to a noun object or an *of* phrase** (*he told them of the plates, and **that** they were hid*): `conj` of that noun; `ccomp` of the verb is also accepted. *Ground: UD conj page; one treebank case.*
50. **Repeated *that* clauses with no joining word:** `conj` of the first; `parataxis` is also accepted. Main clauses side by side keep `parataxis` (entries 24 and 27). *Ground: UD, coordinate clauses "may or may not involve an overt coordinating conjunction".*
51. **An object, then *that they …*, after a verb of seeing:** `ccomp` of the verb. *Ground: Ours.*
52. **An adjective that only describes the subject's state during the action** (*he came home **weary***): `advcl` of the verb. One that completes the verb is `xcomp`; where both fit, give both. *Ground: UD, "The depictive adjective is treated as an adverbial clause modifier of the higher clause".*
53. **A leftover noun with *also* and no verb:** left out, unless at least two parts of the missing clause are there, or a clause of its own hangs on it. *Ground: Ours.*
54. ***Cause that*, "reason why":** `acl:relcl`; `acl` is also accepted. *Ground: UD, which names "the reason why" a relative; treebanks, 6 of 6 for "reason why".*
55. **A relative after a noun and the name set beside it:** on the first noun; the name is also accepted. *Ground: treebanks, 29 and 5.*
56. **A later *and* clause after a *that* or *for* clause, inner or outer set:** by sense; give both where sense allows both. *Ground: Ours.*
57. **A *for* clause after two parallel main clauses:** on the one it explains; if it explains both, on the first, and the nearer is also accepted. **A second *for* clause:** on the predicate it explains; give both where sense allows both. *Ground: Ours.*

**How these entries were read** where they are silent (atu-nlp-wiki, 2026-12-19). The next version of the key reads them the same way.

- **Entries 40 and 50**, a second *that* clause of purpose with no joining word: where the two are parallel, entry 50's marks, and `advcl` is also accepted. Where the second serves the first, or is a result, entry 40.
- **Entry 56** after *it came to pass that …*: both marks only where the later *and* clause is a comment, not the next event.
- **Entry 56** also holds for a *but* clause in the same set.
- **Entry 49**, a second content clause joined the same way: `conj` of the noun first; the first content clause is also accepted.
- **Entry 53:** a *with* phrase counts as one of the two parts.

## 5. How the sheet is used

- Where an entry says a second answer is "also accepted" or "accepted", give both: the first in the entry as your answer, the other in `"or"`. Scoring takes either.
- Where two readers differ, or only one gives a second answer, a third reader decides from both.
- Give the number of the section 4 entry a clause rests on as `"rule"`. The report counts the cases that rest on an entry whose ground is the Parse, since those favor the live parse in the absolute figure.
- A case the sheet does not cover is marked from UD's definitions and noted in `"note"`. Notes are collected for the next version.
- Do not look up the verse, a commentary, a parse or a line layout.

## 6. Form of the answer

One line of JSON per sentence, in a `.jsonl` file. Each clause head appears once:

```
{"id": "S001", "clauses": [{"head": 3, "label": "root", "to": 0}, {"head": 9, "label": "advcl", "to": 3, "rule": 12, "or": [{"label": "acl", "to": 7}]}], "note": ""}
```
