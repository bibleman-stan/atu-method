# BoFM release train — how ruled work reaches bomreader.com

Ruled as **m147** (Stan 2026-12-06: *"do everything right now to optimize short of bringing the second machine into the mix; we'll do that later if it looks like it's still a need"*). It replaces big-batch releases. **What stays the same:** the two-lens gate (over-merge + atomicity, with decoys, on text with the punctuation removed, m95), the over-merge red line, and the live-check after every publish.

## 1. One switch, one release

- Each switch is gated **against current main** and live-checked. It never waits for unlensed work.
- **Bundling (m207 (1)):** items already lensed whose verse sets do not overlap may ship in **one publish** under an attribution gate: every verse that moves belongs to exactly one item's list, each list lands exactly at its lensed lines, an unexplained mover stops the bundle, and a failing part drops alone. A bundle counts as one item against the cap. Why: a publish takes about 2 hours (readers-bofm f1abbe6), and serial ships each need a fresh dry run on the main the last one made. A ship that changes the input for everything after it (a regeneration) stays its own publish.
- **No more than 3 in flight** at once. "In flight" means built but not yet live-checked. A fourth item waits until one lands. The ledger records the queue under `release_train` (`in_flight`, `cap`), and `loop_health.py` warns when the cap is exceeded.
- A new item never joins a gate that has already started. It takes the next slot.
- A failed gate drops only that item. The others carry on.
- **Release order:** by reach, fewest changed verses first, so that the gates stay small.

## 1a. Build order (m207 (4))

- **Build order:** m152's Stan-flagged classes first, then owed classes by the verses they reach, largest first. Every owed class filed from 2026-12-18 carries `reach_verses` in the ledger; `cleared_vs_shipped.py` fails one that does not, and lists the owed classes largest first.
- **No mechanical pre-review screen.** A length or frame-count check would reject correct lines the canon allows past the bound (Hel 12:4 under m140). The lens decides.

## 2. No holds, no pins (m217)

