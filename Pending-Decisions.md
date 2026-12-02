# Pending Decisions — atu-method

Open decisions only — each one **Stan's to make**. Each carries the ask, the options,
a recommendation, why, and its cons (per
`memories/operational/feedback_always_recommend_in_options.md`). If this file has no
entries, nothing is waiting on you. Decisions already made are in
[`Decision-Log.md`](Decision-Log.md).

**Every decision has a permanent ID — `m1`, `m2`, `m3` …** (`m` for atu-**m**ethod;
`readers-bofm` uses `a`, so two repos never both have an "a1").
- **To close one, say so by ID:** *"close m11: new core"*.
- **When closed, it leaves this file** and is entered in the log under the same ID.
- **An entry already answered by a decision Stan has made is OVERTAKEN: Claude verifies that against the files, closes it, and logs it as overtaken — it is not left open with a "recommend close".** (Stan, readers-bofm 2026-11-30: *"if entries are overtaken, remove them"*; and here: *"if it is moot, it is moot"*.)
- **No decision hides** (Stan, 2026-12-01, for every repo: *"no decisions hide; everything is documented/metnioned in pending decisions until they're closed"*). **This file is the ONLY home of a question waiting on Stan.** **A proposal is a decision in draft** (Stan, 2026-12-01: *"proposals are really just decisions as well, right, so there should be no proposals floating out there w/o an entry in pending decisions; that ensures there's a single point of entry/exit on the human's decisions"*): every `4-process/proposal-*.md` names its ID on a `**Decision:**` line; the ID is entered here when the proposal is written and leaves for the Decision-Log when ruled. Any further question a proposal raises gets its own ID here in the same commit. **A theory question — grounding, what counts as evidence, how success is measured — is not queued here: it is ruled in atu-nlp-wiki (w-IDs), and this file carries only how atu-method implements and rolls it out (m51).** `5-machinery/scripts/health_ci.py` fails any proposal whose ID is in neither file. (`4-process/records/` holds superseded proposals as history and is out of scope.) Work already decided but waiting on an audit or measurement lives on the board, one item per gate. A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own. (Stan, 2026-12-01: *"do you think it's a good idea or bad one to hide things in proposals multiple places instead of keeping a pending decisions ONE place"*.)
- **IDs are unique across all of Stan's repos** (Stan, 2026-12-01: *"decisions should get permanent unique IDS (UID)"*): the letter names the repo and is registered once — **m** atu-method, **a** readers-bofm, **w** atu-nlp-wiki, **t** meta-wiki, **l** lyt-theme-fork, **u** turkish-tools — the registry is the decision-ID registry in meta-wiki's admin folder; a letter is taken only once listed there. The other readers (tanakh, gnt, gnt-morph, lxx, vulgate, rev-reader) keep no decision log of their own; their decisions are queued here as m-IDs. A new repo takes an unused letter there before its first ID. Cite across repos by the bare ID (m51, a41, w21). `5-machinery/scripts/health_ci.py` fails a reused ID or a stale next-ID counter.
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m89**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m66 — [2026-04-18] Where to publish a paper on the visual morphology method? (readers-gnt-morph)
Stan 2026-04-18 asked about "some SLA journal"; Claude suggested SBL, JOSS, TCL or a digital-humanities venue, METHOD.md first. No METHOD.md exists yet (readers-gnt-morph).
**Deferred** by Stan 2026-12-02 (*"m66 - defer that for a month"*): revisit on or after 2027-01-02.
**Recommendation:** A language-pedagogy journal for the method, with JOSS for the software. **Why:** Your own framing is language learning, and JOSS gives the code a citable record cheaply. **Cons:** Pedagogy journals expect learner data, which the project does not have yet.

### m71 — [2026-06-06] Add a non-colour channel for case and gender in the morphology reader? (readers-gnt-morph)
Accessibility finding (readers-gnt-morph/FINDINGS-2026-06-06.md:68): case and gender are encoded by colour alone; underline styles or glyph affixes would change the visual design. Still open.
**Recommendation:** Yes: one subtle underline style per case, colours unchanged. **Why:** Readers who cannot rely on colour lose the encoding entirely, and a teaching method needs to reach them. **Cons:** A busier page, and the visual vocabulary must document a second channel.

### m72 — [2026-06-06] How much to invest in the morphology gloss validator? (readers-gnt-morph)
FINDINGS-2026-06-06.md:71 (readers-gnt-morph): the ANTI_PATTERNS whitelist holds about 17 strings and the test set covers 1.9%; expanding it is open-ended.
**Recommendation:** Minimal: grow it only from gloss errors that readers or reviewers actually report. **Why:** Reader-facing work (accessibility, the deeper reviewer passes) buys more per hour. **Cons:** Systematic gloss errors stay hidden until someone notices one.

### m74 — [2026-08-11] Give rev-reader a GitHub remote? (rev-reader)
rev-reader has 3 local commits and no remote (checked 2026-12-01); it is a two-verse proof of concept (rev-reader/CLAUDE.md:9), so a disk failure loses it.
**Recommendation:** Yes, a private remote. **Why:** It is the only reader with no off-machine copy, and a private repo costs nothing. **Cons:** One more repo for the health checks and CLAUDE.md upkeep.

