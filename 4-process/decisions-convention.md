# How Pending-Decisions and the Decision-Log work

Moved out of `method-pending-decisions.md` on 2026-12-03 (Stan: *"your pending decisions has a ginormous intro that we both know; it gets in the way"*). The rules are unchanged; only their home moved.

- Open decisions only, each **Stan's to make**. Each carries the ask, the options, a recommendation, why, and its cons (`memories/operational/feedback_always_recommend_in_options.md`). Decisions already made are in `method-decision-log.md`.
- **Every decision has a permanent ID: `m1`, `m2`, `m3` …** (`m` for atu-**m**ethod).
  - To close one, Stan says so by ID: *"close m11: new core"*.
  - When closed, it leaves `method-pending-decisions.md` and is entered in the log under the same ID. Then `5-machinery/scripts/rulings_list.py` is run so `Rulings.md`, the master list across m, a and w, includes it.
- **An entry already answered by a decision Stan has made is OVERTAKEN.** Claude verifies that against the files, closes it, and logs it as overtaken; it is not left open with a "recommend close". (Stan, readers-bofm 2026-11-30: *"if entries are overtaken, remove them"*; and *"if it is moot, it is moot"*.)
- **No decision hides** (Stan, 2026-12-01: *"no decisions hide; everything is documented/metnioned in pending decisions until they're closed"*). `method-pending-decisions.md` is the ONLY home of a question waiting on Stan.
  - **A proposal is a decision in draft** (Stan, 2026-12-01: *"proposals are really just decisions as well … that ensures there's a single point of entry/exit on the human's decisions"*). Every `4-process/proposal-*.md` names its ID on a `**Decision:**` line. The ID is entered in Pending-Decisions when the proposal is written, and leaves for the Decision-Log when ruled. Any further question a proposal raises gets its own ID in the same commit. `5-machinery/scripts/health_ci.py` fails any proposal whose ID is in neither file. `4-process/records/` holds superseded proposals as history and is out of scope.
  - A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own.
- **A theory question is not queued in Pending-Decisions.** Grounding, what counts as evidence and how success is measured are ruled in atu-nlp-wiki (w-IDs). Pending-Decisions carries only how atu-method implements and rolls a ruling out (m51).
- **Work already decided but waiting on an audit or measurement lives on the board**, one item per gate.
- **IDs are unique across all of Stan's repos** (Stan, 2026-12-01: *"decisions should get permanent unique IDS (UID)"*).
  - The letter names the repo and is registered once, in meta-wiki's admin decision-ID registry; a letter is taken only once it is listed there.
  - The letters: **m** atu-method, **a** readers-bofm, **w** atu-nlp-wiki, **t** meta-wiki, **y** lyt-theme-fork, **u** turkish-tools. lyt-theme-fork held `l` briefly on 2026-12-01; `l` is retired, as it reads like `1`.
  - The other readers (tanakh, gnt, gnt-morph, lxx, vulgate, rev-reader) keep no decision log of their own; their decisions are queued as m-IDs.
  - A new repo takes an unused letter before its first ID.
  - Cite across repos by the bare ID (m51, a41, w21).
  - `health_ci.py` fails a reused ID or a stale next-ID counter.
- **IDs are never renumbered or reused.** A new decision takes the next unused number, kept as the `(next: **mN**)` counter in Pending-Decisions.

Converted to this convention 2026-11-30 per Stan's directives in readers-bofm: *"start creating an identifier per pending decision … so that we can close out decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section; this is a decisions document; the resolved should be in a log somewhere."*
