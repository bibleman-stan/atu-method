# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`Decision-Log.md`](Decision-Log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m163**)

## Open

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.

### m155 — [2026-12-11] FW-BASIS says only Established rules may be bars, yet w230, w259 and m37 (c) are ruled bars. Which gives way?
Audit 2026-12-11 (2-evidence/alignment-audit-2026-12-11.md, B9/C).
**Recommendation:** Amend FW-BASIS to say a bar needs either a grounded detector or a ruling of yours; the three ruled bars stand as bars by your ruling. **Why:** w65 aimed at no force without a basis, and your ruling is a basis; this removes the contradiction without dropping three bars you ruled. **Cons:** it loosens the discipline, since a ruling can now substitute for grounding.

### m156 — [2026-12-11] w75 (delegated) made backward containment a weight, against the exception you named in w46 and w37. Does your exception stand?
Audit 2026-12-11 (rulings w1-w140, F2). w117: a delegated ruling cannot amend yours. The engine runs it as a guard (SEAM_BC=1).
**Recommendation:** Your exception stands: backward containment stays a guard; {FW-GUARD-BC} reads "guard" only; w75's weight form is parked until designed. **Why:** w117 and the engine already agree. **Cons:** the weight form w75 wanted for tuning is unavailable meanwhile.

### m157 — [2026-12-11] w84 (delegated) lets "alike" and a coordinator weight choose the one-line layout, against your w7 and m27 (a cue alone never joins). Does w7 stand?
Audit 2026-12-11 (rulings w1-w140, F5). w133 already owes w84 and w91 re-grounding.
**Recommendation:** w7 stands: drop the one-line arm and the coordinator weight from framework D4 until the wiki re-grounds w84. **Why:** only the possessive part is built, so no published line moves. **Cons:** none for output; the series text is shorter meanwhile.

### m158 — [2026-12-11] For a doubtful case, m41 says keep the published line and w244 says leave the words together. Which governs? (Mosiah 18:2; every case in the v3/v4 queue.)
Audit 2026-12-11 (framework 339-450, F1). m87 "in doubt, take the break" is still listed in force.
**Recommendation:** w244 governs: amend m41 and mark m87 amended by w244. **Why:** w244 is later and FW-UNSURE already states it. **Cons:** the queued cases that now join change published lines, so they go through the gate like any ruling.

### m159 — [2026-12-11] Do your verse-reading rulings (w194, w195, w200, w202, w245 to w249, w252) count as hand-set breaks under w262?
Audit 2026-12-11 (rulings w141-w281, F4). w262: breaks you set before w254 are not protected; w250: a ruling deploys in full.
**Recommendation:** Those from before 2026-12-10 yield to ruled changes like any other line; those from 2026-12-10 on stand. Each verse where a ruling would change one is listed with before and after for your look before it moves. **Why:** it matches w262 and w250 together. **Cons:** a line you picked can move.

### m160 — [2026-12-11] Should the weak comma weight (w207, w226) apply to the 1830 printing's marks under the new base?
Audit 2026-12-11 (framework 339-450, F9). framework.md carries it as the wiki's analysis, no ruling; w207 was framed on editor commas.
**Recommendation:** Yes, at the same weak weight and no stronger, since w273 makes the 1830 marks the text's marks. Needs the parse on stripped text first (not built). **Why:** otherwise the marks have no weight at all. **Cons:** the 1830 commas are the typesetter's (seam_sim.py:3068), so their evidential value is lower than an editor's.

### m161 — [2026-12-11] How wide is w277 (the modern-scripture file out of the public repo)? 45 tracked *2020* files remain public and the site serves them until the swap (w278).
Audit 2026-12-11 (rulings w141-w281, F17). Removing the 2020 files now would break the live site.
**Recommendation:** Keep w277 to the modern-scripture file; remove the 2020-wording v4/v5 files from the public tree in the same commit as the 1830 swap (w278), history untouched. **Why:** it honors w277 without breaking the site. **Cons:** the 2020 wording stays public for the weeks until the swap.

### m162 — [2026-12-11] w205, w208 and w206 are delegated rulings with no audit mark, so w58 counts them unaudited and siblings should not build them. Mark or audit?
Audit 2026-12-11 (rulings w141-w281, F1). The wiki file admin/delegated-2026-12-10.md records an audit for w205 and w208; none found for w206.
**Recommendation:** Mark w205 and w208 "audited 2026-12-10" on the wiki's own record, and audit w206 now with the two-lens gate. **Why:** cheapest honest fix; w206 is the relative rule the build uses. **Cons:** if the audit fails, the relative lean has to be backed out.
