# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m203**)

## Open

### m202 — The -ing clause check against the Early Modern English treebank failed: drop it, or redesign it?

**Ask.** Lever 2's C7 (your m129) checks whether an *-ing* clause describes a noun or adds a circumstance to its clause ("Ammon, being filled with the Spirit, therefore …"). It does so against PPCEME, a hand-parsed treebank of Early Modern English. It was built and run on 2026-12-11 and **failed** its gate (m115) on the New Testament set, 16 : 22. Your m115 says *"A class that fails the re-test is dropped, not re-tuned."* Your w298 (a) says C7 stays *"provisional and query-only ... with no Book of Mormon run until the question design is fixed"*, which reads as allowing a redesign. Whether a redesign is a new class or a re-tune is yours. (atu-method's records called this trial unstarted until today; corrected.)

**What a redesign would face.**
- **The manual is now on disk** (fetched 2026-12-15 at your request): Santorini's *Annotation manual for the Penn Parsed Corpora of Historical English* (2022–, CC BY-NC-SA 4.0), at `biblical-corpora/annotation-guidelines-for-ppche` (commit e1c25a0). It does not support the check:
  - It sets the labels **by position**: "Generally, a participial clause immediately following a subject is labeled RRC, except when it clearly describes an action that takes place simultaneously with that of the main verb" (syn-sub.html, "Reduced relative clause versus participial clause"). That is a test of simultaneous action, not of describing the noun versus adding a circumstance.
  - It says the two labels are not reliably kept apart: "Reduced relatives (RRC) headed by participles are not always easy to distinguish from participial clauses (IP-PPL) ... In searches for one category, it is wise to include the other" (syn-sub.html). Its "Known issues" page repeats this for searches.
  - The corpus release's trees do not follow this 2022 manual: after a subject, they have 915 IP-PPL to 332 RRC, where the manual's default is RRC. So they were annotated under older practice.
- In the Book of Mormon parse, 20 of 60 *-ing* clauses right after a subject are read as describing the noun. A UD reading favours "circumstance" for 13 of them, but no single rule decides the set.
- Several of those 13 (Alma 3:22, 14:29, 56:38) already break before and after the clause under your w320 (b), so the line effect of correcting the parse is small.

**Options.**
- **(a) Drop it under m115.** The parse labels stay as they are, the lines stay with w320 (b) and your gold, and nothing is spent.
- **(b) Redesign it as a new class under w298.** Redo the label crosswalk from the manual's own definitions, add a second witness (your gold or a wiki ruling) for the convention-set cases, then re-run the trial. Several hundred thousand tokens of agent work, for a few line changes at most.

**Recommendation: (a)** (moderate; the wiki concurs). The manual itself says its two labels are set by position and are hard to tell apart, so the treebank cannot witness this distinction. The parse is not the main line bottleneck, w320 (b) already lays out most of these, and your gold settles the rest.

### m196 — Do your typed reasons stay in the public commentary?

**Ask.** Under m195 the commentary's private tier carries your typed reasons (your answers on the challenges page and in sessions). When the public tier is built, do they appear there too? You left this for later (2026-12-14: "whether i retain my notes once it's public can be decided later"). Nothing is public yet, so nothing waits on it.

**Options.**
- **(a) Yes, verbatim,** dated and attributed.
- **(b) Paraphrased** into the criterion they state, without your wording.
- **(c) Not shown;** the public tier gives only the criteria and the decision.

**Recommendation:** none yet. Decide when the private tier has a few chapters and you can see what the reasons look like beside the criteria.

**Deferred by Stan** (typed in the atu-method session 2026-12-14: *"m196 - let's wait"*). It stays open until the public tier is built; nothing is public before then.

