# Framework — Methodology Specification

Canonical specification of the ATU methodology, shared across all reader editions.

Normative keywords (MUST, MUST NOT, SHOULD, MAY) follow RFC 2119.

---

## §1 Purpose

The apparatus produces **colometric reading editions** of canonical texts: each line on the page renders one **atomic thought unit (ATU)** — a span a reader can take in as a single complete unit — a complete thought or a complete part of one (§2) — before needing the next. The unit is the **line**: the method adopts none of the senses of "colon". Where the word appears it carries its owner — Marschall's côlon, the Hebrew verse colon, the punctuation mark — as evidence and comparison, never as the method's unit (atu-nlp-wiki w22, Stan 2026-12-01).

The apparatus reveals ATU structure already present in the text. It does NOT:

- Adjudicate textual variants (the source text is a fixed input)
- Produce typography or oral-delivery markup (pause marks, emphasis)
- Treat rhetoric, prosody or the sound of the text as a **licence** for a break. Rhetorical figures (parallelism, chiasm) and prosodic cues may *activate* a break that grammar licenses and the test allows (§2, step 3); they never create a break, and a cue alone never justifies a join (m27). The read-aloud test of §2 step 3 is not a cue: it declines a break only when a line does not read as one complete unit, and it never joins two independent sentences.
- Add, remove, or alter words

## §2 The criterion — what licenses a standalone ATU

A line is a legitimate ATU when the breaks at its edges are **licensed, guarded and not joined**. The unit aimed at is **the smallest complete part of a thought** — one focus, whole within its own limits — whether a complete thought or a complete part of one (atu-nlp-wiki w9; m46).[^14][^15] **The definition describes the unit; it is not a test and never a ground for a break or a join:** whether a line is a complete part is decided only by §2.1 — its grammatical tests or a named class — and only the joins of step 3 remove a licensed, guarded break. The unit is the **atomic _thought_ unit**, not the atomic predication[^1]; grammar is the evidence, not the definition. Lines combine into **arcs** of a few units, bounded by working memory and breath;[^16] the arc is a reading unit above the line — it places no break and removes none, and its bound is never a count that joins or splits lines. *(Stated in this form 2026-11-30 — Stan, decision m14 (b); amendment ratified after a two-lens §7.3 audit: `4-process/proposal-m14-amendment-2026-11-30.md`. Definition and named classes added 2026-12-01 — m46, revised after a four-lens §7.3 audit and ruled as m81: `4-process/records/audit-m46-2026-12-01.md`.)*

