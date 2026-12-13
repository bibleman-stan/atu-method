# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m190**)

## Open

### m189: Should read-only BoFM work move off readers-bofm's queue?

**The ask.** Stan, 2026-12-13: *"is our 'who does what' optimized properly? … are there things that can be taken off its plate"*.

readers-bofm's queue is the long pole. On 2026-12-13 it held A1's builds, four reach reports, a gauge data pack, a state sweep, the double-baseline, provenance v2, the TF 1.1 gates, lever 2 (C5–C7), the "such as:" parse class and m186's hotspot detector. Lever 2 and "such as:" have sat queued all day. Much of that work changes nothing in readers-bofm's repo or on the site. It runs committed code and reports counts.

The queue sorts into three kinds:
- **(A) Changes:** code and data edits, identity chains, ship gates, re-baselines and deploy. Stan's OK is typed in readers-bofm's session. *Stays with readers-bofm in every option.*
- **(B) Read-only measurement on committed code:** reach reports, gauge packs, sweeps, determinism runs, the TF 1.1 leak and reader gates, and m186's detector, which reads outputs only. Precedent: on 2026-12-13 atu-method's tactical lens ran the engine in memory over all 13,208 verse-bands and wrote nothing to readers-bofm.
- **(C) Proposals that end as a data patch:** lever 2's parse adjudications. The trial and scoring produce a corrections file; readers-bofm only applies it through its `validate.py` gate.

**Options.**
- **(a) atu-method takes (B) and (C).** *(Recommended.)* It runs them from a `git archive` export of a named readers-bofm commit, in its own scratch. Results go only to the private reviews folder, and counts go to atu-method's records. Every report names the commit and flags, which readers-bofm's seed files now record. readers-bofm commits each measurement switch default-off before it is measured, then does only (A). This amends m186's "readers-bofm: build" to atu-method building the detector, read-only. The lanes of m51 hold: nothing is written to readers-bofm's repo except by readers-bofm.
- **(b) A new measurement session** (for example "bofm-measure") takes (B) and (C), and atu-method keeps supervising.
- **(c) Keep the present split.**

**Why (a).** atu-method already writes the specification for every one of these measurements, so running them removes a round trip each time. readers-bofm's queue then holds only what must change its repo. Lever 2 gets a worker. A new session, as in (b), adds a third party to every hand-off.

**Cons of (a).**
- atu-method would gate measurements it ran itself. The two-lens audits stay with independent subagents, and the decisive gates (identity chain, ship gate) stay with readers-bofm.
- Two engine runs at once compete for the machine.
- Measurement switches that today live as uncommitted patches must be committed first, a small new cost to readers-bofm.
- atu-method's CLAUDE.md identity line would need a sentence, and Stan checks that before it is written.

**Feasibility, checked by readers-bofm against `.gitignore` and `git ls-files` (2026-12-13).**

From a clean export, these run as they are: the live parse, the pins, overrides and holds, the edition flags, and `data/tf`. The v0 text rebuilds from the cache.

Four kinds of input are gitignored and so missing from an export:
- `data/parses/audit/`, which holds lever 2's candidate files;
- `6-stan-edits/`;
- the Parry and other `*_index.json` files, and `lds-scriptures.txt`;
- rebuildable caches.

Under (a), atu-method reads those by path from readers-bofm's working tree, read-only, and records their hashes in each report. Nothing is copied, and nothing goes to a public file. A1's measurement patches are uncommitted today and would need committing, default-off, first.

**Already off readers-bofm's plate, with no ruling needed.** "What needs deciding" lives in the m/a/w logs. "What is ruled but not yet live" is meant to live in `5-machinery/rulings-execution.json`, but that tracker has gaps: m1–m99 are unclassified and m154–m186 have no rows. Those gaps are why the question gets asked of readers-bofm. Closing them is atu-method's own work.
