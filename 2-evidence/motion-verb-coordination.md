# "Came and stood": motion and posture verbs joined to a second verb

Stan, 2026-12-03, on the m107 exception for motion and posture verbs (*"came and stood before them"* stays on one line): *"I seem to recall from a Hebrew language class learning that 'came and __' verbs were indeed a special category or phenomenon?"* They are, in both Hebrew and English grammar. Read in `atu-nlp-wiki/raw/` this day.

## Hebrew: Gesenius-Kautzsch-Cowley 1910, §120

- **§120d, p.386.** When a complementary verbal idea is coordinated with *waw* rather than subordinated, "As a rule, here also … the principal idea is introduced only by the second verb, while the first … contains the definition of the manner of the action". The example is Gn 26:18, "and he returned and digged, i.e. he digged again". GKC's footnote compares English "I will try and do it".
- **§120g, p.387.** The imperatives of קוּם (arise) and הָלַךְ (go) "are exceedingly common with the sense of interjections, before verbs which express a movement or other action". The examples are "arise, walk" (Gn 13:17) and "come, let us go" (1 S 9:10). Read at PDF p.411.

Joüon–Muraoka (2006 English ed., PDF p.1531; section number not read) notes that the *w-qatal* "is common after the imperative of verbs of motion", as in "go and tell", and cites Dallaire on "hendiadys".

## English: Quirk et al. 1985, §13.98 (printed p.978, PDF p.996)

**Pseudo-coordination.** "When they precede *and*, members of a small class of verbs or predications have an idiomatic function which is similar to the function of catenative constructions … and which will be termed pseudo-coordination." Quirk's examples:
- "They sat and talked about the good old times" is "similar in meaning to They sat talking";
- "Run and tell him";
- "Why did you go and do a silly thing like that?"

The class is named: *try*; *stop, go, come, hurry up, run*; and the positional verbs *sit, stand, lie*. Quirk calls it informal in modern English. KJV and Book of Mormon English use it in narrative ("came and stood", "arose and went").

## Is the first verb a helping verb?

Stan, 2026-12-03: *"It's really closer to a helping verb or modal … or something?"* Close to one, and both grammars say so. Each places the first verb between a full verb and an auxiliary:
- **GKC §120a (p.385, PDF p.409).** The first verb is "a relative verb (incomplete in itself)" that "receives its necessary complement in the form of a verbal idea". In these combinations "the principal idea is very frequently represented by the subordinate member …, whilst the governing verb rather contains a mere definition of the manner of the action".
- **Quirk §13.98.** Pseudo-coordination is "similar to the function of catenative constructions (cf 3.49)". Quirk's note to §3.1 (PDF p.114) says verbs "variously termed marginal modals, semi-auxiliaries, catenative verbs, etc have a status intermediate between that of main verbs and that of auxiliary verbs" (§§3.40–3.51).

It is not a full auxiliary. The note from Quirk PDF p.527 below says a finite second verb tilts the first back toward its full meaning. For the line rule, though, it behaves like one: it is incomplete without the verb it serves, as an auxiliary is. That puts it with m104 (a verb never left without its fronted object) and m105 (a subject never left alone): no line ends on a word still waiting for what completes it.

## What it means for the line rule

In pseudo-coordination the first verb gives the manner or setting, and the second carries the event. "Came and stood before them" is one event, not two. That is why m107's guard, which keeps two verbs that each carry their own idea on separate lines, exempts a first verb of motion or posture.

**A caveat from Quirk (PDF p.527, cross-referring to §13.98).** "When the coordinated clause is finite, the sense of the preceding verb is tilted towards its full lexical meaning." Quirk compares "I'll go and visit my mother", "I went and visited my mother" and "I went and I visited my mother", and says "It is only in the first of these that the coordinated part has the resemblance to obligatory adjunct." The caveat turns on finite versus bare forms, not on whether the first verb has a complement. Quirk's own examples carry one ("They sat and talked about the good old times"; "Don't just stand there and grin"). Many Book of Mormon cases are bare forms after *do*, *would* or *to*, which is Quirk's core case:
- "they did come unto me and partake of the fruit" (1 Ne 8:16);
- "they would not come unto me and partake of the fruit" (1 Ne 8:18);
- "was about to flee from before me and return to the city" (1 Ne 4:30).

The plain finite past ("he came and stood before me", 1 Ne 8:5) keeps more of the first verb's own meaning. m107 as ruled exempts a first verb of motion or posture with no further condition. Any narrowing would be a new question for Stan, not a reading of this source.

**The simulation's list.** As read this day, `seam_sim.py:109` holds:
- `POS_MOTION` = sit, stand, lie, lay, come, go, run, walk, ride, fly, kneel, lean, hurry, rush, flee, hasten.

It covers Quirk's class apart from *try* and *stop*, which are not motion verbs. The GKC class has two verbs it lacks:
- *return*: Gn 26:18, "he returned and digged";
- *arise/rise*: §120g, and KJV "arose and went".

readers-bofm added them for the pair rule only, at 170824b: `seam_sim.py:115` `PAIR_MOTION = POS_MOTION | {"return", "arise", "rise"}`. At N=6 this changes one verse: Alma 11:41 "all shall rise from the dead and stand before God" joins.

A first verb outside the class, such as *baptized … and were filled* (Mosiah 18:16), is a true coordination of two events, and Stan rules that it splits (m107).