1. **Grammar licenses where a break *may* fall: at a seam** (atu-nlp-wiki w37 (b), `atu-nlp-wiki/wiki/seam.md`; m86). The licence is wider than the clause. Clause boundaries stay the first seam to use; what w37 corrects is the old habit of splitting only there. Seams are ranked after Levelt-1989 p.304: the end of a clause, then the end of a sentence constituent, then the end of a phrase (S-h, ranked lowest).
   - **S-a clause-like:** between clauses, main or subordinate, and before a non-finite clause with dependents of its own that is not a complement its verb or adjective requires. A participle clause after its verb is S-a when it is supplementive (Quirk §15.60), tested by Quirk's fronting criterion (w60). The computable stand-in is `[ours]`: the verb takes no *-ing* or participle complement (§16.39, *denied having met the witness*); no noun phrase the clause could postmodify stands directly before it, unless the clause opens with an auxiliary or *be* (§15.61, "generally cannot be postmodifiers"); and a simple *-ing* does not follow a verb of position or motion (§15.62). A case held only by the noun-phrase condition is an open define-or-supplement question, like w47's undecided relatives: it goes to the a70 readers, and the break is taken when both find the clause adds a circumstance to its clause rather than identifying the noun. The condition is not narrowed to the verb's own object, since a noun inside a prepositional phrase takes a postmodifying participle as easily ("spoke to the boy waiting outside"; wiki 3ca3f5e). Any other failing case goes to review. Punctuation is no test (§15.62, "need not be separated … intonationally"). A later conjoin whose verb is gapped from the conjoin before it is an elliptical clause and counts, within §2.1's gapping floor (m37 (a)). A coordinated conjunct with a subject of its own is a clause conjunct (atu-nlp-wiki w83, `[ours]` as a gate, audited f7af5a4): its seam is S-a and takes the clause default (step 3); m84's member weight and w48's series hold never apply to it, and it never counts toward a series' three (their sources speak of phrases: Marschall-2024 p.154; for clauses Levelt-1989 p.386 and Scheppers-2011 p.30 point to breaking). Every rule that reads the parse's coordination tests the conjunct's own subject, not its `conj` label (1 Ne 1:6 "and he saw and heard much; / and because of the things which he saw and heard he did quake"). A conjunct without its own subject stays under the member rules (Scheppers p.29: a subjectless VP and a coordinated VP often "cannot be determined"). A relative clause or participle on a noun is a seam only as S-c, when it describes; otherwise it is no seam (step 2). The far edge of a clause is an S-a seam only when the clause's governor is a predicate: a verb, the head of a copular clause, the sentence root, or an adverb whose own head is a predicate (1 Ne 2:20 "inasmuch as ye shall keep my commandments, / ye shall prosper"; Mosiah 8:6 "as soon as Ammon had read the record, / the king"). A clause inside a phrase ends no clause seam (Mosiah 18:3 "as many as would hear his word", inside a fronted object; readers-bofm 35a8d00). Highest rank.
   - **S-g after a heavy subject, retired as a seam of its own** (m105, Stan 2026-12-03: *"I recommend (a). … The cost is that long subjects with no aside lose their break. - agreed"*; it extends m104: a subject alone on a line is not a complete part). A subject never ends a line alone. The break between a subject and its predicate is taken only where a nonrestrictive aside on the subject stands between them, and it is then that aside's resumption (S-c, S-f; Mosiah 18:1 "that Alma, who had fled from the servants of king Noah, / repented of his sins and iniquities"; Quirk §17.5 p.1241, §17.6 p.1242). This is a ruled bar held against the sources: oral readers broke after long subjects with no aside, and after a short wholly new one (Chafe-1988 p.421), and Levelt-1989 p.304 lists the subject's end as a break option (atu-nlp-wiki 1f18d06). Never after a bare pronoun subject, by this seam or by S-c ("and they, / having supposed …"), and never between a subordinate clause's bare pronoun subject and its verb ("save it / were"). These bars stand. **A bare name in apposition is no aside** (m117, Stan 2026-12-03: *"i do not think bare names can stand alone; even if it's long, 'after i nephi' by itself just isn't an atu"*): a subject with a bare name never ends a line, at any length, and the name never stands as a line (1 Ne 16:1 "after I, Nephi, had made"). A pronoun subject with a bare name is a bare pronoun subject under the bar above.
   - **S-b member:** between coordinated members (*either … or*, *both … and* included), and after the shared head of a series, unless that head is a verb or preposition whose complement the series is.
   - **S-c non-integrated:** around a nonrestrictive apposition (a restrictive one, "my son / Mosiah", opens no seam: Quirk §17.70 p.1305 puts it in the "[same information unit]", §17.88 p.1316; told apart by form, a determiner or possessive + a common noun + a name with no indicator such as *namely*, not by the parser's `appos` label; a possessor + *father* or *mother* + a personal name ("my father Lehi", "his father Alma") keeps S-c, an interim `[ours]` rule under test against Stan's gold: `raw/` does not settle it, and restriction can run the other way (Quirk §17.68 p.1304, "Mr Campbell the lawyer"); atu-nlp-wiki w79, w81), or a disjunct or conjunct set between a head and its later dependents, and before a relative or participle that describes rather than defines (w47; step 2). It is also the seam before a vocative, but the vocative stays on its clause's line, as the form-of-address rule below says (m65). It is also the seam before an *even*-phrase that adds to a slot already filled: an afterthought, at whatever distance it stands from the phrase it adds to (w53, `[ours]`; Mosiah 18:9 "at all times and in all things, and in all places that ye may be in, / even until death").
     - The slot is judged in the clause of the earlier filler, looked for in the *even*-phrase's own clause and the clauses it is embedded in. It is one of a closed per-corpus list (time, place, manner, extent), keyed on the preposition and the head noun. An *until* or *till* phrase counts as the time slot. Where the list cannot place the slot, the case goes to v3/v4 (m41).
     - Where *even* focuses a phrase that fills an empty slot, or a word inside a constituent (*not even one*), it opens no S-c seam; a heavy phrase may still open S-h.
     - When a registry marker opens the *even*-phrase (*yea, even*), the seam falls before the marker, never between them (1 Ne 5:14 "a descendant of Joseph; / yea, even that Joseph").
     - Inside a subject before its verb, or a fronted object whose verb is still to come, the w53 case opens no seam; m40, m93, m97 and the bare-pronoun bar (S-g) decide as they stand. This admits nothing of the a63 candidate. The one exception is m127's heavy subject pair (step 2 (c)).
     - w53 adds no §2.2 marker, and readers-bofm's a2 (*even* is an amplifier like *yea*) is untouched.
   - **S-d fronted:** after a fronted element: a topic, but never a fronted object waiting for its verb (m104, Stan 2026-12-03, on Mosiah 18:3 "And as many as would hear his word / he did teach": *"two fails here: 1) grammar; 2) splitting the atu"*; this reverses m96 (1) and w49); a fronted adverbial or clause; or a discourse marker. A fronted relative or interrogative word on its own is never this seam, nor is a bare pronoun or demonstrative ("And this / he said"). Inside a fronted object before its verb, m40's bar and its weights apply as inside a subject (m97). A one-word discourse marker stays on the line of the clause it opens. A lone *behold* after a fronted clause opens the main clause, so the S-d edge falls before it (w62; Alma 36:17 "while I was harrowed up by the memory of my many sins, / behold, I remembered …").
   - **S-e regulatory:** before a stand-alone *yea*, from a closed per-corpus list. The word stays on the line of the clause it opens. A lone *behold* is not S-e (wiki w62, 2026-12-03). At the start of a clause, or after its conjunction, it joins the line of what it introduces. It is never a line of its own and never a line's last word, and it is not an aside. The line edge comes from the clause around it, not from *behold* (Runge-2010 p.134: attention-getters do not create a discontinuity). A mid-clause *behold* that separates a topic from its comment (Runge p.123) goes to review. A frame that takes a complement ("I say unto you, that …") is a verb with its complement, not S-e. BoFM's "And it came to pass" is a temporal frame-marker that belongs to the clause it frames (readers-bofm a73, Stan 2026-12-03: *"intrinsically a temporal framer … this IS a grammar thing"*; this reverses a55 and the own-line half of a51 and wiki w4). It is never a line of its own and never a line's last words (step 2 (c)). A frame that opens a new sentence inside a line still starts a line (a51). It is not a verb with its complement; the clausal-subject bar does not reach it.
   - **S-f resumption:** where an interrupted clause resumes after an aside. The resumed piece is tested together with the piece before the aside, as one clause. Every line still answers the grammar bars as it stands (w50): an aside never leaves at the end of a line an auxiliary, a preposition, a subordinator, a coordinator, or a verb whose required complement lies past the aside.
   - **S-h adjunct phrase** (w52; `[ours]`: carrying Marschall's T3(b) over to English narrative): before a phrase that depends on its clause's predicate as an adjunct, placed after the predicate and everything it requires, when the phrase has a dependent of its own beyond its head word (T3(b); Levelt-1989 p.304). Its clause may be finite, non-finite or copular. The predicate is the clause's predicate head, which in a copular clause is its adjective or noun: a clause-adverbial phrase on it opens S-h (w56; Mosiah 18:30 "how beautiful are they / to the eyes of them who …", a perceiver's *to*-phrase, which "is not a disjunct, but an adjunct", Quirk §9.63 p.712), while an adjective's own complement stays under the adjective-complement bar (step 2 (a)). Mosiah 18:10 "being baptized in the name of the Lord, / as a witness before him that ye have entered into a covenant with him". Lowest rank, a design choice: Levelt's options are for phonological phrases, and he names none of them "major" (wiki audit 1dc31e0).
     - **What counts as a dependent:** a modifying noun or prepositional phrase, a relative or other clause, a numeral, a compound.
     - **What does not count:** the preposition itself (*according to* included), a determiner, a possessive, a focusing word, or the coordination itself. A dependent anywhere inside the phrase counts, a coordinated member's own dependent included (w55; Mosiah 18:28 "of their own free will and good desires towards God" qualifies through *towards God*). An attributive adjective does not count until m84's redraft settles the count. This narrow count is `[ours]`: Marschall's own phrase-côla include a phrase associated with a pronoun and members "grouped by two" (2024, 153).
     - **What the predicate requires** is read off a closed per-corpus list of verbs that take a prepositional complement. It is the same list that feeds the bar on an obligatory prepositional complement (§2 step 2 (a)), and it is calibrated before use (m23) with a known-bad case from that bar.
       - It includes verbs whose place or direction phrase is obligatory (*put*, *set*, *lay*), and verbs with a partitive *of* object (*impart of*, *partake of*; w55). 2 Ne 8:23 "I will put it / into the hand of them that afflict thee" is barred.
       - **Who is listed** is decided by Quirk's test: a phrase is required only if the verb cannot stand without it in the same sense ("Except for the obligatory adverbial in the SVA and SVOA types …, adverbials are optional", §10.9 (c)(i) p.730; atu-nlp-wiki 767771f, audited, seam.md fn s95–s96). The verb-level steps below are Claude's analysis, since Quirk names only *come, go, arrive, live, remain, stay*.
         - *flee, depart, return, arrive* stand bare in their motion sense ("and fled", Mosiah 19:12), so they are not listed. Their goal, source, path, manner, accompaniment and *before*-phrases are adjuncts ("fled / in much confusion").
         - *dwell* and *tarry* are listed. A state phrase fills the slot (Quirk §8.38 "lived in poverty"), so "dwelt / in captivity" is barred. 3 Ne 28:12's "the three who should tarry" is excepted.
         - *come* and *go* bar only their first direction phrase, and only with no particle. After *forth, out, in* the particle carries the direction (§16.3), and a following phrase is an adjunct (`[ours]` for *forth*). A finite coordinated verb ("came and stood") leaves them complete.
         - *come to pass* is a verb chain: the bar falls inside it, never after it.
         - SVOA verbs (*put, set, lay, place, cast, thrust, plant*) keep the bar on the object's place.
         - Membership is the graded set above, not a computed one. A bare-use count was tried (readers-bofm `prep_list_membership.py`, 2026-12-04) and failed calibration: *dwell* at 0.071 against *arrive* at 0.091 separates by one token, and over the whole list it strips speech, giving and prepositional verbs the wiki never graded. Readers report the counts beside the list as evidence only. *remain* and *stay* stay listed with *live* (Quirk's marginal class, §16.24). Verbs outside motion and position stay as they are until the wiki grades them. This is the loosest complement bar (Quirk §8.27: such an adjunct "more readily" allows interruption).
       - On a listed verb, the complement is required and S-h does not open before it. On any other verb, a prepositional phrase is an adjunct.
       - An S-h break before a required complement of an unlisted verb is a defect, never a licensed seam: the bar at §2 step 2 (a) still holds, and the fix is to add the verb.
     - **Where it does not open:**
       - before a bare phrase ("until death", "according to his works");
       - before a phrase on a noun;
       - anywhere inside a subject before its verb, or inside a fronted object whose verb is still to come (m40, m97). A subject postposed after its verb is not inside this exclusion (Mosiah 18:5, after *there being*);
       - before the predicate of an absolute clause (w51). Detection is the corpus's closed list of distributives. Any other *every* / *each* + noun + phrase sequence that is not the object of a verb or a preposition goes to v3/v4 (m41). A governed one ("render to every man according to his works") is an ordinary adjunct site (w51).
     - In BoFM, readers-bofm's BOFM-EP-1 weighs whether it is used before *according to*.

     No reader applies S-h or the w53 case until its per-corpus calibration (§7.3 #11). BoFM's calibration is the w37 simulation. It passes when the simulation reproduces the breaks at Mosiah 18:9 and 18:10, and makes no break after the frame at 18:7, after *every one* at 18:27, or before "according to his works".

   Every seam detector keys on punctuation-invariant structure. The punctuation bar (below) governs each one (m86, m94, m95). §2.2's markers become a motivation in step 3, and the named classes of §2.1 become calibrations of these seams. Their gate becomes the per-corpus protocol for calibrating a sub-clausal seam (m86).

   The break before an interjection or a form of address is licensed, but it does not stand as a line by itself: it stays on its frame's line or on the clause it opens — **except that a form of address that is the quoted speaker's whole turn starts its own line**, since it is then the whole quotation, and a quotation with its own speaker starts a new line (m33); its speech frame closes by the cataphoric carve-out (Gen 22:1 וַיֹּאמֶר אֵלָיו / אַבְרָהָם; 22:11 אַבְרָהָם אַבְרָהָם). Inside a longer turn the address stays with its clause (m65, Stan 2026-12-02). This narrows HEB-B1 and LXX-B1, whose worked examples it reverses; no reader applies it until its two-lens audit (§7.3 #1, #11 per corpus) has run and the lines it changes are measured. Likewise a hortatory particle (δεῦτε, δεῦρο) stays on the line of the clause it opens (Matt 21:38 δεῦτε / ἀποκτείνωμεν αὐτόν).
2. **The guard: §2.1.** A licensed break may be taken only if **both** resulting lines pass §2.1. The a1 verbless amplifier is excepted from the closure tests only, under §2.2's conditions. It answers every grammar bar, and passes backward containment by chain-continuity to the line before (§2.2). Three kinds of rule are guards, and nothing in step 3 overrides any of them.

   **(a) The grammar bars** (m86; seam.md § "Not a seam"; the dependencies the guard grounding audit grades GRAMMAR, with the line bar itself `[ours]`; w46 (a′)). A break may not:
   - end a line right after any of these, when its word, phrase or clause is still to come (seam.md § "Not a seam"): a preposition, a determiner, an auxiliary, a subordinator, a relative or interrogative word on its own (for example *which, whom, whose, what, who, whosoever, whither, wherein*), a coordinator, a focusing word (*also*, *even*), a lone *behold* (w62) or the infinitive *to*. A stranded preposition or a postposed *also* that ends its clause is not barred (Alma 31:28 "ornamented with; / and behold"; 1 Ne 8:33 "fruit also; / but"). A citing complementizer that the corpus's quote-line practice keeps on the frame line is not barred either (§2.1 citations; readers-bofm a33). Nor may a break cut a coordinator from its member with an aside;
   - separate an auxiliary or copula from its verb, even across the subject ("did my brother Laman / stir up");
   - separate a verb from a complement it requires. That covers its object, a fronted object included (m104), an obligatory prepositional complement, a clausal object or subject, an open complement (a participle that is a perception verb's predicative complement included: 1 Ne 11:24), a verb chain ("brought to pass"), and a performative or speech frame and a content clause it takes as complement ("I say unto you [that] …", indirect speech). A quotative frame before distinct direct discourse is not barred: the frame stands by the cataphoric carve-out (§2.1 complement-vs-quote; m33). A break between coordinated complements, with the first kept on its head's line, is an S-b seam, not a cut of the head from its complement (class 0's cognition-frame allowance, Alma 33:1; §2.2's parallel subordinator-stacks). The other bars still apply: the noun-phrase bar below, and m97 inside a fronted object. A verb whose object is fronted stays on the object's line: "he did teach" alone reads as a complete intransitive clause, which it is not (m104);
   - separate an adjective from its complement ("desirous to know");
   - separate the first term of a correlative from its second (*so many … as*, *better … than*, *so … that*, *such … that*; m86's "correlative pairs"). The proportional *as … (even) so* is not one of them: nothing in its main clause is a degree head for the *as*-clause, and *so* is a conjunct opening the main clause, so the *as*-clause is a fronted adverbial clause, an S-d frame (Alma 33:23 "as it beginneth to swell / even so nourish it"; atu-nlp-wiki 787e641; Quirk §14.13 pp.999–1000, §15.51 p.1111). Nor may a break separate an absolute head (*nothing, none, no man, all, any, every*) from a *but* + noun or prepositional phrase of exception, even when it is postponed to the clause's end (w50 as narrowed by the wiki's audit, 1dc31e0; Quirk §9.58: *but* is "exclusively" postmodifying). An *except* or *save* phrase after an absolute head is not split by the engine; it is listed for v3/v4 (m41), since Quirk calls *except* only "normally" postmodifying and notes "often indeterminacy" (§9.58 Note [a] p.709) ("none … / save the meek"). An exception used as a disjunct is a seam. An exceptive **clause** with its own subject and finite verb ("save it were his family", 1 Ne 2:4) is an adverbial clause of exception and an S-a seam, as an *unless* clause is (w50 as narrowed, atu-nlp-wiki 58368cb; Quirk §15.44 pp.1102–03). The bars on "save it / were" (S-g) and on a line ending on *save* still apply; or end a line on *save*, *except*, *than*, *as*, *if* or *lest*;
   - cut a cleft;
   - cut a noun phrase inside itself, either a prenominal modifier from its noun ("the plain / and most precious parts") or a member that shares the first member's determiner or postmodifier ("the power, and sufferings, / and death of Christ");
   - separate a noun or pronoun from a relative, participle or infinitive that defines it, or from a complement clause of the noun ("a covenant / to serve him"), or from a relative or participle that w47's cues leave unclassified. The engine does not split unclassified cases; it lists them for v3/v4 (w47; m86; m41). A participle that meets class 1's conditions (i)–(vii) is classed as describing for this bar (m80). Class 1's conditions add a "describes" call only where w47's cues are silent. A w47 defining cue is never overridden. Outside class 1, the automatic pipeline may add a bind and never releases one. At v3/v4, a reader judging punctuation-stripped text (m95) may class an unclassified relative or participle as describing. Where the corollary's condition holds (neither line carries a constituent of the other's phrase; Gen 22:2), the break is then licensed as S-c and keeps the clause default (step 3; m88; §2.1 restrictive-relative corollary).

   The closure tests that are grammar also bar: pro-drop and verbless closure, gapping restoration, the backshift definitions, and deixis to the speech situation.

   **(b) Backward containment** (`[ours]`) stays a guard (m86, m90). Its reach is a tuned number.

   **(c) Rulings that bar:**
   - A bare verb never splits from the auxiliary or modal it shares with the verbs before it (Mosiah 2:21 "may live and move and do"). **This is a bar by Stan's ruling m37 (c), not by grammar.** Moved here from (a) on 2026-12-03 under w65 (a): the label changed and the force did not. Keeping a bare verb with the verb before it across a coordinator is not a grammar dependency; atu-nlp-wiki's seam page lists "between coordinated members" under "Not grammar bars", and its matrix page now lists this as a ruled bar.
   - m40's subject bar: no break inside a subject before its verb (m86). It is a weight, not a bar, only at the sites m93 and m96 name: an apposition; a relative or participle w47 classes as describing, on a head that is not a bare pronoun; and between members of a series of three or more. Inside a fronted object before its verb, the same bar and weights apply (m97). **m105 (later) bars the break right after the subject's head before its aside**: a subject never ends a line alone, and the break between subject and predicate is taken only as the aside's resumption (step 1, S-g; Mosiah 18:1 "that Alma, who had fled …, / repented", never "that Alma, / who"). m40's weight sites keep their weight only for breaks further inside the subject (between series members, inside a long aside), so l.80's S-a default, which strips weights, does not reach the m105 break. **m127 (Stan 2026-12-04, *"M127 - yes it may"*): when two coordinated members of a subject before its verb each carry a clause of their own, the break before the second member is licensed** (1 Ne 1:19 "the things which he saw and heard, / and also the things which he read in the book, manifested plainly …"). It is a seam that the weights decide, not a default break. It is keyed to the members' own clauses, not to *and also*. A pair with a bare member stays barred, and m105 still bars the break before the verb. This is `[ours]`: Stan ruled between sources that divide (against: Hoek-2018 pp.362–363, "if discourse segments have to correspond to a unit of thought", and Givón-2001a p.16; for: Chafe-1994 p.118 and Croft via Scheppers-2011 p.30; atu-nlp-wiki seam.md fn s90–s94).
   - BoFM's "And it came to pass" never stands as a line by itself and never ends a line; it stays with the clause it frames (a73). **This is a strong default, not a grammar bar** (atu-nlp-wiki w66 (1), Stan 2026-12-03: *"for w66, we'll go w/your recs"*). Skousen-2009-full ends 248 of 1,436 formula lines on *that*, and 1,168 continue on the line. Its no-count rule (m103; w57 (d)) is unchanged.
   - A bare function word, an interjection, a hortatory particle or a form of address never stands as a line by itself, save the whole-turn address of m33 and m65 (step 1), and a postposed negator is never stranded. A lone conjunct opening its clause ("Wherefore,", "And now,") joins the line it opens: a ruled `[ours]` bar on a closed per-corpus list, on w62's reasoning that a regulatory unit carries no substantive idea (atu-nlp-wiki w79; Chafe-1994 pp.63–64, where such markers "may also be expressed as parts of larger units").
   - The 3-word floor is `[ours]` (no source sets a word floor for lines: w79) and stays a bar only for a one- or two-word clause side (S-a: "Look, /", "Repent ye, /") until Stan's gold lines test it (Nässelqvist-2015 p.130 against Marschall-2024 pp.146–147, held open). A two-word tail with no dependent of its own ("/ to battle") is no seam at all, neither S-a nor S-h, so the engine offers no candidate there (w79).
   - Every ruling tagged `[ours]` in the status key keeps its force as ruled until the simulation tests it (w46: OURS rules "stay as rulings"; for example m38, a gapped speech frame joins its quotation). Only the weights listed in step 3 are weights.

   A guard failure never joins two independent sentences: that case goes to v3/v4 (§2.1, m37 (e)).
3. **Activation.** **At a clause seam (S-a)**, a break that is licensed and guarded **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it (m87 under the span; m92 (2) past it). No weight, `[ours]` weight or counterforce joins at a clause seam. Weights act there only as positive signs at a ratified join-default site. Everywhere else, the default and the both-tail-signs rule decide (m87, m88). **At a seam below the clause (S-b to S-h)**, a break is taken when a motivation or size pressure carries it past the corpus's threshold (m87), with one exception, which keeps every break taken before this rewrite. A break below the clause that the text before this rewrite takes keeps the clause default: taken unless a ratified join-default or the read-aloud test joins it (m88). That covers:
   - a §2.2 registry marker;
   - the line of a named class under its own licence (class 0, class 1);
   - the whole-turn form of address (m33, m65);
   - a §2.2 parallel subordinator-stack;
   - a break before a describing or released relative clause with its own finite verb, a clause boundary under the licence before this rewrite (Alma 10:19 "well did Mosiah say, / who was our last king").

   Where a line qualifies as S-a, S-a's default governs, whatever lower seam it also is.
   - **Motivations** (seam.md):
     - discontinuity of time, place, participant or action (matrix D3). A discontinuity of time scores the break before a point of departure, never the break between the frame and the clause it opens. A point of departure here is an S-d fronted adverbial whose slot, on the slot list above, is time or place (a "spatial, temporal or individual domain", Levinsohn-2000 §2.2; the wiki, 353ca13); a discontinuity of place scores the same way. The S-d seam after such a frame stays licensed and is taken only on size or another motivation (w54; Levinsohn-2000 §2.2; Mosiah 18:7 "after many days there were"). A frame that is a clause keeps S-a's default (§2 step 3). A trailing time or place phrase or clause scores nothing under D3; only a fronted frame does (w54);
     - a parallel member (D4), on two grounds (w60): (i) a pair whose second member follows the first directly, with no coordinator, and repeats its head, subordinator or frame in the same function, or matches its structure (Scheppers-2011 p.193, "a parallel structure in itself concerns at least two cola"; the adjacency condition is the wiki's analysis, and a coordinated pair is not its own parallel, m37 (c)); (ii) a series of three or more of the same type, coordinated or not (Levelt-1989 p.386). Once a series is broken, every member is weighted to break alike (w48, `[ours]`). D4 counts in any register and is weighted by register (m47, w37). The comma is no test. Marschall's single côla of two phrases or two clauses (2024, 153) are a held collision with the pair, decided by size;
     - an author marker from §2.2's closed registry (D5);
     - an interruption or its resumption (S-c, S-f);
     - a new referent.
   - **Weights**, the rules w46 (a′) grades TENDENCY. Each adds to a break or holds one only below the clause:
     - a reason clause breaking;
     - one main clause per line. This weight only adds to a break; m37 (e)'s rule that nothing joins two independent sentences stands (step 2);
     - heavy parallel members (m40);
     - a coordinated verb with its own new idea (readers-bofm a67);
     - an appositive subject (a63);
     - a rhetorical-period member (m84).
   - **Weights tagged `[ours]`:**
     - the bare same-event coordinated verb (m37 (c)'s first sentence and m39; a −3 weight grounded as a tendency for lexicalized or given pairs, Scheppers p.30, Chafe-1994 pp.113, 118–119; applied to every bare pair it exceeds that basis, erring toward joining, and is `[ours]` there: no structural test of a lexicalized pair exists for most pair types, atu-nlp-wiki w80). A shared-auxiliary series is a ruled bar (step 2 (c), m37 (c));
     - the N=3+ cliff;
     - m40's subject bar at the sites m93 and m96 name, inside a subject or a fronted object (m97).
     - a pair of verbs that share one auxiliary or modal, where the second verb's object refers back to the first's: −1 (m101; Marschall 2024, 153, "grouped by two"; Mosiah 18:10 "that ye will serve him and keep his commandments"). All of these must hold:
       - both verbs are non-finite and governed by the same auxiliary token: a base form after a modal or *do*, or a participle after *have* or *be*;
       - there are exactly two members, joined by one coordinator. The second member has no subject, no auxiliary and no clausal or predicate complement of its own (a `ccomp` or `xcomp` dependent, which includes "keep it holy");
       - neither verb is bare (§2.1). Only each verb's own dependents after it count; an object after the second verb, when the first verb has none, is shared and does not count for the first;
       - the second member's object, or its possessor, is a pronoun that matches the first member's object or oblique, or its possessor. Pronouns are matched through a closed table that maps every form to its personal pronoun, second person included (*thee*, *thy*, *thine* to *thou*). It matches when it maps to the same pronoun, or when it is a third-person pronoun agreeing in number with that object's noun. Agreement stands in for reference, and is watched in each new book. A pronoun that maps to the subject pronoun does not count (3 Ne 12:43 "love thy neighbor and hate thine enemy"; 2 Ne 14:1 "eat our own bread, and wear our own apparel"). Mosiah 18:9, "that ye may be redeemed of God, / and be numbered with those of the first resurrection", fails this condition and stays split as published.

       Where the parse carries no morphology, word forms stand in:
       - a base form is one whose form equals its lemma;
       - a participle is one whose form differs from its lemma and does not end in *-ing*;
       - a noun is plural when it ends in *-s* and its form differs from its lemma.

       A wrong lemma ("slew" lemmatised as *slew*, Alma 62:36) is a parse defect. It is fixed in the parse cache by a lemma map, not in this rule. The weight reports only after its calibration passes. Known-good: Mosiah 18:10. Known-bad: Mosiah 18:9, 1 Ne 4:32, "did stand forth and began" (Hel 5:26), 3 Ne 19:14, Alma 62:36, 3 Ne 12:43 and 2 Ne 14:1.

       It acts only on the break between the pair. It never acts at a clause seam (S-a), nor on a conjunct opened by a stand-alone *yea* (S-e) or a lone *behold* (w62). A series of three or more members is not a pair: w48 and the series motivation govern it. Like every weight here, it never crosses a guard. It never meets D4's pair at one break: its pair is coordinated, and D4 (i) excludes coordinated members (w60).
     - a pair of members joined by *and* under one governor stays on one line (m106; m108 V2, two-lens audited 2026-12-03): (1) a bare first verb from the closed pseudo-coordination list (go, come, stand, sit, try; return, add, hasten, rise), with nothing between *and* and the second verb, at any size (Hopper p.151, de Vos p.29/43, Lillas p.255; atu-nlp-wiki w63); (2) otherwise each member within 6 words, the finest bound that holds Stan's anchors under m92 (Marschall 2024, 153, "grouped by two"; Chafe-1994 p.118 weighs against it for longer members). Two verbs that each carry an object, oblique or clausal complement still split (m107, Stan's reading; Mosiah 18:16 "and were baptized in the waters of Mormon, / and were filled with the grace of God"). A first verb is bare only when nothing of its own follows it anywhere in its phrase (3 Ne 19:31 "went again a little way off / and prayed" does not join). It never acts at a clause seam (S-a), a gapped conjoin included (3 Ne 9:15 "I am in the Father, / and the Father in me").
   - **Counterforces:**
     - continuity, which joins only when both tail signs hold: the same referents **and** the same event or its result, with nothing positive beyond its own clause. One tail sign never joins (w20 matrix; m88);
     - too short;
     - balance;
     - accessibility.

     Too short, balance and accessibility decide only among seams that w37 newly opens; they never join a seam step 3 takes today (m88). A cue alone never joins (m27).

   Weights, curve and threshold are per-corpus calibration starting points (m86: m46/m81's gate is the calibration protocol). The BoFM fit is to Stan's own lines first; where they leave the numbers free, the finer setting is taken (m92). The **read-aloud test** asks whether *each* line reads as one complete unit — the first before the next is needed, the second as more than a tail of the first. A line admitted by a named class of §2.1 is a complete part, and the test does not join it because the larger thought continues; "one focus" (§2) is never a ground to join (m46). **Rhetorical and prosodic cues may only activate a break; a cue alone never joins** (m27). **How the cues weigh** (atu-nlp-wiki w20, Stan 2026-12-01: the boundary-decision matrix, `atu-nlp-wiki/wiki/boundary-decision-matrix.md`, adopted as the starting point): at a site a ratified join-default holds, the join stands unless the positive signs — a shift of vantage, parallelism weighted by register (m47), an author marker — reach the threshold (lowered inside a line past its calibrated length: size, below; w37), and then the break is taken; at any other licensed, guarded site the break is taken unless **both** tail signs hold — the second side continues the same referents **and** names the same event or its result — with nothing positive beyond its own clause, and then it is a tail and joins. **One tail sign never joins.** Weights and thresholds are calibration starting points, set in each corpus on its own witness (§7.3 #11); the tail-join enters a reader's engine only after a two-lens audit and, until a new gold exists (atu-nlp-wiki w26, w29), a self-consistency audit and a grounding audit there. Marschall's L7 (antithesis joins as well as breaks; Marschall-2024 p. 217) is held open against m27. The outside witnesses of step 4 (te'amim, Skousen) **never activate**. Every join-default is a **ratified per-corpus ruling** with named split exceptions (BoFM only, for example: finite purpose clauses (*that … may / might*, *lest*) join by default inside a sentence — readers-bofm a21, kept by m119 (a) under m122's ceiling, while m119 (a) lifted the finite reason clause's join (a21–a23; a36 retired by m124); a27's fronted *if*-clause join was lifted by a72, and *insomuch that* is a split default under w67 (a)); no join-default carries to another corpus without that corpus's own evidence ([§7.3](<#§7.3 Mandatory-audit triggers (12 categories)>) #11), and nothing at this step — neither a join-default nor the read-aloud test — joins two independent sentences. Independence is judged by job, never by the stop between them: a reason clause whose job is to support the one clause before it is not an independent sentence, whatever its capital letter (§2.1, reason clauses; readers-bofm a36 — "O how great the holiness of our God! For he knoweth all things"). **When activation is in doubt, take the break** — over-merge is the costlier error.
4. **Outside witnesses measure.** Success is judged against witnesses not derived from these rules — Skousen's lineation, the te'amim, a gold built under atu-nlp-wiki w29 — never against the apparatus's own output. The BoFM gold of 2026 is retired as a yardstick (atu-nlp-wiki w26, Stan 2026-12-01: *"dump the current 'gold' and use our other criteria"*); a number measured against it reads as agreement with a retired gold, not as validation. Until a new gold exists, a rule is judged by its grounding and by the self-consistency audit. A witness boundary the guard forbids counts as witness *divergence*, never as a miss, and an apparatus break the guard forbids is a defect even where a witness breaks there (Isa 9:1 הָעָם); agreement with a witness is not an over-merge clearance (the planted over-merges of m19 remain that check). **In practice, Skousen's lineation is consulted every time** (atu-nlp-wiki w73, Stan 2026-12-03: *"this seems like both a validation of skousen as an external check and a failure to have done so"*). It is compared before any Book of Mormon line is answered or ruled, and listed beside every changed line in a simulation report. It stays evidence, never grounding. Ether 1:43 takes Skousen's three lines (*none greater than the nation / which I will raise up unto me of thy seed / upon all the face of the earth*). Its *which* break is witness divergence under the restrictive-relative bar (w66 (6)), held as Stan's counter-example for the gold pilot.

**Size sets the pressure. It never creates a seam, never crosses a guard and never joins** (atu-nlp-wiki w37 (b) (1). This amends w21 and moves w36's lowered threshold from the 14-word ceiling to a calibrated length that starts at the governing band's span.)
- There are two bands: oral (Chafe-1988 p.407, about 4.5–6.6 words per unit) and silent (p.411, about 9.4–10.6).
- Pressure begins past the governing band's span, stays weak through the silent band, and grows past it.
- **At a ratified join-default site**, inside a line past a calibrated length, the positive signs need reach only 1 instead of 2 (`atu-nlp-wiki/wiki/boundary-decision-matrix.md` § Size; w37, replacing w36's ceiling). Size pressure never raises a threshold.
  - The matrix starts that length at the governing band's span.
  - Each corpus fits it on its own witness, never past the corpus's calibrated ceiling under w36 (BoFM: 14 words).
  - BoFM fits it under m92. readers-bofm measured that starting at the oral span splits Stan's own join at Mosiah 26:17, a 13-word line (readers-bofm 00cfb4c).
- **A frame-marker's words are not counted** in a line's length (m103; BoFM "And it came to pass", a73). Chafe measures regulatory and substantive units apart: they "differ significantly in this respect and for that reason are best measured separately". Discourse markers "often constitute intonation units in themselves, though they may also be expressed as parts of larger units" (Chafe-1994 p.64; wiki 7c921e8). This holds only for a frame-marker a corpus has ratified; another corpus's frame (וַיְהִי, καὶ ἐγένετο) is exempt only on that corpus's own evidence (§7.3 #11).
- **Which band governs is an audience question.** The BoFM's initial edition is built for children and second-language readers, so the oral band governs there, with pressure from about 6 words (w40). A fluent-reader level is deferred.
- **Past the outer bound** (Marschall L2, 35 syllables, about 25 English words), a line must split at its best licensed, guarded seam, whether or not a motivation is present.
- **Scrutiny keeps two tiers:**
  1. Automatic: a line past its band's span is re-examined, and every licensed, guarded seam in it is reported with its reasons.
  2. Human review: these go to the v3/v4 queue, with published lines kept meanwhile (m41):
     - a line past the silent band (about 13 words) that keeps a licensed, guarded seam unused, or that no seam could shorten;
     - a line past the outer bound with no seam;
     - a line whose inner seam came within one point of the decision.
- Spans and bounds are per language and are the wiki's to ground. Each corpus calibrates on its own witness (§7.3 #11).
- **BoFM: Skousen is the gauge for each weight's length curve** (atu-nlp-wiki w85, Stan 2026-12-04: *"w85: b"*; extends w73).
  - Theory still decides which seams and bars exist and which way each leans. Skousen sets only how strongly a weight pulls at a given line length.
  - **A bar is never moved by a curve.** Size never crosses a guard (above). Where Skousen breaks through a bar on long lines, his curve is that bar's evidence for the gold pilot. The first case is the defining-relative bar (w66 (6)).
  - **atu-method's reading, sent to the wiki to confirm:** a curve scales a weight that already has its own motivation at a seam. It never supplies one, so w37 (5) and w59 (a) stand: length alone still reaches no seam below the clause.
  - **Hold-out split (atu-method, frozen before any fit), by books, balanced on v5-published word count:**
    - Fit: Alma, Helaman, Ether, Moroni, 4 Nephi, Omni, Enos, Words of Mormon (136,720 words).
    - Check: Mosiah, 2 Nephi, 3 Nephi, 1 Nephi, Mormon, Jacob, Jarom (137,043 words).
    - Report the swapped fold beside it.
  - **Report format:** construction × words-already-on-the-line band (1–3, 4–6, 7–9, 10–12, 13–16, 17+). Each cell gives n, Skousen's break rate and the engine's rate, for both halves, with overall F1. Use atu-nlp-wiki's labeler (`admin/skousen-gauge-2026-12-04/`).
  - **Pass:** on the check half, the engine's curve has Skousen's shape (it rises with length where his does), and no construction's agreement falls below the shipped engine's. Match the shape, not every number: part of his line length is page width (Skousen-2009-full p.xliii). Stan's lines still outrank Skousen (m92), and every anchor must hold.
  - A curve is a new mechanism, so its design note passes the §7.3 audit before code.

**Length is a cost on keeping a line whole, never a reason to split** (atu-nlp-wiki w57 (d), Stan 2026-12-03: *"w57 - d"*).
- **A long line stays whole only on a named, weighted keep-reason.**
  - A ratified join-default is one, for example a trailing purpose clause (readers-bofm a21) or a fronted frame (w54).
  - A grammar bar (step 2) always holds, at any length.
- **Each keep-reason has a word ceiling.** It is set from Stan's approved joins (m92), Skousen's sense lines and the gold pilot. Past its ceiling the reason no longer pays the cost, and the line splits at its best licensed, guarded seam.
- **A keep-reason counts only once its detector is scored on gold** (m109; for purpose, PPCEME `IP-INF-PRP`). **The pass mark is precision of at least 0.90 per opener** (atu-nlp-wiki w74 (b), Stan 2026-12-03: *"w74 - b"*), in each slice of the m109 gold and on a two-reader check of a Book of Mormon sample. Recall is reported, not gated. 0.90 is ours, not a source's (w65), and is replaced by a bar relative to human agreement when the gold pilot reports. Until an opener passes, it holds no long line whole under w57 (d); at an ordinary clause seam a ratified join-default still applies (step 3).
- **BOFM-R7 folds into one purpose keep-reason:** any main verb, finite or not, capped. Its motion-verb list and its "MUST split" retire.
- **m103's no-count rule extends to a closed, named list of frame formulas:** a lone *behold* (w62), and speech and performative frames.
- **How the size bullets above read now:**
  - The outer bound is the ceiling past which no keep-reason holds.
  - The human-review tier keeps its triggers.
- **Scope:**
  - It amends Stan's 2026-04-17 directive "never a mechanical gate" (readers-bofm canon l.2826).
  - **It acts at clause seams (S-a) only** (atu-nlp-wiki w59 (a), Stan 2026-12-03: *"on w59 - 18:5, 18:28 both look correct in their longer form"*). w37 (5) stands: a seam below the clause still needs a motivation, and length alone never reaches it. Mosiah 18:5 (23 words) and 18:28 (18 words) stay whole as calibration anchors (m92).

**A rule's force may not exceed its basis** (atu-nlp-wiki w65 (a), Stan 2026-12-03: *"w65 - a"*). Every rule in every canon takes the force its evidence earns. There are four levels:
1. **Established.** A source in the wiki's `raw/` states the deciding criterion, no `raw/` source contradicts it, and its detector is scored on gold. Only such a rule may be a bar.
2. **Posited** (a source describes the construction or a tendency, and the step to a line rule is ours), **or ruled by Stan.** A weighted criterion on the matrix, its ruling cited.
3. **Needs grounding** (the cited source is not held, or nothing is cited). A low weight, or suspended, until a source is in `raw/`.
4. **Needs scrutiny** (contradicted by a `raw/` source or by another rule). Held open with a debate filed, or retired if nothing speaks for it.

Below the bars, a strict tier order ("first match wins") gives way to weighing. The current text of step 2 and of every canon keeps its force until Stan rules a batch: per-rule moves come to him by ID (atu-nlp-wiki w66–w70), and retirements happen only on his word.

**Batch w66 (ruled 2026-12-03, "we'll go w/your recs"):**
- **(1)** a73 becomes a strong default (step 2 (c)).
- **(2) The participial absolute is one cross-corpus rule:** a clause seam (S-a) with a split-leaning weight. It covers the Greek genitive absolute and the English absolute participle. In the LXX it is pending w70 (LXX-B6), and it does not extend to a Latin ablative absolute: no source read for the ruling covers Latin. GNT-R19's "MUST bind" and BOFM-R21's own-line MUST (a40) both give way to it (Scheppers-2011; Marschall-2024 p.162; Nässelqvist).
- **(3)** HEB-B6's casus-pendens bind retires, and TNK-JM156 becomes a strong split weight.
- **(4)** HEB-B5 narrows to "*wayhi* never stands alone", a default. The seam between the frame and its main clause is weighed, as w54 weighs a fronted frame in English. See `binding-rules-hebrew.md`.
- **(5)** a48 governs the J/M principles. `cross-corpus-principles.md` follows this section's seam-and-guard model, and the N≥3 cliff survives only as w46's weight (step 3).
- **(6)** The restrictive-relative bind (a48, w47) and the subject bar (m105) stay bars for now. The gold pilot tests both against Chafe-1994 pp.100 and 293, Quirk pp.1258 and 1358, and Skousen.

**w71 (b)** (Stan 2026-12-03: *"w71b"*). The verb–object and verb–complement bars (step 2 (a)) stay bars until the gold pilot tests them, on the same footing as w66 (6). The bar lives in one place: this guard (m86) and the wiki's seam veto list. w67's demotion of BOFM-R10 and BOFM-R17 removes only the canon's duplicate MUST. The evidence against them is what the pilot tests: Quirk §18.6–18.7 p.1359, Chafe-1988 p.421, Klare, Bever, Walker, and Skousen at Mosiah 18:7. If annotators split verb from object, a strong join weight replaces the bar (w71 (a)). The wiki's gold-annotation guide numbers the places of these four held bars and does not teach them, so the pilot can test them.

In the text below, **(A)** means passing the bidirectional test (§2.1) and **(B)** the explicit-marker licence (§2.2).

### §2.1 The bidirectional test (the guard)

> **Status of each rule below** (Stan's ruling of atu-nlp-wiki w46 (a′), 2026-12-02, *"w46: a′"*; w47 and w48; m93–m96). **Under the seam licence (§2 step 1), a line bounded by licensed seams may stand unless a grammar bar, a ruling that bars, or backward containment forbids it (§2 step 2).** It need not be a clause: an S-b member, an S-c aside or an S-d frame may stand; a subject alone may not (m105). The closure tests below decide whether a bar is crossed. A verb with a fronted object is not forward-closed without it (m104, reversing m96 (1) and w49). Read each rule with this status:
> - **Hard bars (GRAMMAR):** pro-drop and verbless closure; gapping restoration; a verb with its required complement; a restrictive relative with its head; the backshift definitions; deixis to the speech situation.
> - **Weights in the matrix (TENDENCY), not bars:** reason clauses breaking; one main clause per line (m37 (e)); m40's heavy parallel members; a coordinated verb with its own new idea (readers-bofm a67); the appositive subject (a63); the rhetorical-period member (m84).
> - **Rulings tagged `[ours]`, tested in the a59 simulation:** m1's subject-and-modal restoration; m39's same-event test (applied to every bare pair, beyond its lexicalized-or-given basis: w80); m40's subject bar; the N=3+ cliff; the remnant definition; m38; the parse-substrate equivalence; un-backshifted anchoring.
> - **Exception:** backward containment stays a guard (m86), tagged `[ours]`, with its reach tuned in the simulation (m90).
> - **Since w46** (2026-12-02, decided under Stan's delegation for finer Mosiah 18 splits; m93, m94):
>   - **Relatives and participles on a noun (atu-nlp-wiki w47).** Grammar's own cues decide whether a relative *describes*, which makes a seam, or *defines*, which makes the restrictive-relative bar.
>     - It describes when its head is a name or is otherwise unique, with no *that* / *those* / *such* ahead, or when it is a perfective participle on a definite head (Mosiah 18:4 "the land / having been infested", which settles class 1's nested-aside doubt there). On an indefinite head the participle goes to review (Quirk §17.28, "cannot usually"; wiki audit 1dc31e0).
>     - It defines when it is a *that* or zero relative (Quirk §17.22 p.1258), or on a head led by *that* / *those* / *such* (`[ours]`, no source). A *when* / *where* relative is not a cue either way: Quirk gives ", where …" and ", when …" as non-defining (§17.24 p.1259), so it goes to review like any open case (wiki audit 1dc31e0).
>     - Cases the cues leave open → v3/v4.
>     - w47's third cue, a comma in the edition, is **not** adopted, since punctuation has zero force (below; m94). The wiki withdrew it the same day (atu-nlp-wiki eaa07e5), so Mosiah 18:2 "the redemption of the people / which was to be brought to pass" is a review case (v3/v4).
>   - **Series (w48, `[ours]`).** Once a series of three or more is broken, every member is weighted to break alike.
>   - **m40's subject bar (m93, m96, m97).** As §2 step 2 (c) states it: a bar inside a subject or a fronted object before its verb, and a weight only at an apposition, a describing relative or participle on a head that is not a bare pronoun, and between members of a series of three or more.

A line passes the bidirectional test if and only if BOTH:

1. **Forward grammatical closure** — the line is grammatically complete on its own terms in the target language,[^2] as refined by the tests below (not a closed list), **or** it is a line of a named class (below; m46). A line that passes the grammatical tests is forward-closed whatever class it may also fall in; failing a class's conditions never removes closure the grammatical tests give. Languages with morphologically-encoded subjects (Hebrew finite verbs, Greek finite verbs, Latin finite verbs) license pro-drop.[^3] Verbless / nominal-predicate constructions count as closed when subject + predicate are juxtaposed (Hebrew, Greek).[^4] In EME English an overt copula is required for closure as a **working default, not a grammar fact**: the one source checked attests copula ellipsis in Shakespeare, and KJV and Book of Mormon prose are untested (atu-nlp-wiki w34).[^5] **Ellipsis-restoration is permitted** — when a verb is gapped from the conjoin before it (the immediately prior clause, or along an unbroken chain of such restorations), the ellipsis-restored clause counts as closed — only when the line is a later conjoin of that coordination and at least two remnants of the gapped clause stay on it (subject and object, say). A **remnant** is a constituent of the gapped clause that contrasts with a counterpart in the earlier conjoin — an argument, an adjunct or an adverb (Gen 4:24 וְלֶמֶךְ שִׁבְעִים וְשִׁבְעָה); an additive or focusing particle (also, even; καί "also"; גַּם), a negator, a conjunction, a vocative, and a modifier inside a remnant phrase are not remnants. A single remnant is a coordinated phrase, not a closed clause (Rom 1:16 καὶ Ἕλληνι; 1 Ne 4:21 "and also the sword girded about my loins"; m37 (b)) — except that a single remnant may stand when it **and its parallel member each** carry a clause or full complement of their own: two parallel heavy members (Mosiah 18:2 "concerning that which was to come, / and also concerning the resurrection of the dead, … which was to be brought to pass"); a remnant heavy only because a clause trails off its last member still joins (1 Ne 15:14), never inside a subject whose verb is still to come (m40; readers-bofm a37 measured it against the since-retired gold (w26): the broad form lost 10 gold verses to 0). Adjuncts of the verb's own clause are never a gapped clause (Exod 13:21 יוֹמָם בְּעַמּוּד עָנָן).[^6] A shared subject **together with** a shared modal auxiliary (may, might, shall, should, will, would, can, could, must), taken from the immediately prior clause or along an unbroken chain of such restorations, may be restored as a gapped verb may — only when the restored line carries its own complement or adjunct; a bare coordinated verb never closes this way (Mosiah 2:21 "and move") (m1). **In every corpus**, a bare coordinated verb that shares the subject and mood of the verb before it, with no complement or adjunct of its own, is a tail and not a line, pro-drop notwithstanding (Mark 5:23 καὶ ζήσῃ) — when it names the same event or its result ("be healed and live"; "ate and were filled"); a bare verb naming a **new event** in a narrative sequence (Matt 21:39 καὶ ἀπέκτειναν; Gen 27:38 וַיֵּבְךְּ) is in doubt → v3/v4, not a default join (m39); and a series of coordinated verbs governed by one shared auxiliary or modal, in which any member is bare, stays on one line (Mosiah 2:21 "may live and move and do according to your own will") (m37 (c)). A run of three or more independently finite coordinated clauses — a wayyiqtol or καί narrative chain (Gen 22:3; Matt 21:33) — is not such a series: a bare member joins only the verb before it, and every other member keeps its own line (`cross-corpus-principles.md` §1.9, the N=3+ cliff). A quotative frame whose speech verb is on the line is not bare: it closes by the cataphoric carve-out below, and only where the words it introduces can stand as their own line (Matt 17:25 λέγει· stays with Ναί). A frame whose speech verb is gapped is an elliptical clause, not a quotative frame, and joins its quotation (Heb 1:5 καὶ πάλιν·; Matt 8:9 καὶ ἄλλῳ·; m38). *Valency note:* a transitive verb whose obligatory complement is absent from the line is NOT forward-closed[^7] (a bare assertion/speech verb — "I say to you …" — has an open content slot: "say *what?*"); it closes only via the cataphoric carve-out below, and only as a quotative announcement, not as an assertion-matrix.

2. **Backward referential self-containment** — the line's referents are established in prior discourse (immediately, via chain-continuity) or self-introducing within the line. Long-range antecedent dependencies (more than one ATU back without chain-continuity) fail backward containment.

A grammatically licensed break may be taken only if both lines independently pass §2.1[^8]. **§2.2 is a licence, never a waiver:** both lines of a marker-licensed break must pass §2.1, save only the BoFM a1 verbless amplifier, whose own conditions are in §2.2. A guard failure never puts two independent sentences on one line: when a whole sentence fails §2.1 on its own (Rom 9:16, verbless with an understood subject), it goes to v3/v4, not to a bind (m37 (e)). **While any case waits for v3/v4** (here, and every "in doubt → v3/v4" in this section), the published edition keeps its current lines and the case is listed in the v3/v4 queue; nothing is changed automatically in either direction (m41).

**Asymmetry:**

- **Anaphoric failure** (backward-dangling): pronouns without antecedent on the line, anaphoric demonstratives ("these things," "that day"; pointing to the speech situation does not fail), and *therefore* / *wherefore* / `לָכֵן` / `עַל־כֵּן` when the relation they express reaches back past the line just before fail backward containment. The test is the reach of the relation (`[ours]`), not a demonstrative inside the word (m82).[^9] (A *therefore* whose relation is to the line just before passes by chain-continuity — 1 Ne 3:4 "Wherefore". A causal connective itself — `כִּי`, γάρ, "for", "because" — is not an anaphor; see the reason-clause rule below.)
- **Cataphoric introduction** (forward-pointing) does NOT fail — *but the carve-out is narrow, and the discriminator is **complement-vs-quote, not verb class**.* A presentative (`הִנֵּה` + indefinite NP) and a **quotative frame introducing distinct direct discourse** ("and he said:", `וַיֹּאמֶר`) PASS: the frame is a complete cataphoric announcement and the quoted discourse is its *own* ATU (often a paragraph — unbindable). But a verb whose content follows as a **clausal complement** — *regardless of whether it is a cognition, perception, or speech verb* — is forward-incomplete ("know/say *what?*") and **binds** its complement into one ATU: `οἶδα ὅτι` / "I know that X", and equally "I say to you [that] it is well…". The verb's open valency is filled by the complement; it does not stand alone. **So: clausal complement → matrix binds; distinct quoted performance (third-party direct discourse, shown by a deictic shift) → frame stands.**[^10] Verb identity (cognition vs. declaration) is *not* the variable — it was a proxy for complement-vs-quote.

  **The performative assertion-matrix is settled by this:** a first-person performative ("I say to you," "Verily I say unto you," "I say to you that …") begs "say *what?*" identically across its surface variants and **binds** its content — it is a complement-taker, not a quotative frame.[^11]

  **Quote-status is not sufficient by itself; it counts when a deictic shift shows it**[^12] — the quoted words have their own **speaker**, shown by person, address, mood (imperative, jussive, vocative) or anchoring to that speaker's "here" / "now" — never by a first- or second-person form that belongs to the frame speaker himself (1 Ne 3:5 "I" is Lehi's; Rom 8:16 ἐσμέν is Paul's: no shift). A narrator quoting his own earlier words is a separate speech event: its forms are reckoned from that event, and an un-backshifted tense counts as anchoring (1 Ne 11:17 "And I said unto him: / I know that he loveth his children") — but only where nothing in the reported words is backshifted: a backshifted tense or person anywhere in them (the addressee as "he", "would" for "will") marks indirect speech, which binds (1 Ne 16:2 "I said unto them that I knew that I had spoken…"). A present that is equally true at the reporter's own now is not anchoring (Mosiah 27:37 "declare unto the people that the Lord reigneth"). Where the quoted words carry no deictic coordinate either way — third-person content with no complementizer (2 Kgs 9:13 מָלַךְ יֵהוּא; Acts 19:28 Μεγάλη ἡ Ἄρτεμις Ἐφεσίων) — the call is in doubt: v3/v4, not a default bind (m37 (f)). **BoFM join-default (readers-bofm a42, Stan 2026-12-01):** there the in-doubt case is read as indirect speech and binds, unless the words are an obvious quotation or are known to be one from the wider text (*"if we don't have an obvious quote and/or can't 'cheat' w/our dirty intertextual knowledge (such as the quote to amulek) we assume it's indirect"*); like every join-default it reaches another corpus only with that corpus's own evidence (§2 step 3; §7.3 #11). (Stan, m33 (a), 2026-11-30; earlier, 2026-05-26: *"our mission is not to reveal quotes, it's to reveal ATUs"*.) **Citations of scripture** (m14 Q2; readers-bofm a33): a speech or writing verb (say/saith/write; λέγω/φημί/γράφω; אָמַר/כָּתַב — never a cognition or perception verb) whose subject is a named scripture, a prophet or "it is written", and whose cited words pass forward closure (a verbless predication counts, with any restrictive relative it carries: Gal 3:10 Ἐπικατάρατος πᾶς ὃς οὐκ ἐμμένει…, 3:13; m37 (d)), marks them as a quotation even without a deictic shift; where the citing complementizer sits follows each corpus's quote-line practice (GNT: ὅτι recitativum opens the quote line; BoFM: "that" stays on the frame line). The bind/stand call rests on two punctuation-invariant *syntactic* tests — an **object-slot test** (complement vs. causal/adverbial ὅτι) and a **deixis test** (indirect complement vs. re-performed direct discourse), both feature-sourced from the Macula Greek treebank[^13] (NOT hand-adjudicated by lemma lists — see the dataset catalog in memory). Their definitions, worked examples and status are in [`binding-rules-greek.md`](binding-rules-greek.md) GRK-G1–GRK-G3 *(relocated verbatim 2026-11-30, m31)*.

**Restrictive relative clause binding** is a corollary: restrictive relatives bind to their head noun regardless of internal completeness. Restrictiveness is semantic and judged per instance — the relativizer marks it only partly (Quirk et al. 1985, §17.22, p. 1258, on the nonrestrictive relative: "Zero cannot occur, and that is very rare"; Joüon–Muraoka §158a, p. 557: relative clauses are "of two kinds, limiting and non-limiting", and אֲשֶׁר introduces both). Per-instance judgment may add a bind the relativizer rule misses; it releases a relative the rule binds only when neither line would then carry a constituent of the other's phrase (Gen 22:2: the appositive אֶת־יִצְחָק keeps the bind). In doubt → v3/v4, not a default bind.

**Reason clauses** (m14 Q1, 2026-11-30). A reason clause **inside a sentence** (because, causal כִּי, causal ὅτι, an in-sentence *for*) is a subordinate clause: grammar licenses a break before it, it must pass §2.1 in full (its own predication *and* its backward containment), and activation decides whether the break is taken — per corpus (BoFM: a21–a23's join is lifted by m119 (a), so the break is taken by default like any clause seam; a finite purpose clause keeps a21's join). γάρ and a *for* that opens a new sentence head an independent sentence and stand (a22); no join-default or read-aloud join reaches them. Which kind a *for* is — hanging on the clause before it, or opening a new sentence — is decided by its job (a22), never by the edition's capital letter or full stop (punctuation, below); in doubt it stands. A complement כִּי/ὅτι is governed by the complement-bind above, not by this rule. *(Deferred until GNT and Tanakh evidence is collected, then ruled (m36, m37 (g); Stan 2026-11-30): whether a reason or complement clause inside the scope of a question or a negation joins in every corpus — John 2:18; and whether argumentative כִּי, giving grounds for an assertion rather than the cause of an event, is read as γάρ — Gen 2:5, LXX οὐ γάρ. Until then GNT and Tanakh decide these per instance.)*

**Six allowances worked out on Book of Mormon English** — serial circumstantial participial chains; the discrete cognitive-state circumstance chain; the relative-clause-embedded speech frame; discourse-particle attribution within reported speech; discourse-particle amplification; and the cognition-frame participial allowance (Alma 33:1). **They hold under §2.1 in every corpus**, as before — as named class 0 below; their full statements, discriminators and worked BoFM examples are in [`readers-bofm/1-method/colometry-canon.md`](../../readers-bofm/1-method/colometry-canon.md) §F *(moved there verbatim 2026-11-30, decision m31 — relocation only, meaning and scope unchanged)*.

*Status (m86, m91):*
- Under the seam licence a line below the clause no longer needs a named class to exist. This paragraph's sentences "A line that is not grammatically complete is forward-closed only through a named class" and "A line that fails the grammatical tests and is in no named class stays joined" are superseded by §2 steps 1 and 2.
- Each class is now the BoFM calibration of a seam: class 0's allowances and class 1 calibrate S-a non-finite and S-c seams; the m84 and a63 candidates calibrate S-b and S-c. The gate (a)–(g) is the protocol for calibrating a sub-clausal seam in a corpus. The conditions below stay in force as those calibrations until each is redrafted.
- A break a class licenses today keeps the clause default (§2 step 3).
- m96, as this rewrite applies it, narrows class 1 (ii) and (v), and the serial-participial two-member minimum for a participle on the subject: a participle w47 classes as describing may stand inside a subject, weighted, when its head is not a bare pronoun.
- A class's conditions bar only the lines its own licence admitted before this rewrite. For a seam-licensed line they are calibration weights. Class 1 (vii) is the exception, and it bars every S-c aside as m80 states it: the aside ends its sentence or ends at a licensed, guarded break, whether or not step 3 takes that break, and neither line carries a constituent of the other's phrase (m80; Ether 2:1). Where (vii) fails for an aside the current text breaks off, the case goes to v3/v4, with published lines kept (m41).
- The cataphoric carve-out, listed in class 0, is not a calibration. It is the limit of the speech-frame bar (§2 step 2) and stays as stated.

**Named classes** (m46; ruled as m81, 2026-12-01). A line that is not grammatically complete is forward-closed only through a named class. A class is admitted only by decision, after a §7.3 #1 audit (#11 for each corpus it reaches) and, until a new gold exists, a self-consistency and a grounding audit (§2 step 4). Each class states: **(a)** its conditions, grammatical and observable, with worked pass and fail cases — no class is keyed to a rhetorical or prosodic cue, to register or to genre (m27; §2.2 (b)); **(b)** its break licence, limited to the class, or that it has none; **(c)** the break after the line; **(d)** its scope in each corpus — none reaches a corpus without that corpus's evidence (§7.3 #11); **(e)** its precedence over per-corpus rules; **(f)** where in-doubt cases go (v3/v4; m41); **(g)** its grounding, with the `[ours]` parts marked. A class never relaxes m37 (b)'s remnant floor, step 1's form-of-address rule or m40's subject-internal bar unless it names that rule and is audited for it. **Forward closure is not a licence:** a class's line stands only where step 1, §2.2 or the class's own stated licence licenses its breaks. A line that fails the grammatical tests and is in no named class stays joined. The guard applies to every line, save the a1 verbless amplifier under §2.2's own conditions, which no class extends.

- **Class 0 — grounds admitted before m46**, named here in their present scope, each owing a re-audit under this gate: the six allowances above (`readers-bofm/1-method/colometry-canon.md` §F; m31), m40's parallel heavy members (item 1 above), and the cataphoric carve-out (asymmetry, above).
- **Class 1 — descriptive participial asides** (m45, ruled as m80 after a four-lens §7.3 audit: `4-process/records/audit-m45-2026-12-01.md`). A participial phrase with no subject of its own (*having …*, *being …*, *-ing*, *-ed*) is read as describing a noun just named — a nonrestrictive postmodifier or a supplementive clause whose implied subject is that noun; the grammar leaves the two undecidable in this position.[^17] It does not pass the grammatical tests and stands only by this ruling. The break before it is licensed **for this class only**: step 1 is not extended to other non-finite phrases, and §2.2 stays the only marker licence. It passes §2.1 only when all hold:
  (i) the line before it, read without the aside, passes §2.1 and is not inside a clause whose main clause is still to come (Alma 47:27);
  (ii) its understood subject is a noun with its own role in the clause before, and the aside follows that noun's phrase directly — a phrase that may end in a name given it ("a place which was called Mormon") or in an aside already set off on the same head. Judged by meaning, never by the parse's attachment or by which word stands next to it. The head is never the clause's subject or a noun coreferent with it (a predicate nominal, Mosiah 11:22 "am a jealous God, visiting …"; the postposed subject of *there came*, 1 Ne 1:4): what the subject does or is stays under the serial-participial allowance and its two-member minimum. A noun whose only role is the participle's subject heads an absolute (BOFM-R21, kept whole: Hel 16:10). In doubt which noun → v3/v4;
  (iii) the aside as a whole carries its own complement or adjunct and begins at its first word — never a later conjunct or a gerund governed by a preposition (1 Ne 1:8 "in the attitude of singing and praising their God"); a relative clause on a noun inside it stays on its line;
  (iv) it **describes** rather than **identifies**, decided on meaning, never on a comma or on whether the noun carries a modifier; a participial that picks out which one is meant, or carries the point of the predication, binds like a restrictive relative (Mosiah 23:14 "a man of God walking in his ways"; Alma 32:41);
  (v) it is never inside a subject before its verb (Moroni 7:11 "a man being a servant of the devil cannot follow Christ"; Alma 35:8; m40);
  (vi) it is not the predicative complement of a verb of seeing, hearing, finding or meeting (1 Ne 11:24 "I beheld the Son of God going forth"; 2 Ne 16:1) — that binds;
  (vii) the break after it passes too: the aside ends its sentence or ends at a licensed break whose next line passes §2.1, and neither line carries a constituent of the other's phrase (Ether 2:1 fails).
  Whether a licensed aside is taken is step 3's call. An aside nested inside another (Mosiah 18:4 "the land having been infested …") is in doubt → v3/v4. Precedence against a per-corpus merge on a proper-noun head (BOFM-R19's PROPN branch; Mosiah 24:3) is stated before the class is built. **Scope.** (i), (ii), (iii), (v) and "identifies → binds" hold in every corpus, as consequences of §2.1 and the restrictive-relative corollary. The licence is ruled per corpus: **BoFM** — as stated. **Hebrew** — BHSA already makes the attributive participle a clause, so step 1 licenses the break and class 1 applies only as the guard; a pronominal suffix counts as the complement for (iii); HEB-B13 and HEB-B3 take precedence. **Greek** — not until a GNT ruling reconciles it with GNT-R20's attributive merge (Luke 1:19); the article does not decide describe vs identify; GNT keeps GNT-R20 meanwhile (§7.3 #11). Worked: Mosiah 18:4 "…to a place which was called Mormon, / having received its name from the king, / being in the borders of the land …"; Alma 6:7.
- **Candidate, not admitted — member of a rhetorical period.** The wiki has answered (`atu-nlp-wiki/wiki/atomic-thought-unit.md`, "When a member of a period is a complete part", 889b2ca, corrected 5bba3d6): only on grammatical conditions, whatever the register. The sources give **tendencies, not a test**: Marschall's T3(b), "a nominal or prepositional phrase which is qualified by at least one dependent" (Marschall 2024, 154), is the narrowest; her own phrase-côla are "either qualified by dependents …, associated with a pronoun …, or grouped by two", and "it would be hazardous to take this last remark as an absolute rule" (153). Taking T3(b) as the condition, and excluding members inside a clause whose predicate is still to come and forms of address until measured, are *Claude's design* (atu-nlp-wiki's label), `[ours]`; transfer to English is untested. Not admitted until a redraft on those terms passes its own audit and is ruled. A redraft must keep to lines step 1 already licenses (a later conjoin whose verb is gapped counts, m37 (a)). **In place of m37 (b)'s two-remnant floor and m40, it requires each member to be a nominal or prepositional phrase with at least one dependent of its own (T3(b)); it names those two rules and is audited for them** (m84, Stan 2026-12-02: *"i want the ruling that loosens where line breaks can go; it is clear to me that there are too many 'not reflecting atus/atu parts'"*; must-split anchor Mosiah 18:2 as Stan lined it). The redraft must also say whether a series with uneven members can still give its heavy member a line. Stan's 18:2 keeps "through the power, and sufferings, and death of Christ," together, where only the last member has a dependent, and gives "and his resurrection and ascension into heaven" its own line; that line and "and the redemption of the people" are both must-split anchors. Its variants (the condition met by each member, or by the member that takes the line) are simulated side by side (§2 default #2 in CLAUDE.md). It must also bar members inside a subject and forms of address, bound the period by one shared head, and not call the line a côlon (w22). Its audit found that the draft would split 2 Ne 2:11 "neither wickedness,", Alma 34:21 "mid-day,", 2 Cor 11:27, Rom 8:38–39 and Ps 148:9. **The redraft must define "a dependent of its own"** (readers-bofm's w37 simulation, blind reading audit round 3, 2026-12-02):
- A possessive determiner ("their covenants", "his salvation") does not count in that simulation: a determiner is not a phrase.
- Marschall's own instances count an attributive adjective as a dependent ("ἡ μόνη ἐλπίς", "δημοκρατουμένῃ", pp. 152–53; guard grounding audit, atu-nlp-wiki d9008d1), so a T3(b) reading counts it. Whether the redraft does is still open. Alma 42:15 "that God might be a perfect, just God, / and a merciful God also" meets T3(b) on adjectives, but the blind reviewer judged the split bad, because the verse's point is the pairing. It is a **must-not-split anchor candidate**.
- Two variants are simulated side by side: (i) attributive adjectives do not count; (ii) a pair under one predicate stays whole. Marschall's own phrase-côla include members "grouped by two" (153). That phrase means two phrases kept in one côlon ("a combination of a nominal phrase and a prepositional phrase", 152), and her examples keep coordinated pairs whole (μνήμη καὶ κόσμος; νόμῳ καὶ ψήφῳ, 152), so variant (ii) has a fair analogue. A possessive is not listed among her qualified phrases (*de perfugis nostris*), which weakly supports the simulation's default.

The member variants are named descriptively in that simulation (*each member* / *the line-taker*), because m84's "V2" names the ruled option, not a variant.

- **Candidate, not admitted — a reiterated subject with an apposition** (readers-bofm a63, Stan 2026-12-02: *"a63 - a"*; it keeps readers-bofm a20 and **narrows m40**). A subject that is repeated with an apposition ("X, even X …") may take its own line before its verb. Worked case, Mosiah 2:26: *And I, / even I, whom ye call your king, / am no better than ye yourselves are;*.
  - **This is not a grammar question.** A break between subject and predicate, or around an apposition, is a seam (atu-nlp-wiki 6bea26e, `atu-nlp-wiki/wiki/seam.md`); m40, a ruling, is what bars it.
  - **Grounding, as the guard grounding audit reads it** (atu-nlp-wiki d9008d1, both reads):
    - The on-point section is Quirk et al. 1985 §17.68, pp. 1303–04: "The appositives in nonrestrictive apposition are in separate information units … indicated, in speech, by their inclusion in separate tone units". Its example has subject, appositive and predicate as three tone units.
    - §17.80(c), p. 1312 ("repetition and expansion of the first noun phrase"), is the classification that brings this case under §17.68.
    - §18.58, which a63 also cites, is off-point.
    - It is a prosody fact, so a **tendency**, not grammar, and its examples are full noun phrases, not a bare *I*. Parry 2020, *Preserved in Translation*, pp. 123–24 ("Emphatic First-Person Pronouns"; cites Mosiah 2:26 and the Hebrew repeated pronoun of Isa 43:11) is now on disk as a 2-page excerpt, `atu-nlp-wiki/raw/Parry-2020.pdf` (w42 ingest, atu-nlp-wiki d711738; `find_reference.py` 2026-12-02). Its text opens on the emphatic pronoun "I, even I" (Isa 43:11). The audit found it makes no claim about units. Gesenius §135a, p. 437 says the separate pronoun is used "as a rule, only to give express emphasis".
  - **The redraft must state:** what counts as reiteration (the same referent named again, with *even*); that the subject still reaches its verb on a later line; that every line it makes passes §2.1 otherwise; and that m40's bar holds everywhere else.
  - **Scope:** BoFM. The Hebrew repeated pronoun is not admitted by this.
  - **Gate:** m46/m81 as recast by m86: a §7.3 #1 audit, self-consistency and grounding audits, and a measurement of the lines it changes.

**Punctuation has ZERO force — including parser decisions conditioned on it (parse-substrate corollary).** Editorial punctuation (commas, colons, ano-teleia, sof-pasuq) and accentuation (te'amim) are overlay added after the author's thought-structure; they have zero force in ATU decisions — barred as licensors **and as activators**; the te'amim and Skousen's lines are admitted only as outside witnesses (§2, step 4). This extends to the **parse substrate** the binding rules run on. Parsers are trained on punctuated text, so a parser's structural label can be *conditioned on punctuation* — e.g. a comma after a verbum dicendi inducing `parataxis` where an overt complementizer would have yielded `ccomp` ("I say to you**,** it is well…" → parataxis; "I say to you **that** it is well…" → ccomp — same grammatical relation, the difference is only the comma). **Such a label is NOT load-bearing.** Binding rules MUST key on **punctuation-invariant features** (lemma, POS, finiteness, head attachment) and MUST treat punctuation-conditioned label-variants as **equivalent** (a finite content clause of a speech verb binds whether tagged `ccomp` or `parataxis`). A binding boundary that flips on a comma is a punctuation-driven decision and is forbidden — even when the punctuation entered the decision indirectly, laundered through the parser. **The same holds for a v3 reader.** An adjudication that decides a break is made on punctuation-stripped text. A verdict reached on punctuated text stands only where a stripped rerun agrees. Where it does not, the case is undecided and the published line is kept (m95; m41).

### §2.2 The explicit-marker license (a grammatical licence, never a waiver)

*Status (m86, m91):*
- §2.2 is no longer the only licence below the clause; the seam list licenses those breaks. A marker never licenses a break where no seam is.
- Its closed Marker Registry is now the closed list of the D5 motivation (§2 step 3). A break at a registry marker that §2.2 takes today keeps the default action below (§2 step 3).
- The firewall stays: no analyst overlay, and the markers are discrete author lexemes, never inferred parallelism, accentuation or genre.
- The a1 verbless amplifier is excepted from the closure tests only. It answers every grammar bar, and passes backward containment by chain-continuity to the line before.

A candidate line that is **closure-eligible under (A)** — forward-closed by the grammatical tests (not by a named class of §2.1) and backward-contained by immediate chain-continuity — but which no clause boundary licenses (a gapped later conjoin is not such a line: it is an elliptical clause, licensed by §2 step 1 and taken like any other break — m37 (a)), may be **broken onto its own line when it opens with an explicit author-placed marker** from the closed **Marker Registry** (per-corpus, audited). The marker does NOT make a fragment into an ATU — the candidate line is already a legitimate unit under (A); the marker supplies the **break-license** the keep-as-is default otherwise withholds, signalling that this closure-eligible beat is a distinct authorial thought-move (escalation, restatement, enumerated parallel assertion).

**This is the framework's only *productive* (break-generating) marker licensor, and it is deliberately quarantined;** a named class of §2.1 may carry a break licence limited to itself, by its own audited ruling (m46, m81). It is distinguished from the forbidden "producer-style rule" (glossary) *only* by two preconditions, and safety rests on their conjunction — NOT on "the token is on the page" (te'amim are on the page too, and stay banned): **(a)** the candidate line independently satisfies (A) by its grammatical tests — closure-eligibility; **(b)** the break is keyed to a **closed list of discrete author lexemes**, never to inferred parallelism, accentuation, or genre. Drop either precondition and it collapses into the banned analyst-overlay category. The marker, in short, is permission to *break* a unit that is already self-standing — not permission to *create* a unit that is not.

**Scope — what needs (B) vs. what (A) already covers.** Clause-level connectives (Hebrew waw-consecutive; Greek δέ/γάρ/μέν/οὖν; English *for* opening a new sentence, judged by its job) do **NOT** need (B): each heads its own finite predication and already passes (A). (In-sentence reason clauses: see §2.1, reason clauses.) (B) is reserved for markers that license a split **below** the level (A) would license:

- **Sub-clausal asseverative / amplificative openers** that subdivide a single predication — e.g. BoFM English `yea`, `or rather`; candidate twins: Hebrew asseverative `אַף` / `כִּי`, Greek `ναί`. ("…without stubbornness of heart, **yea**, without being brought to know the word" — the `yea` clause shares the matrix verb and so fails forward closure, but the marker opens a distinct amplification beat.)
- **Parallel subordinator-stacks** — a stack of ≥2 coordinate indicative complement/appositive clauses, each propositionally complete once its shared subordinator is stripped, marked by a repeated subordinator (English "that … that … that"). The stack splits into enumerated assertion-beats. (Distinguish from a *single* subordinate complement, which binds under (A); and from *adverbial-purpose* "that"/`ἵνα`, which binds forward.)

**Registry discipline.** Each marker is registered per-corpus with its bidirectional-test status and a worked example; adding one is a [§7.3](<#§7.3 Mandatory-audit triggers (12 categories)>) closed-list-extension audit trigger, and the audit tests **firewall-conformance** (do conditions i–iii hold) not merely output quality. A token enters the registry ONLY if: (i) it is a **single discrete author lexeme** — not a repeated/positional pattern, and not an anaphoric element repurposed as a marker; (ii) the candidate line it heads is **closure-eligible under (A)** by its grammatical tests, not by a named class — propositionally complete minus the marker (a line closed only by restoring a gapped verb is licensed by §2 step 1 and needs no marker; no marker lets a bare remnant — a shared subject, object or prepositional phrase alone — stand as a line); and (iii) the break is not already licensed by §2 step 1 or by (A)'s asymmetry (clause-level connectives already pass — see Scope).

**Default action**: a break that grammar licenses (§2 step 1, a §2.2 marker or a named class's own licence included) and that leaves both lines passing §2.1 (the a1 verbless amplifier alone excepted, under its own conditions below) **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it (§2, step 3); neither joins two independent sentences, and when activation is in doubt the break is taken. KEEP-AS-IS — the lines stay merged — applies only where no licence exists or §2.1 fails, and never joins two independent sentences: a whole sentence that fails §2.1 goes to v3/v4 (§2.1, m37 (e)). Cognitive-unity gates on parallel members, parallelism class, the te'amim hierarchy and genre anchors are **never licences**; rhetorical and prosodic cues may only activate (m27), and the te'amim and Skousen never.

**BoFM registry exception to condition (ii) — the verbless amplifier** (readers-bofm a1; m14 Q3, 2026-11-30). A verbless amplifier (BoFM `yea`) starts a new line only when it is the **last constituent of its clause**: the line before must pass §2.1 without it, and nothing after it may depend on it or on the line before — no complement of the amplified noun, no verb it is the subject or object of, no further coordinate of it (this excludes Mosiah 28:3, Alma 13:27, Alma 24:10, 2 Ne 23:5). Condition (ii) is unchanged for every other corpus and marker.

## §3 Architecture — mechanical-first

The pipeline operates in stages on parse-derived clause units, with bindings applied by BHSA-feature-driven rules to produce ATU candidate groups. LLM adjudication is OPTIONAL and narrow-task, applied only where mechanical bindings cannot decide.

```
v0  Source text (with verse markers)
  ↓
v1  Parse-derived clauses (BHSA clause-atoms for Hebrew;
                           Macula Greek for Greek;
                           CoNLL-U for EME English)
  ↓
v2  Binding rules applied — ATU candidate groups
  ↓
v3  (Optional) LLM adjudication on residual cases
  ↓
v4  Editorial review of remaining ambiguity (incl. cross-verse continuity)
  ↓
v5  Published edition — the deployed text each reader site is built from
```

**Stage numbers changed 2026-11-30 (Stan, decision m34)** — sequential, no half-steps, and no stage shares a number with a folder. What each stage *does* is unchanged:

| Stage now | Was | Notes |
|---|---|---|
| v0 Source text | v0 | |
| v1 Parse-derived clauses | v1 | |
| v2 Binding rules | **v1.5** | |
| v3 LLM adjudication (optional) | **v2** | |
| v4 Editorial review | **v3** | includes cross-verse continuity (an editorial rule, never a stage of its own) |
| v5 Published edition | "Final ATU rendering" | |

**Folder names are being renamed to stage number + role** (m34 (b), m42: `v1-clauses/`, `v4-editorial/`, `v5-published/`; a number is never reassigned and a retired name never reused). BoFM is done — its published edition is `data/text-files/v5-published/`; elsewhere the published edition still lives in Tanakh `data/text-files/v2/heb/` and GNT / LXX / Vulgate `data/text-files/v1.5/`. A folder still called `v2/` is **not** stage v2. Older commits, findings and memories use the old stage numbers.

### v1 — Parse-derived clauses

Each language uses its own parse layer:
- **Hebrew**: BHSA via Text-Fabric (ETCBC). Unit = `clause_atom`.
- **Greek**: Macula Greek (Clear-Bible). Unit = clause node.
- **EME English** (BoFM): Stanza CoNLL-U. Unit = sentence.
- **Latin** (planned): UD-Latin or LDT.

Output: one parse-derived clause per record, with linguistic features attached (clause type, head verb lemma, relation tags, etc.).

### v2 — Binding rules (was v1.5)

A small catalog of **binding rules**, each grounded in the bidirectional test, takes the v1 clauses and merges them into ATU candidate groups. Each rule fires based on parse-derived linguistic features (clause type, head lemma, text prefix after pointing-strip).

For Hebrew, the validated catalog is **14 numbered binding rules, 13 live** (HEB-B1–HEB-B14, HEB-B4 retired); see [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md).

All bindings fire only **within a single verse**. The current architecture binds adjacent clauses (it does not split below clause-atom or bind across verse boundaries).

### Cross-verse continuity — an editorial rule, applied at v4

The mechanical binding fabric (v2) operates strictly within single verses by design — verse boundaries are versification artifacts, not parse-derivable features, so the mechanical layer cannot decide cross-verse merges without judgment input. But a real class of structural cases exists where **a single atomic thought spans a verse boundary** because LDS / MT / KJV versification chunked the source text in a way that breaks the structural thought-unit (e.g., a topic-fronted NP in verse N whose finite predication arrives in verse N+1; a subordinator at end-of-verse whose clause begins in the next).

**The rule:** when an editorial decision identifies a cross-verse continuity case, **the sense-line stays intact in the EARLIER verse's block**. The versification reference for the continuation is preserved by an **inline superscript verse-number marker** rendered as a clickable anchor in the HTML output. The mechanical fabric's "no cross-verse binding" guard remains intact; this is a strictly Layer-3 editorial override.

**Detection criteria (cross-corpus; per-corpus refinements in each binding-rules-*.md):**
- Verse N ends with a token sequence lacking finite predication (NP fragment, dangling subordinator, construct-state head whose nomen rectum opens verse N+1)
- Verse N+1 opens with an anaphoric subject pointing to verse N, a coordinator continuing a stack from verse N, or speech content following a speech-intro at end of verse N
- Never merge across a **source-edition paragraph break**: Hebrew petucha פ / setuma ס (scribal — Tov 2000, pp. 323, 336), Greek editorial paragraph breaks, BoFM chapter and section breaks. This is a MUST-NOT policy guard against over-merge, not a claim of authorial intent.

**Per-corpus implementations (live):**
- **Tanakh**: Rule H10 (most elaborated). Validator: `readers-tanakh/validators/colometry/validate_cross_verse_continuity.py`. Triggers: bare subordinator (אֲשֶׁר / כִּי / אִם / לְמַעַן / פֶּן), waw-prefix at verse-end, construct-state with nomen rectum in N+1, speech-intro without לֵאמֹר followed by direct speech.
- **GNT**: Inline superscript renderer `readers-gnt/scripts/build_books.py:_wrap_verse_markers()`. The merged ATU's source text embeds unicode superscript digits (²³⁴⁵...) at the verse boundary; the HTML renderer wraps them in `<sup class="verse-marker" id="v-{ch}-{n}-inline">N</sup>`.
- **LXX**: cross-verse-continuity-merge per `readers-gnt/private/01-method/colometry-canon.md §3.17` (Greek-projection inherits GNT convention; current LXX implementation TBD).
- **BoFM**: ported (data file: `data/text-files/v4-editorial/cross-verse-merges.json`).

**Mechanism shape (cross-corpus shared design):**
- A per-corpus data file declares each cross-verse merge — first verse ref, the trailing text-or-token boundary in the first verse, the leading text in the next verse that fuses upward, and the inline verse-marker character to embed at the seam.
- The corpus's renderer applies the merge when the published edition (v5) is generated: the merged ATU lives in the earlier verse's block; the later verse's block starts with whatever ATU content follows the merged head.
- The HTML build step converts inline superscript digits to `<sup class="verse-marker">` anchors so the versification reference is preserved, clickable, and addressable by TOC.

### v3 — LLM adjudication (optional; was v2)

For cases the mechanical layer cannot decide (typically length-dependent restrictive ʾăšer, aetiological formulas, dense parallelism), narrow per-group LLM calls answer specific yes/no questions. This is OPTIONAL — the mechanical layer alone produces a publishable draft.

When used, the LLM:
- Receives one clause-group + 2-3 prior groups as context
- Answers a single narrow question (e.g., "how many ATUs in this group?")
- 3 independent passes with agreement scoring

The LLM does NOT do chapter-level rendering. Its scope is narrow per-group adjudication on the mechanical layer's residuals.

### v4 — Editorial review (was v3)

The editor adjudicates between the mechanical-first output and any v3 LLM verdicts, plus inspects flagged-uncertain cases. Output is the final ATU rendering.

For chapters where the editor produces a hand-validated rendering, v0–v3 serve as cross-check, not replacement.

### v5 — Published edition

The deployed text each reader site is built from — the output of v2–v4. Where it lives today is in the map above; m34 (b) renames those folders by role.

## §4 Per-corpus instantiation

The framework is corpus-agnostic. Each corpus instantiates:

1. **Data layer**: source text, parse layer (BHSA / Macula Greek / Stanza CoNLL-U / etc.), version-anchoring (TAHOT / Strong's / Skousen)
2. **Binding-rule catalog**: language-specific (Hebrew HEB-B1–HEB-B14 validated; Greek / EME / Latin TODO)
3. **Pipeline scripts**: chapter-parametric `pilot_config.py` + `v1_extract` + `v1_5_apply_bindings` + `v3_compare`
4. **Editorial review surface**: per-batch review file in `directives/replies/`

**Currently validated**: Hebrew (Tanakh) across 4 genres — narrative+dialogue, wisdom poetic, prophetic poetic, casuistic legal-list.

## §5 Validation status

**Hebrew Tanakh — four chapters tested cross-genre:**

| Chapter | Genre | Pipeline=cold-eye | F1 vs LDHB | Precision | Recall |
|---|---|---|---|---|---|
| Gen 22 | Narrative+dialogue | 83% (20/24) | 91.2% | 92.9% | 89.7% |
| Psalm 1 | Wisdom poetic | 100% (6/6) | 88.9% | 100% | 80.0% |
| Isaiah 53 | Prophetic poetic | 58% (7/12) | 88.3% | 82.9% | 94.4% |
| Lev 11 (v.1-12) | Legal-casuistic | 25% (3/12) | 85.2% | 79.3% | 92.0% |

Boundary F1 is genre-stable (85-91%). Recall is consistently ≥ 80%. Precision varies (79-100%) — pipeline is conservative on prose, over-segments in dense parallelism and legal lists. **The 14-rule mechanical layer produces ATU drafts requiring 5-25% editorial absorption depending on genre.**

**Lexham Discourse Hebrew Bible (LDHB)** is consulted as a calibration reference; the pipeline does not depend on it at runtime. See [`methodology-position.md`](../4-process/methodology-position.md) for the "Lexham-consulted but not utilized" framing.

## §6 Known gaps

Three architectural gaps the mechanical binding layer (v2) cannot currently handle:

1. **Sub-clause gapping** — when BHSA puts two ATUs inside one clause-atom via verb-ellipsis in parallel comparatives (Gen 22:17 stars + sand pattern). Requires sub-clause splitter.
2. **BHSA-fine subject-predicate split** — when BHSA puts one ATU across two clause-atoms (subject NP + asyndetic verb predicate, Ps 1:3 vekhol-asher-ya'aseh / yatzliach). HEB-B14 handles the common case; some variants remain.
3. **Length-dependent restrictive ʾăšer** — propositionally-weighty asher clauses with internal subject + verb sometimes stand as own ATU (Stan's editorial choice), sometimes bind. Not mechanically decidable.

All three are appropriate cases for optional v3 LLM adjudication or v4 editorial review.

## §7 Change discipline

The change protocol governs: when a canon change requires hostile audit; what audit-evidence must appear in the commit message; how the commit-msg gate enforces compliance; the self-test, self-consistency audit trigger, and proposed-rule adoption protocol.

The bidirectional test [§2](<#§2 The criterion — what licenses a standalone ATU>) is the substantive criterion any binding rule traces back to. The change discipline below governs HOW canon changes (rule additions, scope claims, closed-list extensions) are proposed, audited, and committed.

### §7.0 Categories A / B / C

Every proposed change falls into one of three categories:

- **Category A — Editorial slippage.** Suboptimal break with no theological or rhetorical stakes. Apply confidently.
- **Category B — Rhetorical shape.** The break changes how the speaker builds an argument. Flag and ask before applying.
- **Category C — Theological / textual-critical weight.** Break placement carries doctrinal or textual-critical implication. Flag and discuss before touching.

**Mechanical-rule authority.** When a settled mechanical rule's UD signature fires unambiguously and the rule's heuristics resolve without ambiguity, the change is **Category A by default**. The canon IS the approval — no per-item flagging is required. Bump to Category B only when rhetorical weight is independently implicated. Bump to Category C only when theological weight is independently implicated. **Default-bumping mechanical hits to B out of caution is a failure mode** — it inverts the canon's authority and creates unnecessary friction.

**Default.** When uncertain between mechanical and non-mechanical, treat as mechanical if the UD signature is clean. When uncertain between A and B/C on editorial/rhetorical grounds, treat as Category B.

**Scope/precedence/closed-list diagnostic.** Canon additions that include ANY of the following are **Category B by default**, regardless of how they are framed:
- A scope claim (*"rule X applies to / does not apply to Y"*)
- A precedence claim (*"rule A trumps rule B"*)
- A closed-list extension (adding a verb class, a named category, a SCOPE-exclusion item)
- A named-category carve-out (introducing a new gating category)

This diagnostic catches the failure mode where a canon change is self-framed as "documenting existing practice" or "scope clarification" but substantively asserts a new judgment. [§7](<#§7 Change discipline>) operationalizes this diagnostic for commit-time discipline.

### §7.1 Authority

This document is the authoritative specification of the framework, categories, and change protocol. Per-corpus canons reference this document by stable section ID. They MUST NOT inline framework prose.

### §7.2 Proposal requirements

Proposals to change an existing rule, add a new rule, or retire a rule MUST:

1. **State the target-language syntactic fact.** Cite the UD label and traditional-grammar vocabulary. If no such fact can be cited, the proposal is insufficient.
2. **Provide corpus evidence.** Worked examples from the actual text — not hypotheticals.
3. **Survive adversarial audit** (when any mandatory-audit trigger fires; see [§7.3](<#§7.3 Mandatory-audit triggers (12 categories)>)).
4. **Apply uniformly.** If the rule fires in one place, run the validator or equivalent sweep to catch every instance. Sedimented inconsistency is the primary failure mode.
5. **Defensibility capture.** Every new rule, sub-rule, or merge-override added to the canon MUST carry three elements:
   - **WHY** — the editorial reason the rule exists.
   - **HOW WE KNOW** — corpus evidence + adversarial validation.
   - **SCOPE** — where the rule applies, where it doesn't, interaction with other rules.

   These elements live in the per-rule scholarship file (`2-evidence/scholarship/<rule-id>.md`), not in the operational canon entry.
6. **Re-evaluate deferred items when the rule-set changes.** Items previously classified as REVIEW-REQUIRED or deferred-editorial MUST be re-evaluated against the updated rule-set.
7. **Update the canon.** Per-change rationale (audit-dispatch evidence, retraction precedent, scope claim) lives in the commit message — the durable audit trail. The canon prose itself reads as the current method. Never edit history silently.

### §7.3 Mandatory-audit triggers (12 categories)

For proposals matching ANY of the following triggers, an adversarial audit (hostile-agent dispatch or equivalent external skeptical review) MUST be dispatched and its findings reflected in the commit. Skipping audit on a triggered proposal is a protocol violation.

1. **New named rules / sub-clauses / categories** — including precedence cross-references between rules.
2. **Rule status promotions** — *proposed* → *settled*. Removes the hedge; stakes increase.
3. **Spot-check-based proposals** — any canon claim resting on less than full-corpus-sweep evidence.
4. **Reclassification of canon-recorded Category B/C items** — once recorded, subsequent sessions cannot silently reclassify under a different rule-framing.
5. **Rule deletions or SCOPE narrowings that retire live applications** — retiring a rule is as high-stakes as adding one.
6. **Mechanical signature / validator changes under settled rules** — adding a verb class, refining a UD trigger, changing validator conditions silently expands or contracts rule coverage.
7. **Corpus sweeps ≥5 instances under a settled rule** — the collective scope-claim needs audit even when individual instances are Category A.
8. **Canonical example additions to settled rules** — examples shape rule interpretation.
9. **Meta-rule changes to [§7](<#§7 Change discipline>) Change Protocol itself.**
10. **Discipline-shifting memory file additions** — new memory files that shape how the apparatus is operated are behaviorally-governing.
11. **Cross-project imports or recoveries from retired canon** — provenance from a sibling project or older version is not validation; the imported claim MUST have target-corpus evidence independent of its source.
12. **Corpus-fit verification — post-codification AND post-detection.**
    - **(a) Post-codification.** When a new rule, sub-clause, or named pattern is codified, the rule is **not "closed" until a corpus-wide goal-fit audit has confirmed** (i) all eligible instances conform OR (ii) all residuals are explicitly enumerated. Codifications based on partial-corpus evidence are vulnerable to undercount.
    - **(b) Post-detection.** This trigger ALSO fires when an existing (settled) rule's violation is detected. Application drift accumulates on long-codified rules. Schedule same-rule full-corpus re-sweep within the same session or as the next session's first task. Goal-fit failures cluster — finding one of a shape elsewhere is the predictable outcome of partial-sweep history.

**Audit dispatch — parallel by default.** When a proposal triggers multiple audit dimensions, dispatch all in a single message with multiple agent calls. Sequential only when audit A's verdict determines whether audit B should run.

### §7.4 Audit-skippable categories

All of the following MUST hold for a proposal to bypass audit:

- Category A mechanical corpus edits per already-codified rules (sweep-scale ≥5 still triggers #7 regardless).
- Typo fixes; cross-reference updates that don't assert precedence; internal formatting cleanups.
- Deletions of items already reverted in the same session (audit-trail cleanup).
- Defensibility-capture additions (WHY/HOW WE KNOW/SCOPE) to already-settled rules **without changing the rule's scope**.

### §7.5 Audit-evidence in commit messages

Every commit message that touches a per-corpus canon MUST declare audit-status explicitly:

- `Audit-skippable per [§7.3](<#§7.3 Mandatory-audit triggers (12 categories)>) ([reason])` with the reason citing one of [§7.4](<#§7.4 Audit-skippable categories>) categories; OR
- `Audit dispatched: [evidence]` with concrete reference (parallel-agent verdicts, prior-commit pointer).

Omission is itself a discipline failure — visible at a glance in `git log`. The mechanical commit-msg gate detects extension patterns and requires an audit-evidence keyword; the explicit declaration is the editor-side discipline that front-loads (and complements) the gate.

### §7.6 Self-test before commit

Before committing a canon change, run the five-question self-test:

1. Does this change include a scope claim, a precedence claim, a closed-list extension, or a named-category carve-out? → audit.
2. Does this change rest on spot-check evidence rather than a full-corpus classification? → audit.
3. Does this change reclassify or delete previously-settled canon content? → audit.
4. Did this session codify a new rule or named pattern, AND has the corpus-fit sweep NOT yet been run on the full corpus? → run goal-fit + application-consistency audits before commit, OR enumerate residuals in the session's pending file as next-session FIRST item.
5. If no to all four → probably skip-safe.

### §7.7 Self-consistency audit trigger

When a session adds ≥2 new canon subsections, rules, or merge-overrides, run a light self-consistency audit before wrap:

- All new cross-references resolve.
- No new rule contradicts an existing rule.
- All three defensibility elements (WHY / HOW WE KNOW / SCOPE per [§7.2](<#§7.2 Proposal requirements>)) are captured for each addition (in the scholarship companion, not the canon).

Short pass; catches stale cross-refs and incompatibilities cheaply.

### §7.8 Proposed-rule adoption protocol

A rule labeled *proposed* is a rule awaiting corpus verification. "Proposed" is a testable state, not a hedging license.

**Adoption criteria.** A proposed rule is adopted when its first corpus sweep produces **≥80% clean categorization** — 80%+ of matched instances resolve to unambiguous SPLIT or MERGE decisions without heuristic ambiguity. Ambiguous residue ≥20% signals the rule needs refinement before adoption.

**Sweep-then-decide workflow.**
1. Write validator implementing the rule's conditions.
2. Run against full corpus.
3. If clean ≥80% → apply clean decisions mechanically (Category A per [§7.0](<#§7.0 Categories A / B / C>)), remove "proposed" label; capture the adoption evidence (sweep counts, audit verdicts) in the commit message.
4. If clean <80% → identify the ambiguity pattern, refine the rule with an explicit sub-clause, re-run.
5. Repeat until clean ≥80%, then adopt.

**Do not flag clean categorizations for per-item review.** A proposed rule whose conditions are met is as authoritative as an adopted rule on those specific instances; the "proposed" label only gates corpus-wide sweep confidence, not per-instance application.

### §7.9 Binding-rule design checklist (per-rule additions)

Adding or modifying a binding rule MUST also:

1. Identify the BHSA (or equivalent parse-substrate) features that drive the rule
2. Test against the validated chapter set (Gen 22 / Psalm 1 / Isaiah 53 / Lev 11) — or per-corpus equivalent
3. Verify no regression in cold-eye-match or F1 on prior chapters
4. Document under [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md) (or per-language equivalent)

The bidirectional test [§2](<#§2 The criterion — what licenses a standalone ATU>) is the substantive criterion. Any proposed binding must trace back to it. Rules that produce candidate boundaries WITHOUT cognitive-criterion grounding (te'amim hierarchy as primary, parallelism class as primary, aesthetic preference) are forbidden.

---

## Where to read next

- [`toolset-architecture.md`](../3-implementation/toolset-architecture.md) — pipeline implementation per stage
- [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md) — the 14 validated Hebrew binding rules
- [`apparatus.md`](../3-implementation/apparatus.md) — scope statement
- [`methodology-position.md`](../4-process/methodology-position.md) — LDHB / discourse-grammar relationship
- [`../memories/`](../memories/) — discipline lessons

---

## Notes and references

*Added 2026-11-30 in answer to Stan's vault notes on §1–§2 (archived verbatim: `.archive/vault-notes/framework-annotated-2026-11-30.md`). Defensibility capture only (§7.4): no rule's wording or scope changed. Every quotation was found in its source on disk; `[ours]` marks a claim no source on the shelf states. Wording problems the notes surfaced are named here and fixed by the m14 §2 amendment (ratified and applied 2026-11-30), which goes through §7.3.*

[^1]: Thought and predication often coincide: about 60% of substantive intonation units are single clauses, and "speakers aim at verbalizing a focus of consciousness in the format of a clause" (Chafe 1994, 65–66); "The clause ('sentence') is the basic information processing unit in human discourse" (Givón 1983, 7). Treating the two as distinct units is `[ours]`.

[^2]: `[ours]` — forward closure as an ATU criterion is the framework's own. The grammar facts it is built from are footnoted one by one below.

[^3]: Hebrew: "In languages with obligatory verb agreement — most commonly pertaining to the subject — (cf. Biblical Hebrew, Amharic, Hausa, Spanish) — those clitic pronouns/agreement will code both points A and B" (Givón 1983, 30). Latin: "The personal pronouns are not expressed as subjects, except for distinction or emphasis" (Allen and Greenough 1903, §295a, p. 176). Greek: the nominative personal pronouns "are employed according to the standards of good style as in classical Greek for contrast or other emphasis" (Blass, Debrunner and Funk 1961, §277(1), p. 145) — otherwise the verb's ending carries the subject.

[^4]: Hebrew: Joüon–Muraoka 2006, §154 (the nominal clause); הִנֵּה with an indefinite noun "is best analysed as a one-member nominal clause" (§153 n., p. 527). Greek: "The verb as a copula can be omitted in the NT as in Greek and other Indo-European tongues from the earliest times (pure nominal sentence). Omission is the rule in Hebrew" (Blass, Debrunner and Funk 1961, p. 70, introducing §127). Latin, which the sentence above does not list, behaves the same way: "The copula *sum* is very commonly omitted in the present indicative and present infinitive" (Allen and Greenough 1903, §319b, p. 195).

[^5]: Present-Day English has verbless clauses chiefly as reduced clauses, where "it is often possible to postulate a missing form of the verb *be*" (Quirk et al. 1985, §14.9, p. 996). Early Modern English: **contradicted for Shakespeare.** Abbott 1884, §403, p. 290, is headed "Ellipsis of It is, There is, Is": "So beauty blemish'd once (is) for ever lost" (*Passionate Pilgrim* 13); six of its seven examples are verse, one is prose dialogue ("every man that dies ill, the ill (is) upon his own head", *Henry V* iv.1.197); §402 explains the parallel dropping of the nominative. Whether KJV or Book of Mormon prose drops the copula is untested. Reworded 2026-12-01 under atu-nlp-wiki w34 (a) from "EME English requires overt copula" to a working default; testing KJV and Book of Mormon prose is open. Görlach 1991: not found (searched 2026-11-30). *(Corrected 2026-12-01, found by the wiki: this note said Abbott does not state the point — the search looked for "copula", a word §403 never uses.)*

[^6]: The grammar: "gapping occurs when a second or subsequent conjoin of a complex coordination contains a medial ellipsis" (Quirk et al. 1985, §13.92, p. 974). Counting the restored clause as closed is `[ours]`.

[^7]: Complementation "completes the specification of a meaning relationship which that word implies" (Quirk et al. 1985, §16.1, p. 1150; defined at §2.32). Applying it to "I say to you" is `[ours]`.

[^8]: `[ours]` — no grammar or discourse theory on the shelf states it. For comparison, not warrant: Givón 1983 (topic continuity); Lambrecht 1994 (activation). Restated 2026-11-30 under Stan's m14 (b) ruling: grammar licenses, the test guards, activation decides.

[^9]: Pronominal coding needs an active referent: "the only one-to-one correlation between a formal category and a cognitive state is the one between lack of prosodic prominence and/or pronominal coding and activeness" (Lambrecht 1994, 108), stated "in English. The extent to which this latter statement applies to other languages is subject to empirical verification" (ibid.). Causal כִּי: "The most common conjunction is כִּי, and one of its many meanings is *because, for*"; sometimes "what follows כִּי is not a logical cause … but the evidence of, or an argument for, the preceding assertion" (Joüon–Muraoka 2006, §170d–da, p. 599). *Therefore*: Halliday and Hasan **do not support** grouping it with anaphoric pro-forms. They list "therefore, thereupon, whereat" among conjunctive adverbs, "compound adverbs in *there-* and *where-*" (1976, 231), and say of *therefore* and *thereby*: "We no longer feel that these have a demonstrative in them" (230); only an analytic phrase with an explicit reference item ("as a result of that") "strictly speaking … belong[s] with reference" (230). So the English words are conjunctions, and the line was reworded to test the reach of the relation, not a demonstrative (m82, 2026-12-02; atu-nlp-wiki w35 (a)). לָכֵן / עַל־כֵּן: Halliday and Hasan do not treat Hebrew. The Hebrew grammars give partial support for a backward referent in the כֵּן element: Joüon–Muraoka §170h, p. 600 (עַל־כֵּן "because of that"), and Waltke and O'Connor p. 666 (לָכֵן "the foregoing being the case, therefore"). §170o, cited here before, does not say it, and §170 n. 4 concerns כִּי־עַל־כֵּן. So the grammar may differ from English while the test is the same. *Corrected 2026-12-02 by atu-nlp-wiki's guard grounding audit (`atu-nlp-wiki/wiki/guard-grounding-audit.md`, d9008d1; both reads): this note had said neither PDF has a text layer, which is false.* Left open and `[ours]`: why a far-reaching *therefore* fails while *for*, also a conjunction, is governed by the reason-clause rule. *Fixed 2026-11-30 by the m14 amendment (recorded here):* "deictic demonstratives" should read *anaphoric* — deixis points outside the text; and causal כִּי failing here conflicts with *for* / γάρ passing in §2.2.

[^10]: `[ours]`. Grammar alone treats the quote as the verb's object: "the structure is defective without the direct speech, which obligatorily complements *said*" (Quirk et al. 1985, §14.29, p. 1022); "a *verbum dicendi* with a direct speech as the object" (Joüon–Muraoka 2006, §157b, p. 555). The frame/quote split rests instead on the deictic shift: direct speech "purports to give the exact words that someone … utters"; indirect speech "conveys in the words of a subsequent reporter what has been said" (Quirk §14.28, p. 1021); "there is a gradient from direct speech that is clearly independent to direct speech that is clearly integrated into the clause" (p. 1023). Cf. Langacker 1991, §6.2.2.1 *Indirect Speech* (p. 253) and §6.2.3.2 *A Shifted Deictic Center* (p. 266).

[^11]: `[ours]` — in "I say to you", speaker and reporter are the same person, so no deixis shifts; binding the content is the framework's call. *Fixed 2026-11-30 by the m14 amendment:* `ἀμὴν λέγω ὑμῖν` is no longer listed among the frames that *stand*.

[^12]: Stan ruled 2026-11-30 (m33 (a)): quote-status is not sufficient by itself; it counts only when shown by a deictic shift — the quoted words have their own speaker, "I", "you", "here", "now". Applied 2026-11-30 (m14 amendment).

[^13]: Greek-specific: these tests read Macula features, which exist only for the GNT; their definitions are in [`binding-rules-greek.md`](binding-rules-greek.md). Hebrew needs its own rule — "Genuine indirect speech is rather rare" and "What is presented as direct speech is often cast in terms of the speaker or narrator" (Joüon–Muraoka 2006, §157ca–cb, p. 556); and כִּי introduces direct speech as well as content clauses (§157c, p. 555), so the conjunction cannot sort them. English (BoFM): the object-slot distinction corresponds to UD `ccomp` vs. `advcl`.

[^14]: The definition is atu-nlp-wiki w9 (Stan, 2026-12-01). Demetrius on the côlon: "the côlon constitutes not a complete thought, but a part of it, yet a complete part. For just as the arm, which is a whole of a certain kind, has parts such as fingers and the forearm which themselves again are wholes, inasmuch as each of them has its proper limits …" (*Eloc.* 2–3, in Marschall's translation: Marschall 2024, 65). Demetrius's complete parts are the members of a period; borrowing the phrase for the method's line is an analogy, not an identity (w22), and extending it to the named classes of §2.1 is `[ours]`.

[^15]: "One focus" borrows Chafe's "focus of consciousness". Chafe sizes it by the intonation unit: "Apparently a focus of consciousness is typically expressed with four words of English" (Chafe 1994, 65), a modal length that "suggests a cognitive constraint on how much information can be fully active in the mind at one time" (69). He also writes, hedged, that "It appears that speakers aim at verbalizing a focus of consciousness in the format of a clause", though they "are often forced to spread the clause across several intonation units" (66), and that each clause "verbalizes the idea of an event or state" (69). Reading the ATU's "one focus" as one clause-format event or state idea — so that a clause-length line can be one focus and still run past the span — goes beyond Chafe: it is the wiki's reading (`atu-nlp-wiki/wiki/atomic-thought-unit.md`, "What 'one focus' means for a written line", 889b2ca, corrected 5bba3d6), `[ours]`. Two limits stay attached: Chafe's account is of speech, and reading by foci is untested (293); and a clause-length line may carry more than one new idea.

[^16]: Demetrius: "the shorter periods consist of two côla, the longest of four" (Marschall 2024, 68); Cicero fixes no limit and names the speaker's "strength and breath" (101); Quintilian holds that "the length is limited by memory capacity" (113). Kintsch and van Dijk 1978 assume a buffer of four propositions (386), "an arbitrarily chosen value of s = 4": one to three fit nearly as well, ten does not (389); their unit is the proposition. Applying these limits to arcs of lines, and the rule that the arc places no break and removes none, are `[ours]`.

[^17]: Nonfinite clauses can postmodify a noun nonrestrictively: "nonrestrictive -ing and -ed clauses only correspond to relative clauses where the relative pronoun is subject" (Quirk et al. 1985, §17.34, p. 1270); restrictiveness is semantic — "almost any head that can be restrictively modified is also susceptible of nonrestrictive modification" (§17.3, p. 1240). The same grammar calls such clauses "equivocal between adnominal and adverbial role" (§17.34, p. 1271) and, for Present-Day English, puts *having*/*being* clauses on the adverbial side: they "generally cannot be postmodifiers of noun phrases" (§15.61, p. 1125); right after the antecedent the choice is "impossible (and semantically unimportant) to decide" (ibid.). Early Modern English participial clauses "can be related to relative or adverbial clauses … the range of uses was greater in EModE than it is today" (Görlach 1991, §6.8.5, p. 127). KJV and Book of Mormon prose are untested. Reading the noun as the implied subject and giving the aside its own line are `[ours]`.

**References.** Allen, J. H., and J. B. Greenough. 1903. *New Latin Grammar for Schools and Colleges.* Boston: Ginn. · Blass, F., A. Debrunner, and Robert W. Funk. 1961. *A Greek Grammar of the New Testament and Other Early Christian Literature.* Chicago: University of Chicago Press. · Chafe, Wallace. 1994. *Discourse, Consciousness, and Time.* Chicago: University of Chicago Press. · Givón, T., ed. 1983. *Topic Continuity in Discourse.* Typological Studies in Language 3. Amsterdam: John Benjamins. · Görlach, Manfred. 1991. *Introduction to Early Modern English.* Cambridge: Cambridge University Press. · Halliday, M. A. K., and Ruqaiya Hasan. 1976. *Cohesion in English.* London: Longman. · Joüon, Paul, and T. Muraoka. 2006. *A Grammar of Biblical Hebrew.* Rev. English ed. Subsidia Biblica 27. Rome: Pontifical Biblical Institute. · Kintsch, Walter, and Teun A. van Dijk. 1978. "Toward a Model of Text Comprehension and Production." *Psychological Review* 85 (5): 363–94. · Lambrecht, Knud. 1994. *Information Structure and Sentence Form.* Cambridge: Cambridge University Press. · Langacker, Ronald W. 1991. *Foundations of Cognitive Grammar*, vol. II. Stanford: Stanford University Press. · Marschall, Priscille. 2024. *Colometric Analysis of Paul's Letters: Methodological Foundations and Application to 2 Corinthians 10–13.* WUNT 2/603. Tübingen: Mohr Siebeck. · Quirk, Randolph, Sidney Greenbaum, Geoffrey Leech, and Jan Svartvik. 1985. *A Comprehensive Grammar of the English Language.* London: Longman. · Wallace, Daniel B. 1996. *Greek Grammar Beyond the Basics.* Grand Rapids: Zondervan.
