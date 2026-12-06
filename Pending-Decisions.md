# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`Decision-Log.md`](Decision-Log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m138**)

## Open

### m137 — [2026-12-05] Add a check on outgoing messages for canon claims made without reading the canon? (atu-method)
In this session, three times, I told you or a sibling what the canon or the engine says, from memory, and was wrong:
- clefts "not ruled";
- the R-REL instruction;
- "the length limit".
The same thing happened on 2026-12-02 (Mosiah 18:10). Standing default #7 already forbids it, but no gate reads messages, so only a reader catches it. Record: [lessons 2026-12-05](4-process/lessons.md).
**Recommendation:** Add a warning to the existing outgoing-message hook (the one that already enforces COUNTS-HEADLINE). It would fire on a message to you or a sibling that names a framework ID or says the canon does or does not rule something ("not ruled", "barred", "licensed", "the canon says"), when this turn has no Read or Grep of `1-method/framework.md`. The bypass is `<!-- canon-read: FW-ID -->`. Start it as a warning and make it blocking after a week if it is not noisy. **Why:** two lessons and four instances show that a stored rule does not change the behaviour, and a check at the moment of sending would have caught all four. **Cons:** it applies to every session; false alarms on quoted canon until the phrase list is calibrated (it must find the four recorded messages and pass four verified ones before it reports); it checks for a read, not for a correct reading. **And one rule for lessons.md:** a lesson that recurs after it was promoted to prose (a CLAUDE.md default) is promoted next time to a check, never to more prose. This lesson is the evidence: default #7 has been read every turn since 2026-08-09 and did not stop any of the four.

### m131 — [2026-12-04] 1 Ne 4:36: does a short verb pair inside a purpose / *lest* clause stay together, against m107? (readers-bofm)
Your 4:36 line keeps "lest they should pursue us and destroy us" on one line. Your m107 says two verbs that each carry an object split (Mosiah 18:16, 1 Ne 17:37), and the engine splits the same shape at Alma 26:25 "lest they overrun us / and destroy us" and Mosiah 2:4 "that they might rejoice / and be filled with love". Both can't hold. Report: readers-bofm's m122-whole-reach-2026-12-04.md; ledger M122_MEASURED_AFTER_INNER_SPLIT.
**Recommendation:** Treat 4:36 as a principle question and send it to atu-nlp-wiki to ground: inside a purpose or *lest* clause, a pair under one modal names one envisaged outcome, not two reported events. Meanwhile protect 4:36 as your line. **Why:** m107's anchors are reported events; a feared or intended outcome may be different, but one line is too little to make a rule. **Cons:** until the wiki answers, 4:36 and Alma 26:25 read differently on the site.

### m133 — [2026-12-04] 1 Ne 4:15: pin your break before "according to the law of Moses"? (readers-bofm)
Your reading: "…keep the commandments of the Lord / according to the law of Moses, / save they should have the law." The break is a licensed S-h (l.44; "of Moses" is its own dependent) and both lines pass §2.1, but nothing in the weights takes it, so the engine leaves it out (21-word line). Skousen also breaks there.
**Recommendation:** Record it as an S-h calibration anchor, not a pin, so the weights are tuned until they take it. **Why:** a pin fixes one verse; an anchor makes the rule produce it and others like it. **Cons:** the verse stays as published until the weights are retuned.

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.