- Outside Stan's frozen gold, the site shows what the rules produce. No verse keeps stored lines for any reason.
- **A verse Stan flags** becomes a test case, and the rule that misses it goes to the front of the build queue (m152's first half stands). If he wants a line fixed whatever the rules say, it goes into the gold.
- **A review judges the rule, not the verse:** ship it, fix it or drop it. A verse that comes out wrong is a miss to count, not a reason to hold it.
- Before 2026-12-19 this section set the terms for pins (m148, m152). It is in git history.

## 3. Two lanes in readers-bofm (same machine for now)

- **Lane A, the main readers-bofm session:** merges branches, runs the gates, publishes, and live-checks. It is the only lane that touches `main`, the published text, and pins.
- **Lane B, worktree agents spawned by Lane A** (`isolation: "worktree"`): each builds **one engine class on one branch**. Its spec comes from atu-method and states the canon basis (a verbatim quote), at least one **must-find** and one **must-not**, and the reach report expected. A Lane B agent never publishes, never edits the ledger or the decision logs, and never merges.
- Lane ownership follows engine areas, so two Lane B agents never work on the same rule family in `seam_sim.py` at once.
- **Second machine: deferred** by Stan. It is revisited only if the backlog is still growing after the train has run for a week.

## 4. Switch hygiene

- A switch that has shipped becomes the default. Its environment flag is **deleted** in the next release, not kept as a dead option.
- Every default-off switch has a classification in the ledger's `unshipped_switch_status`. A switch with no classification is a finding (`loop_health.py`).
- A switch read outside the engine (for example by `publish_edition.py`) must also count as on when its name is in edition-flags `retired`, not only in `flags`. Otherwise retiring it silently turns it off. W174's publish-step attach (m151 (3)) read only `flags`; readers-bofm caught it before retirement, 2026-12-07. Before retiring any switch, grep every script that reads edition-flags for its name. The publish after retirement must show v5 unchanged for that switch's verses.
- Measurement modes (for example `SEAM_REACH_MODE`) are tools, not switches. They are classified as TOOL and never ship.
- **Flag retirement is overdue** (45 shipped flags unretired on 2026-12-18). readers-bofm retires them in one byte-identical ship after the current bundle, before new switches, so dry runs stop carrying them.
- **A parse change regenerates its inputs in the same ship (m207 (2)).** Any ship that changes `data/parses/v0-cache` runs `regen_gate.py`; its regeneration movers must be the corrected verses. `cleared_vs_shipped.py` fails when the parse is newer than the last v4-assembled regeneration (LEVER2_INPUT_BREAKS_STALE: lever 2 records shipped for days without reaching input lines).

## 5. Stan's questions go out in one queue

- atu-nlp-wiki puts Stan's open rulings (w-rows waiting on him) in **one batched message**, in place of one per item. Each item carries the recommendation and the decisive anchor verse.
- atu-method batches its own open decisions the same way in `method-pending-decisions.md`.

## 6. Build speed

- **Order of the speed work (m214, 2026-12-18, on an audit of one verse taking about 4 hours):** pins, holds and gold apply after the engine (publish_edition.py: seam_sim l.397, apply_pins l.475), so a pin or unpin needs no engine run. (1) Engine-output reuse lands first, with the determinism rerun, and every real publish saves its engine output. (2) The v5 recheck is replaced (m215, after the §7.3 audit): each calibration's v5 assertion becomes a record checked against the new edition right after the engine, in seconds, on every publish; until that lands the full recheck stays. (3) The main run's calibrations against the old v5 are dropped if a probe shows the recheck supersedes them. (4) A post-engine-only publish never stops a running full publish. (5) The per-book path (m209 (b)) is retired. (6) The ship gates' scripts live in the repo. Parallel books comes after these and helps switch publishes only.
- **What speed is for (m209, Stan 2026-12-18):** the measure is the time from Stan's flag to the fix being live, because a fast fix keeps his line of insight going within the day. When ordering work, a change that shortens that time goes first.
- **A real publish reuses its dry run (m209):** when HEAD, the inputs and the engine are byte-identical to a dry run's, the real publish writes that dry run's kept output, after verifying its hash, instead of simulating again; the steps after the engine still run. Every real publish so far has equalled its keep, so recomputing doubles each ship's time for no new information.
- **Determinism is checked off the critical path (m209 (d)).** Reuse removes the one check that the engine gives the same answer twice (the W121 id-reuse fault is the kind it catches). So after a ship lands, and when the machine is free, readers-bofm reruns the latest main in full, unforced, compares it with the live v5, and commits `5-machinery/scripts/determinism-last.json` (`commit`, `date`, `result`: `equal` or what differs). One rerun covers every engine change since the last. `cleared_vs_shipped.py` fails a recorded mismatch and warns when engine code is more than a day newer than the last rerun. It never blocks a ship, so Stan's turnaround stays short.
- **Fast path for known reach (m209 (b)):** a change whose verses are known in advance (Stan's own lines, a pin) rebuilds only the books it touches, and changed_vs_head must equal exactly those verses. Switches still take the full run, because their reach is found by it.

- readers-bofm measures whether a release can rebuild only the books its change touches (`regen_to_dir.py` per book), in place of a full corpus build. The full build stays the gate's final step.
- **Publish runtime (2026-12-18):** about 2 hours, about 90 minutes of it seam_sim's simulation on one core of eight. Owed by readers-bofm, first after the current bundle: books simulated in parallel, gated byte-identical against the serial run (Open-Work PUBLISH_RUNTIME).
- **Machine load is counted in engine worker processes, not jobs (m207 (5)).** The old working cap, "at most 3 heavy dry publishes or engine runs at once", was only ever stated in chat, and it assumed one core per run. Across all sessions: **at most 4 engine processes doing work at once**, so 4 of the 8 cores stay free for Stan and the sessions. A parallel publish's parent counts toward memory but not toward the 4 while it only waits on its workers (amended 2026-12-18 on measurement: a chunk worker peaks at about 290 MB, the parent at about 1.19 GB, mostly stanza loaded by the calibrations), so a publish may run 4 workers when memory allows. **Each worker needs about 1.2 GB free** (a seam_sim process measured 1,164 MB on 2026-12-18, when 2.7 GB of 31.5 GB was free), so check free memory before starting and run fewer workers rather than swap. Splitting into even verse chunks rather than by book matters: Alma is roughly 30% of the verses and would set the floor of a by-book split.

## Review

At one week (2026-12-13), compare the backlog numbers below with `loop_health.py` and decide whether the second machine is needed. **Not held on that date;** found 2026-12-18 and ruled as **m208 (a)**: no second machine now; parallel books first. **Next review: 2026-12-25**, with publish wall time before and after parallel books and the owed backlog from `loop_health.py`. **Every dated review goes in `2-evidence/reviews-due.json`;** loop_health fails one whose date has passed with no record of being held (a date in prose fires nothing).

Baseline (loop_health, 2026-12-06): 99 owed ledger classes, 26 rulings ruled but not carried out, 23 switches never classified.

## Lens rules for relative clauses (atu-nlp-wiki w87 (b), w206)

Every gate packet that touches a relative states: at the end of its clause a describing relative leans to a break and an identifying one to a join, more weakly as the line grows; inside its clause an identifying or unclassed relative stays joined. Stan's own lines need no gate (m92).