### m86 — [2026-12-02] If w37 (b) is ruled, how does the framework take the seam model in? (cross; waits on atu-nlp-wiki w37)
atu-nlp-wiki's seam model (`atu-nlp-wiki/wiki/seam.md`, cdaefc5; decision w37, open) makes grammar a ranked menu of seams with a short veto list, and puts motivations and size, not a licence, in charge of which seams are used. The map of every ratified rule is in `2-evidence/w37-seam-model-framework-map-2026-12-02.md`: what survives, what becomes a seam rank, a calibration or a counterforce, and five conflicts. This entry is the roll-out question only. The theory is w37's, and nothing changes before it is ruled.
**Recommendation:** On w37 (b), and only after readers-bofm's simulation sheet:
- rewrite §2 step 1 as the seam list: series members, asides, fronted frames and heavy-subject ends are licensed, not only clause boundaries;
- **keep §2.1 item 1 (grammar) a hard bar, not narrowed to function-word strandings.** These stay guards: restrictive relatives (a relative grammar cannot classify does not split and goes to v4, m41); first and required complements, verb chains included; a speech frame with its content (the performative rule); the bare-verb tail. They are joined by the bars readers-bofm's audit surfaced: adjective + complement; clefts; correlative pairs; postposed negators; line-final *save* / *except* / *than* / *as* / *if* / *lest*; inside a subject (m40); and the function-word vetoes;
- **keep §2.1 item 2 (backward containment) as a guard**, since the seam model does not place it;
- recast m46/m81's gate as the audit protocol for calibrating a sub-clausal seam per corpus, with classes 0 and 1 and the m84 candidate as its first calibrations;
- recast §2.2's registry as the D5 motivation's closed list;
- carry the punctuation bar into every seam detector (conflict 4).

*Revised 2026-12-02 on Stan's correction in readers-bofm:* "grammar and syntax should absolutely remain on the matrix and can't be broken; my fear is we were claiming breaks were ungrammatical, when in reality we were using a 'only split at obvious clauses' rule". *The fault was a narrow licence, not the guard. This overrides the wiki's answer to conflict 1 (2504cdf: complements and restrictive relatives as counterforces, not vetoes); the wiki has amended w37, seam.md's veto list and the matrix to match (atu-nlp-wiki 7e780de). Held open, not adopted: Chafe-1988 p.421, where 75% of oral readers broke a verb from its object when both were new. readers-bofm's simulation applies it (`readers-bofm/5-machinery/scripts/seam_sim.py`, `grammar_bar`). The wiki's other answers stand: S-e is only a stand-alone *behold* / *yea*; S-c detection is structural and survives a punctuation-stripped parse; backward containment is a reference veto with a tuned reach.*
**Why:** it widens where a line may break, which is what Stan diagnosed, and leaves every grammatical protection, referential containment and the punctuation bar as they are. **Cons:** each newly licensed seam type needs its calibration and audit per corpus. The edition's 2,001 lines over 25 words become defects at once.

### m87 — [2026-12-02] Under the span, is a clause seam still taken by default? (cross; follows w37, framework §2 step 3)
w37 item 5: "Under span … A seam is taken only on strong cues." Framework step 3: a licensed, guarded break "**is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it", and "when activation is in doubt, take the break — over-merge is the costlier error". Read across every seam, item 5 would merge short clause lines that are split today, which is the red line. seam.md says "the clause stays the first seam to use" but does not say which default applies. Conflict 2 in `2-evidence/w37-seam-model-framework-map-2026-12-02.md`.
**Recommendation:** Keep step 3's default for S-a clause seams: taken unless a ratified join-default or the read-aloud test joins. Apply "only on strong cues" to sub-clausal seams (S-b to S-g) under the span. **Why:** w37 is meant to add breaks inside over-long lines, not to remove clause breaks from short ones; this keeps the over-merge red line where it is. **Cons:** two defaults instead of one. A short clause line that reads as a tail still needs both tail signs to join, as today. *The wiki agrees and has rewritten w37 item 5 and seam.md § Size to match (2504cdf; Chafe-1994 p.66).*

### m88 — [2026-12-02] May the new counterforces (too short, balance, accessibility) join a seam that is taken today? (cross; follows w37, m27)
seam.md lists too short, balance and accessibility as reasons not to use a seam. Framework step 3: "**One tail sign never joins**"; m27: "a cue alone never joins". Letting balance or accessibility join a clause break that is taken today would be a new join ground that the framework forbids. Conflict 5 in `2-evidence/w37-seam-model-framework-map-2026-12-02.md`.
**Recommendation:** These counterforces only decide among seams that w37 newly opens (sub-clausal seams, or seams inside an over-span line): which to use, or whether to use one. They never join a seam step 3 takes today. **Why:** it keeps m27 and the both-tail-signs rule intact for every line the edition breaks now; the new forces work only on new breaks. **Cons:** an over-split short clause line that a balance argument would merge stays split; only the existing join-defaults and the two tail signs can join it. *The wiki's theory position (2504cdf): counterforces are reasons a seam goes unused, not cues that join, so m27 is not breached. Marschall's L7 antithesis join stays held open. In practice, though, an unused clause seam is a join of two lines that are split today, so the recommendation keeps them off clause seams either way.*
