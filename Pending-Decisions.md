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
  (next: **m54**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m53 — [2026-12-01] Refresh the readers-tanakh validator baseline?
readers-tanakh's pre-commit gate refuses every commit: four validators count more findings than its 2026-08-10 baseline — `validate_bare_construct_head` 69 → 361, `validate_line_final_tokens` 22 → 221, `validate_compound_preposition_object` 1 → 162, `validate_complement_integrity` 14 → 44. The same counts appear with today's changes stashed, so the drift predates them (loop-health has flagged the stale baseline since August). Blocked behind it: the UTF-8 stdout guard for 69 tanakh scripts and the repair of two files that did not compile (`measure_validator_fp_rate.py`, `atu_pipeline/checks_bound_nominals.py`).
**Recommendation:** refresh the baseline (as you did for GNT today), and put the four increases on the board for triage — they are findings to read, not noise to hide. **Cons:** until triaged, a real regression inside those +682 findings is invisible to the gate.


### m52 — [2026-12-01] Add three of your rulings to atu-method's CLAUDE.md?
Three rulings of yours from today live only in this repo's Decision-Log and memory, not in the file every session loads: the **lanes** (m51: the wiki rules theory, atu-method implements and keeps readers in sync), **concision** (`memories/operational/feedback_concise_cite_and_decide.md`: cite the artifact, give the decision), and **no decision hides** (this file's header). They reached this session through other sessions, so CLAUDE.md was not edited without your word. The wiki has the same question open as its w25.
**Recommendation:** yes — one line each in CLAUDE.md's Identity and standing defaults, about 600 bytes (file is 18,826 bytes today; m44 cut it from 21,403). **Cons:** always-loaded size grows with nothing displaced.

