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
  (next: **m86**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m60 — [2026-08-09] Build a shared template layer for the reader sites?
Recommended in the August web-design audit (records/audit-web-design.md:539: Jinja2 templates in atu_method/app, rendered per repo by a small build script); never ruled. No app/ package and no Jinja exist today. **Measured 2026-12-02** (index.html, non-blank lines; share = lines also found in the other file): GNT, LXX and Vulgate are 90–96% the same as each other, and Tanakh is 85% the same as them. BoFM shares only ~30% with any of them, and rev-reader 10–19%. Sizes are 3,155–5,126 lines, not five ~5,000-line files as this entry first said. index.html commits since 2026-08-09: BoFM 4, Tanakh 1, GNT 1, LXX 0, Vulgate 0; since 2026-05-01: Tanakh 16, BoFM 15, GNT 11, LXX 4, Vulgate 4. Stan (2026-12-02): *"it's really 'take a little time now to save a lot of time later,' no?"*
**Recommendation:** Yes, for the near-copy family; not for BoFM or rev-reader. Template GNT, LXX and Vulgate first (one base plus a per-corpus config), gated on rendering each live index.html unchanged; then fold in Tanakh. **Why:** across three files that are ~93% one file, a template is small work and stops silent drift (a fix landing in one copy only). The August "wrong abstraction" caution fits BoFM's 30%, not these. **Cons:** UI change is slow right now (2 commits across the four since August), so the time saved comes only when site work resumes; Tanakh's extra 15% may be corpus-specific and need per-corpus blocks.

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

### m73 — [2026-06-06] Morphology build gate: should a failing chapter block the write or only warn? (readers-gnt-morph)
FINDINGS-2026-06-06.md:74 (readers-gnt-morph): nothing runs validate_chapter automatically; wiring it into bulk_generate / sync_senselines is mechanical, the failure policy is the choice. Still unwired.
**Recommendation:** Block, with a dated per-chapter waiver list. **Why:** A warning in a bulk run goes unread; the health run already uses dated waivers (m21). **Cons:** A false positive stops a bulk build until it is waived.

### m74 — [2026-08-11] Give rev-reader a GitHub remote? (rev-reader)
rev-reader has 3 local commits and no remote (checked 2026-12-01); it is a two-verse proof of concept (rev-reader/CLAUDE.md:9), so a disk failure loses it.
**Recommendation:** Yes, a private remote. **Why:** It is the only reader with no off-machine copy, and a private repo costs nothing. **Cons:** One more repo for the health checks and CLAUDE.md upkeep.
