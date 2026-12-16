---
cssclasses:
  - wide
---

# The atu-method Maturation Loops

> **Renamed 2026-11-30 from "Improvement Loops" (Stan, decision m12).** *Improvement* implies monotonic accretion; the thesis matures by narrowing, retracting, and letting go. Several loops below are still reported broken — that is maturation, not improvement. Old links resolve through a stub at `4-process/improvement-loops.md`.

> **Plain-language version.** This document asks one question of six different feedback loops: *is it actually running?* A loop here means "we notice a problem → we fix the thing that caused it → the fix makes the next round better." As of 2026-11-30: the canon-amendment loop runs; the retraction loop has fired once after six months of capture; the file-back loop captures findings but nothing yet consumes them; the audit runs at every session start and partly on a weekly GitHub schedule; the theory loop was redrawn with this repo as the loop-closer; and the loop that would tell us whether real readers are helped has a capture point and nothing more. Each section below opens with a plain summary of what the loop is for, whether it works, and what breaks when it doesn't.

**Summary**: The feedback loops by which this program is supposed to get better at its own work — four internal to this repo, one (loop 5, Stan's framing) spanning wiki → spec → readers → wiki, and one (loop 6) that ought to exist and doesn't — and their actual, unequal states. **Status as of 2026-11-30.** Loop 1 (**canon amendment**) runs, evidenced in git, though its audit gate is self-declared on only 24% of canon-touching commits. Loop 2 (**retraction → promotion**) has **fired once** — *rhetorical-figure smuggling*, promoted as m27 — after six months of capture only. Loop 3 (**file-back**) runs as capture: findings land in `2-evidence/`, but none has yet been carried into a rule. Loop 4 (**audit**) is partial: a weekly GitHub run (m21) covers pointers, the reader sites, readers-bofm's validators and checker calibration, while `loop_health.py`'s own staleness checks still run only at session start. Loop 5 (**theory ↔ experiment**) was redrawn under m12, with atu-method as loop-closer. Loop 6 (**reader experience**) has a capture point and no return edge. The shape is **additive, not compounding** — closing one rule-class does not make the next cheaper — with one unmeasured channel (cross-corpus porting) that might. Whether any of this measurably improves output is **unmeasured** (see Gap).

**Sources**: [`framework.md`](../1-method/framework.md) §7.0–§7.9 (change discipline); [`retraction-log-protocol.md`](retraction-log-protocol.md) (3-recurrence threshold); [`../CLAUDE.md`](../CLAUDE.md) (8 standing defaults, audit tier, file-back); `git log` of this repo (108 commits) and of `readers-bofm` / `readers-gnt` / `readers-tanakh` retraction logs; the 2026-08-06 memory-loss incident recorded in [`../.archive/_WAKEUP-DIRECTIVE-2026-08-06.md`](../.archive/_WAKEUP-DIRECTIVE-2026-08-06.md). Form (per-loop frames, failure branches, explicit Gap-marking) is borrowed from the meta-wiki's `meta-wiki/wiki/compounding-artifact.md` and `meta-wiki/wiki/ops-improvement-loop.md`; the content is not.

**Last updated**: 2026-11-30

---

## Why this is not a wiki's virtuous cycle

The meta-wiki's loops run on *compiled sources*: raw documents are ingested, integrated, and linted against an immutable corpus. This repo's ground truth is different in kind — the canon is **normative and authored**. A rule is true here because it survived an adversarial gate and Stan promoted it, not because it compresses a source faithfully. So there is no ingest loop and no source-fidelity lint, and the analogous disciplines land differently: "lint against raw" becomes "audit against gate results," and "the human promotes into the schema" becomes §7.1 authority.

Loops 1–4 are described below because they exist, not to mirror the wiki's four. Their statuses are deliberately unequal, and three of the four are reported as broken or unproven. Loop 5 is different in kind: it spans the wiki, this repo, and the readers, and it is the only one with a plausible compounding channel.

## The whole picture at a glance

```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    W["Work — Stan ↔ Claude"] -->|"① friction"| P["proposal"]
    P -->|"② §7 gate<br/>declared on 24%"| C(("CANON<br/>1-method + memories"))
    C -->|"③ floor rises"| W
    W -->|"④ measure / consult"| EV["2-evidence/<br/>findings + observations"]
    W -.->|"retraction"| L["per-repo logs"]
    L -.->|"3× threshold<br/>fired once (m27)"| C
    EV -.->|"⑤ nothing carries a<br/>finding into a rule"| C
    C -->|"⑥ loop_health<br/>every session"| A["lint result"]
    A -.->|"hostile half<br/>run 2026-11-30"| C
    linkStyle 0,1,2,3,7 stroke:#26A69A,stroke-width:2px
    linkStyle 4,5,6,8 stroke:#E57373,stroke-width:2px
```

Colour key — **teal** runs; **red** is built and not turning. Edges ① ② ③ are the canon-amendment loop, the only one with a track record, though ② is self-declared on just 24% of canon-touching commits. ④ now runs: `2-evidence/` received its first file-backs on 2026-08-07. ⑤ is the break Stan identified — a measurement sitting in evidence never becomes a rule proposal, and nothing carries it. ⑥ runs mechanically at every session start, and in part weekly on GitHub (m21); the hostile half ran once, in the 2026-11-30 full audit. The retraction edge fired once (m27); one firing is not yet a track record, so it stays red.

```
                  ┌────────── ③ floor rises ↑ ──────────┐
                  ▼                                      │
   ┌──────────┐  ①   ┌──────────┐   ② §7 gate   ╔════════════════╗
   │   WORK   │─────▶│ proposal │──────────────▶║     CANON      ║
   │ Stan↔Cl. │      └──────────┘  audit+promote ╚════════════════╝
   └────┬─────┘                                    ▲    ▲     ▲
        ┊ retraction                               ┊    ┊     ┊
        ▼                                          ┊    ┊     ┊
   [per-repo logs] ┄ 3× threshold: FIRED ONCE ┄┄┄┄┄┘    ┊     ┊
   1 promotion (m27, 2026-11-30)                        ┊     ┊
                                                        ┊     ┊
   [2-evidence/]  ── ④ file-back RUNS (2 entries, 2026-08-07) ──┘     ┊
        ┊ ⑤ but nothing carries a finding into a rule proposal       ┊
   [loop_health] ── ⑥ mechanical lint every session ────────────────┘
                    hostile half run 2026-11-30
```

## Loop 1 — Canon amendment (RUNS, but the evidence is weaker than first claimed)

> **In plain terms.** When something goes wrong, we write a rule so it stops going wrong. Before a rule changes, a hostile review is supposed to try to knock it down. This loop does run — but the check that a review actually happened is self-reported in the commit message, and most canon-changing commits don't report one.


```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    F["friction<br/>(Stan flag · audit · corpus sweep)"] -->|"proposal §7.2"| G{"§7.3<br/>audit trigger?"}
    G -->|"yes → adversarial audit"| C(("canon"))
    G -->|"no → §7.4 skippable"| C
    C -->|"disciplined sessions"| F
    G -.->|"audit skipped on a<br/>triggered proposal"| X["protocol violation<br/>→ retraction"]
    X -.-> F
    linkStyle 0,1,2,3 stroke:#26A69A,stroke-width:2px
    linkStyle 4,5 stroke:#E57373,stroke-width:2px
```

```
   friction ──▶ proposal ──▶ §7.3 gate ──▶ CANON ──▶ better sessions ──┐
      ▲                          ┊ skipped                            │
      └──────────── retraction ◀─┘ (protocol violation)               │
      └───────────────────────────────────────────────────────────────┘
```

**Evidenced that it runs; NOT evidenced that its gate is honoured.** The original claim here — "12 of the last 60 commits carry a §7.5 declaration" — had no denominator, and a hostile audit on 2026-08-07 was right that it reads equally well as *48 commits skipping the gate*. Computed properly on 2026-08-07: of the last 60 commits, **50 touch canon paths** (`docs/`, `memories/`) and **12 of those 50 carry a declaration — 24%.**

So three quarters of canon-touching commits ship without the audit-status declaration §7.5 calls mandatory. That does not prove the audits were skipped — §7.5 is a self-report, so its absence proves only that the *report* is absent — but it does mean this loop's health cannot be read from `git log`, which was the whole point of requiring the declaration. The canon-amendment series itself is real and continuous through 2026-06 (`4413af1`, `5398066`, `93d67f5`, `86e1219`).

**Failure branch (real, not hypothetical).** Skipping audit on a triggered proposal is itself the defined protocol violation, and it has produced retractions — the Alma 34:7 PP-conj case shipped a rule, a regeneration, and +30 validator regressions before a Workflow audit caught that it contradicted the §2.2(ii) firewall it cited. That incident is why standing default #6 now demands a verbatim firewall quote.

## Loop 2 — Retraction → promotion (FIRED ONCE, 2026-11-30 — after six months of capture-only)

> **2026-11-30:** the loop's first promotion. Stan ruled the one sub-pattern at threshold — *rhetorical-figure smuggling*, three strikes — in a single prepared sitting (decision m16 (a) → m27), and it was promoted in a narrowed form: *no rhetorical or prosodic cue may LICENSE a break; such cues may only ACTIVATE a break grammar licenses.* What made it fire was not a new mechanism but the missing step this section describes below: the backlog was put in front of Stan as yes/no items with a recommendation each. Whether it keeps firing depends on that sitting recurring — nothing schedules it yet. The text below is the pre-2026-11-30 diagnosis, kept as the record.

> **In plain terms.** Every time we withdraw a claim, we log it. The rule says that when the *same kind* of mistake gets logged three times, it graduates into a permanent discipline so it can't happen a fourth time. The logging works. The graduating has never once happened — and as of 2026-08-07 we can name four mistake-types that already qualify and were never promoted.


```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    R["retraction<br/>(claim withdrawn)"] -->|"log entry"| L["per-repo<br/>retraction-log.md"]
    L -->|"3× same factor<br/>+ sub-pattern"| PR["PROMOTE<br/>→ memory + gate"]
    PR -->|"discipline inherited<br/>by siblings"| R
    L -.->|"observed: threshold<br/>never evaluated"| WB["worry-beads<br/>31 entries, 0 promotions"]
    WB -.->|"pattern recurs"| R
    linkStyle 0,1,2 stroke:#26A69A,stroke-width:2px
    linkStyle 3,4 stroke:#E57373,stroke-width:2px
```

```
   retraction ──▶ log entry ──▶ [3× same sub-pattern?] ──▶ PROMOTE ──▶ siblings inherit
                      ┊
                      ┊ threshold never evaluated
                      ▼
              WORRY-BEADS: 31 logged, 0 promoted, frozen 2026-05-17
```

**Evidenced failure — this is the sharpest finding in this document.** The mechanism is fully specified in [`retraction-log-protocol.md`](retraction-log-protocol.md): three retractions sharing a factor and sub-pattern promote into a memory file plus a rule-proposal gate. Measured 2026-08-06:

| Repo | Entries | `DISCIPLINE PROMOTED` blocks | Last commit to log |
|---|---|---|---|
| `readers-bofm` | 16 | 0 | 2026-05-17 |
| `readers-gnt` | 10 | 0 | 2026-05-17 |
| `readers-tanakh` | 5 | 0 | 2026-05-17 |
| `atu-method` (hub) | *no log exists* | — | — |
| `readers-lxx` / `readers-vulgate` / `readers-gnt-morph` / `rev-reader` | *no log exists* | — | — |

**Analysis.** Thirty-one retractions were captured and not one promotion was ever recorded, on a protocol whose entire purpose is bounding codification latency. The capture half works; the integration half has never executed. The threshold explicitly permits counting strikes *across* sibling repos (protocol §"Cross-corpus propagation"), which makes the absence more striking — pooled, 31 entries across three logs is a large sample for a 3-strike rule. Note the honest ambiguity: [[memories/feedback_three_anti_default_factors.md|feedback_three_anti_default_factors.md]] (2026-05-16) *is* a promotion-shaped artifact, but it predates the last log entries and no log block cites it, so it cannot be attributed to the threshold firing.

**Why it stalled — one hypothesis tested and REFUTED (2026-08-07).** A hostile audit proposed a second reading: perhaps the threshold is unreachable because the sub-pattern taxonomy is too fine-grained, so no three entries ever share both keys — in which case scheduling a cadence would fix nothing. That was worth testing, and the test says no. Grouping the logged entries by their own verbatim `Sub-pattern:` strings, and pooling across sibling repos exactly as the protocol permits ("The 3 strikes need not all come from one repo"):

| Sub-pattern (verbatim key) | distinct events | qualifies? |
|---|---|---|
| `rhetorical-figure smuggling` | **3** (2026-04-19 bofm, 04-23 bofm, 04-25 gnt) | yes |
| `new-rule reflex` | **3** (2026-05-14 gnt, 05-14 bofm, 05-15 bofm) | yes |
| `whole-framework supersession` | **1** (one canon rewrite, logged in 3 repos) | no |
| `"more elaboration assumed = more quality"` | **1** (one retraction, logged in 3 repos) | no |

*Superseded by the 2026-08-12 recount and by the deduplicating counter (`5-machinery/scripts/retraction_threshold.py`, m10): `rhetorical-figure smuggling` reaches 3 (promoted as m27); `new-rule reflex` counts 2, plus 1 more logged under the longer name `new-rule reflex over uniform-application`, which the counter does not merge. Whether those are one sub-pattern has not been ruled.*

**Two sub-patterns have crossed the three-strike threshold and not one promotion fired.** The taxonomy is not the bug — the threshold is reachable, was reached, and nobody evaluated it.

**Corrected 2026-08-07 (same day, before acting).** The first count here said *four*, from grepping sub-pattern strings and pooling across repos as the protocol permits. Extracting the actual `Sub-pattern:` fields showed two of those four were **one event logged three times**: all three `whole-framework supersession` entries share a date and title and cite the *same* atu-method commits (`f6e834a`, `82e20b8`), differing only in which repo's CLAUDE.md was trimmed.

**That exposes a defect in the protocol itself, which matters more than the count.** "The 3 strikes need not all come from one repo" was written for genuinely independent recurrences — the same mistake made again in another corpus. But a cascaded canon change is logged in every affected repo *by design*, so pooling counts log entries rather than distinct events and inflates a single mistake up to threefold. Unevaluated, the loop's first firing would have promoted two disciplines on the strength of one mistake each, and they would have looked well-evidenced. Proposed amendment and both surviving drafts: [`draft-promotions-2026-08-07.md`](records/draft-promotions-2026-08-07.md).

Nothing in the repo records a decision to stop; the logs simply stop on the day all three were last touched.

## Loop 3 — Consult → file-back (RUNS — capture only; nothing consumes what it files)

```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    Q["cross-corpus question"] -->|"default #5a: consult"| G["grep the sibling repos"]
    G --> A["answer"]
    A -->|"#5c: file back<br/>2-evidence/"| K(("durable<br/>synthesis"))
    K -->|"next session reads"| Q
    A -.->|"pre-2026-08-06 behaviour:<br/>answer dies in chat"| RD["re-derived by grep<br/>every time"]
    RD -.-> G
    linkStyle 0,1,2,3 stroke:#9E9E9E,stroke-width:2px
    linkStyle 4,5 stroke:#E57373,stroke-width:2px
```

```
   question ──▶ consult siblings ──▶ answer ──▶ 2-evidence/ ──▶ next session reads
                      ▲                  ┊
                      └── re-derive ◀────┘  (the open edge, before 2026-08-06)
```

**Designed, then run.** Standing default #5 has mandated the *consult* half since long before this session — but the answer had nowhere to land, so each one was re-derived by grep on the next question. Standing default #5(c), adopted in `b4915b3`, closes the edge by requiring the answer to be written in the same turn.

**Status updated 2026-08-07 — this loop now RUNS.** The destination moved from the originally-specified `docs/synthesis/` to [`../2-evidence/`](../2-evidence/) when the repo reorganized, and it received its first two entries the same day: [`finding-isaiah-cross-corpus-divergence.md`](../2-evidence/finding-isaiah-cross-corpus-divergence.md) and [`reader-observations.md`](../2-evidence/reader-observations.md), both of which would otherwise have stayed in conversation.

**What is still open is the same edge Loop 5 is missing:** a filed answer is durable, but nothing consumes it. Neither entry has produced a rule proposal. Capture works; integration does not.

## Loop 4 — Audit (PARTIAL — a weekly GitHub run covers pointers, sites, bofm validators and checker calibration; loop_health's own checks are still session-triggered)

> **In plain terms.** Something should check periodically that the machinery still works, *especially when nobody is using it*. We built the checker and wired it to run whenever a session starts. That is useful, but it is not what this loop needs: a session-start check can only fire when someone is already working, and the failure it exists to catch happens when nobody is.


```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    T["calendar trigger<br/>(weekly · >7 quiet days)"] -->|"mechanical lint"| M["broken pointers<br/>stale claims · index gaps"]
    T -->|"hostile audit"| H["defaults enacted?<br/>items stalled?"]
    M --> E["EDITS"]
    H --> E
    E -->|"machinery repaired"| T
    E -.->|"finding stays prose"| V["recurs<br/>(the 2026-08 incident)"]
    V -.-> T
    linkStyle 0,1,2,3,4 stroke:#9E9E9E,stroke-width:2px
    linkStyle 5,6 stroke:#E57373,stroke-width:2px
```

```
   calendar ──┬──▶ mechanical lint ──┐
              └──▶ hostile audit ────┴──▶ EDITS ──▶ machinery repaired
                                          ┊
                                          └─ finding left as prose ──▶ recurs
```

**Created because its absence had a cost.** This loop did not exist until 2026-08-06. Its evidence is the incident that prompted it: the user-home memory namespace — 57 files including [[memories/operational/_north_star.md|_north_star.md]], which [`../CLAUDE.md`](../CLAUDE.md) called "never optional" — was deleted and nobody noticed for roughly six weeks. Three separate signals were sitting in plain sight: dead mandatory-read paths in the constitution, a migration flagged "pending" in three places since 2026-06-28, and `5-machinery/scripts/check_broken_pointers.py` — a broken-pointer detector that already existed and that no cadence ever ran.

**The generalisable lesson, and the reason this loop is calendar-triggered rather than activity-triggered:** the tool was never the missing piece. Drift accumulates *fastest* when nothing is happening, so a trigger that depends on activity cannot fire during the exact window it is needed. First run of the retargeted checker (2026-08-06) found 0 broken anchors and 57 broken doc paths.

**The trigger contradicts the loop's own thesis — recorded 2026-08-07.** This loop argues that a trigger depending on activity cannot fire during the window it is needed. The implementation is a **SessionStart hook** (`loop_health.py --brief`, matcher `startup|resume|compact`), which fires *only* when something is happening. Verified against the proof case: **zero commits in July 2026** in `atu-method`, `readers-bofm`, `readers-gnt`, and `readers-tanakh`. A SessionStart trigger would have fired **zero times** across the six weeks the memory namespace sat deleted — the exact incident that motivated the loop.

So the honest status is *partially implemented*. What exists:

- **`5-machinery/scripts/loop_health.py`** — real, mechanical, and it works: on first run it found that **every** reader repo's validator baseline had gone stale against its own corpus (bofm 2026-05-29 vs 2026-08-06; gnt 2026-05-21 vs 2026-06-13; tanakh 2026-06-02 vs 2026-06-13), a cross-repo fact no single repo could see about itself.
- **A dormancy stamp** (added 2026-08-07). The checker records each run and reports the gap since the previous one, escalating past 7 and 30 days. This does not detect drift *during* silence — but it makes the silence **visible at the moment it ends**, which is the signal that was missing in June–July. The first session back would have said "63 days since the last check."

What is still missing: an **out-of-session scheduler** (Windows Task Scheduler or equivalent) that fires into silence and leaves its report where the next session reads it. Until that exists, this loop degrades from "periodic audit" to "audit at the end of a dormancy," which is better than nothing and is not what the loop claims.

**Second dormancy, 2026-08-13 → 2026-11-30 (108 days) — the prediction held, and a new failure class appeared.** The dormancy stamp worked exactly as designed: the first session back opened on *"108 days since the last loop-health run."* And the audit itself ran **zero** times in those 108 days, as this section predicted. Nothing new there. What *is* new: **the audit machinery depends on its environment, and when the environment broke, the checks went quiet instead of failing.** The laptop was freshly installed on 2026-08-16. Git disappeared from PATH, so every `_git()` call returned an empty string and `loop_health.py` printed `"never committed yet"`, `"last touched unknown"`, `"full audit never recorded"` — the first re-orientation relayed some of those as findings before the cause was found. Separately, `check_baselines()` had been printing **nothing at all** since the 2026-08-08 reorg moved `validators/` to `5-machinery/validators/`: a silent zero, read as "nothing to report." Both fixed 2026-11-30: an `environment` section now runs first and **FAILs** when git is missing, a `private/` junction is empty, or `atu_method` is not importable (both poles calibrated: normal run → ok; git stripped from PATH → FAIL), and baselines are looked for in both homes. **Lesson for this loop:** a checker that cannot run must say so; an empty answer from a dead probe is indistinguishable from a clean bill of health. Status at that point unchanged — still *partially implemented*; the scheduler arrived later the same day (below).

**Update 2026-11-30 (m21) — a scheduler now exists, and it covers only part of this loop.** `.github/workflows/health.yml` runs `health_ci.py` weekly, on every push to atu-method and on demand, and emails Stan on any failure not already waived: pointer integrity across the hub and the reader orientation files, the five reader sites, readers-bofm's validators against their baseline, the calibration of every registered checker, and every guard's self-test. It does **not** run `loop_health.py`, which reads machine-local state (the `private/` junctions, the installed hooks, the dormancy stamp) and stays session-triggered through the restored SessionStart hook (m18). So the dormancy, retraction-log, baseline-age, yardstick-age and audit-due checks still have no out-of-session trigger.


**Audit 2026-12-05 (Stan: *"You seem to have been making some errors; is there a need for you to do a lint or audit"*).**
- **The mechanical lint is healthy:** 0 broken anchors; 55 broken doc paths (baseline 61); every memory indexed both ways. Two stale counts: advisory rose 81 → 211 (reader-repo script names), and the 3 execution rows owed for rulings are now 0 (m132, m134 added).
- **The errors Stan saw are a class no part of this loop can see:** claims about the canon or a sibling's code, stated in messages from memory. That includes clefts "not ruled", the R-REL instruction and "the length limit" (lessons 2026-12-05). Every check here reads files; none reads what the session says. The class now has four instances across two lessons, and each was caught by a reader, never by a gate.
- **Accepted:** recorded as lessons, retraction-log entries and Pending-Decisions m137, the proposal for a message check.
- **Not done:** building that check. It is a hook, which needs Stan's ruling first, and its blast radius is every session.

## Loop 5 — Theory ↔ experiment (REDRAWN 2026-11-30, decision m12 — atu-method is the loop-closer; edges b and f fire routinely since 2026-12-02; d runs on the w37 simulation, c (deploy) gated by w37)

> **The current design (Stan ratified m12, 2026-11-30).** The theory wiki (`atu-nlp-wiki`) is **write-protected from the field**: it improves only from its own `raw/` sources and synthesis grounded in them. **atu-method is the loop-closer** — the one layer with read access to both the theory and the measurements — and so carrying a measurement into a rule change is *this repo's* job. The old findings→theory edge is gone; a finding reaches the theory only by graduating into `raw/`, and only through Stan.
>
> ```mermaid
> %%{init: {"flowchart": {"useMaxWidth": true}} }%%
> flowchart LR
>     SCH["SCHOLARSHIP<br/>atu-nlp-wiki raw/"] -->|"a. synthesise"| T["THEORY<br/>atu-nlp-wiki pages<br/>(field-write-protected)"]
>     T -->|"b. READ-ONLY by atu-method<br/>adjudicated locally"| S(("CANON<br/>atu-method<br/>framework + rules"))
>     S -->|"c. deploy"| E["EDITION<br/>reader repos"]
>     E -->|"d. measure"| F["FINDINGS<br/>2-evidence/ (pinned, m20)"]
>     F -->|"f. loop-closer: a finding<br/>becomes a rule proposal / case (m22)"| S
>     F -.->|"g. graduation to raw/<br/>Stan-gated, publication bar"| SCH
>     linkStyle 0,1,2,3,4 stroke:#26A69A,stroke-width:2px
>     linkStyle 5 stroke:#9E9E9E,stroke-width:2px
> ```
>
> - **Edge f is atu-method's job.** A pinned finding in `2-evidence/` becomes a rule proposal (Loop 1) or a replayable case (m22). Before m12 this edge had no owner — *"nothing carries a finding into a rule"*.
> - **Edge g is the only way into the theory:** a finding that has matured to publication rigor — measured against an external standard, provenance-pinned and reproducible, scope-adequate, disconfirming results admissible on equal footing — is admitted to `raw/` as an immutable source. Stan gates it. *"A high bar with an empty shelf beats a low bar with a leak."* F-001 does not meet it today (`status: pilot`, one chapter).
> - **Re-adjudication obligation.** A shift in the thesis lens stales every adjudication made under the old lens. The wiki's version sweeps its Confirms/Collides; **ours is the rule-set audit.** **It is due now:** m14 (b) (2026-11-30) moved the criterion from "the bidirectional test is the sole arbiter" to "grammar licenses, the test guards, a read-aloud test activates". Rules derived under the old lens are owed a re-audit — that is part of the m14 §2 amendment's §7.3 audit, and every m22 case carries the criterion it was ruled under.
> - **F-001 received:** [[2-evidence/finding-F-001-marschall-1ne3.md|finding-F-001-marschall-1ne3.md]] (pointer + pin; the measurement itself lives in `readers-bofm/2-evidence/research-marschall-1ne3.md`).
>
> *The text below is the pre-m12 account, kept as the record.*

## Loop 5 (pre-2026-11-30 account) — Theory ↔ experiment (ONE CYCLE COMPLETED 2026-08-07)

> **In plain terms.** Scholarship gives us an idea of how text should break; we build that into the tool; the tool runs on real scripture; the results should then change the scholarship-side understanding. Every step ran except the last one — until 2026-08-07, when a measurement from the reader was written back into the wiki as a permanent record for the first time.


Stan's framing, 2026-08-06: *"synthesis of scholarly theory/my thesis → experimentation in readers → revised synthesis of scholarly theory/my thesis → additional experimentation."* The four loops above are all internal to this repo. This one spans the organs, and it is the loop the program actually exists to run.

```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    SCH["SCHOLARSHIP<br/>atu-nlp-wiki raw/"] -->|"a. synthesise"| T["THEORY<br/>wiki pages<br/>+ our thesis"]
    T -->|"b. operationalise"| S(("CANON<br/>atu-method<br/>framework + rules"))
    S -->|"c. deploy"| E["EDITION<br/>reader repos<br/>on real text"]
    E -->|"d. measure"| F["FINDINGS<br/>2-evidence/ · findings/"]
    F -->|"e. revises belief<br/>ONE cycle, F-001"| T
    F -.->|"f. revises the rules<br/>NO CHANNEL"| S
    T -.->|"never audited<br/>against its sources"| SCH
    linkStyle 0,1,2,3,4 stroke:#26A69A,stroke-width:2px
    linkStyle 5,6 stroke:#E57373,stroke-width:2px
```

```
   SCHOLARSHIP ──a──▶ THEORY ──b──▶ CANON ──c──▶ EDITION ──d──▶ FINDINGS
        ▲               ▲            ▲                              │  │
        │               └──── e. revises belief (fired once) ───────┘  │
        │               ✗ never audited      ✗ f. revises the rules ───┘
        └─────────────────  against its sources    (NO CHANNEL)
```

**Findings are a node, not an arrow — that is the correction.** Drawn as an arrow label, the diagram could not show that a finding has *two* destinations and that only one of them is wired. Edge **e** changes what we believe; edge **f** changes what the tool does. Edge **f** is the one that would alter the edition, and it does not exist: a measurement sitting in `2-evidence/` does not become a canon proposal, and nothing carries it. It is the seam between this loop and Loop 1, which begins at "friction" — with nothing connecting the two.

The dashed edge back to SCHOLARSHIP is the second break, identified by Stan 2026-08-07: the theory has never been audited against the sources the wiki was built from. Both breaks are upstream of every rule we have.

**The forward arc is evidenced.** Theory becomes specification becomes deployed edition: [[1-method/framework.md#§2.1 The bidirectional test (the guard)|framework.md §2.1]]'s bidirectional test is operationalised as per-corpus binding rules and runs live on three reader sites ([[2-evidence/deployment-status.md|deployment-status.md]]).

**The return arc runs too — but it discharges into the wrong reservoir.** Two real instances:

- **The parser-training experiment.** A parser trained on PCEEC letters lost a blind two-adjudicator gate to off-the-shelf Stanza 21–6. That is a genuine experimental result that revised program belief — and it was recorded as a CLOSED ROUTE in [[memories/operational/_north_star.md|_north_star.md]], an operational instruction not to retry, rather than as a theoretical finding about register transfer in low-resource historical parsing (which is what it actually is, and is publishable).
- **The "mostly correct" tempering.** Measurement against a 33-verse stratified gold yardstick returned F1 ≈ 0.67 and split the error by genre. Same pattern: it landed as a corrected operational framing, not as a revised claim about where the ATU criterion is hard to mechanise.

**Why this matters more than it looks.** A settled-decision register answers "what must I not redo"; it cannot answer "what do we now believe." Those experiments produced findings about *the theory*, and the theory had no page to receive them, so the revision half stayed tacit — recoverable only by reading operational prose and inferring backwards.

**Correction (2026-08-07): "the wiki exists, so the return edge has a destination" was wrong, and unchecked.** `atu-nlp-wiki`'s constitution declares a **"Self-contained universe — the wiki's entire content derives from the sources in its own `raw/` folder,"** and forbids asserting anything not traceable to an ingested source. Experimental results from the readers are not `raw/` sources. So the return edge was not merely unrun: **as designed it could not run**, because the receiving vault's own schema would have rejected the delivery. The destination existed; the doorway did not.

**First completed cycle — `findings/F-001-marschall-1ne3.md`.** That vault carried a pilot `findings/` class, whose first entry was the readers-bofm Marschall measurement of deployed 1 Nephi 3 (72 ATU lines against 89 côla; 28% over the 25-syllable standard ceiling; 10% breaking the 35-syllable Law), admitted frozen with provenance pinned to `readers-bofm @ d740af1`.

> **⚠ Corrected 2026-08-08.** `findings/` **no longer exists** in that vault — verified this turn (`ls -d findings` → gone), and `admin/maturation-loops.md` now exists (6,493 bytes, Aug 8 11:25). The wiki session retired the `findings/` class rather than making it permanent, which is the D1 design in [[method-pending-decisions.md]] being executed on their side. **The measurement F-001 therefore has no home until this repo receives it into `2-evidence/`** — that is our half of D1 and it has not been done. This paragraph asserted a live state of another workspace and went stale within hours; it is corrected rather than rewritten so the staleness is visible.

So **experiment → theory-side record has now happened once.** The loop is no longer purely aspirational.

**The open edge is still open.** Results continue to discharge into [[memories/operational/_north_star.md|_north_star.md]] as *settled decisions* — operational instructions not to retry — rather than as *revised theory*, and nothing yet routes a finding onward into the wiki's actual claims. One frozen record is a delivery, not yet a revision.

**Gap:** unlike loops 1–4, this one plausibly compounds (a revised theory improves every future rule, not just the one it came from), but nothing measures that, and see the cross-corpus caution below before believing it.

## Loop 6 — Reader experience (MISSING — nothing measures whether the product works)

> **In plain terms.** The whole point is that a real person — an ESL reader, a child, someone new to scripture — can take in one line at a time. Nothing we measure tells us whether that happens. Every loop above compares the method to scholarship or to Stan's own hand-segmentation. None of them asks the reader anything.

```mermaid
%%{init: {"flowchart": {"useMaxWidth": true}} }%%
flowchart LR
    R["reader meets a line"] -->|"comprehension signal"| S["recorded?"]
    S -->|"NO CHANNEL EXISTS"| X["signal lost"]
    S -.->|"would inform"| C(("segmentation<br/>decisions"))
    C -.-> R
    linkStyle 0,1,2 stroke:#E57373,stroke-width:2px
    linkStyle 3 stroke:#9E9E9E,stroke-width:1.5px,stroke-dasharray:4
```

```
   reader ──▶ comprehension signal ──▶ [no channel] ──▶ lost
                                            ┊
        segmentation decisions ◀┄┄┄┄┄┄┄┄┄┄┄┄┘  (would inform, doesn't)
```

**The gold yardstick is a fidelity instrument, not a comprehension one.** It measures method-against-Stan's-gold. Both sides of that comparison are authored by the same judgment, so it can tell us whether the method is *consistent* and can never tell us whether a line *lands*.

**The live signal is real, unrecorded, and n=1.** Stan, 2026-08: *"reading through AICTP sections that are very long feels WRONG and… the cognitive experience is not lining up w/these longer breaks."* That is a comprehension observation about the deployed product, and there is nowhere for it to go.

**And there is now a convergence worth recording.** Stan independently flagged **1 Nephi 3:4** as obviously needing a break at each predication. The Marschall instrument independently flags **the same verse** as one of the chapter's seven L2 violations, at 42 syllables against a 35-syllable Law *(corrected 2026-11-30 from "the chapter's worst": 3:20 and 3:24 are longer, 3:7 ties)*. Two instruments that could not have influenced one another selected the same line. That is the convergence argument this program accepts elsewhere, and it was nearly lost to conversation; it survives only because it is now in `F-001`.

**Status update 2026-08-07 — capture edge OPENED.** [`../2-evidence/reader-observations.md`](../2-evidence/reader-observations.md) now exists and holds the first two entries, both Stan's: long AICTP passages reading as wrong, and 1 Ne 3:4 wanting a break at each predication. Four instruments that do not read — Skousen, cross-corpus words-per-line, Marschall's bands, our own Hebrew Isaiah — agree in direction with the one that does. The **return edge is still open**: nothing converts a cluster of observations into a rule proposal, and nothing measures whether a change improved the reading. That is the same shape Loop 5 was in before its first cycle.

**Why it still counts as the loop whose absence costs most.** The substrate loop (Gap 3 below) governs how good the parse *can* be; this one governs whether the product is doing its job. Building it need not be elaborate. The capture point now exists (`reader-observations.md`, above); what is missing is the return edge — something that turns a cluster of observations into a rule proposal and measures whether the change helped.

## The shape — additive, with one unmeasured channel

**Analysis.** This is closer to the meta-wiki's *ops* loop than its *wiki* loop: closing one error-class does not make the next cheaper, so reliability accrues without accelerating. Calling it a "compounding artifact" would be the wrong shape.

One channel might genuinely compound, and it is named here precisely so it is not mistaken for a claim: **cross-corpus porting**. Hebrew binding rules B1–B14 have Greek analogues (ὅτι↔ki/B11, ὅς↔ʾăšer/B3), so a rule earned on one corpus may reduce the cost of the corresponding rule on the next — that is interest on interest, if it holds. But the discipline in [[memories/feedback_cross_corpus_convergence.md|feedback_cross_corpus_convergence.md]] explicitly forbids assuming it ("earn the convergence — re-derive each ported rule independently"), and nobody has measured whether porting is cheaper than deriving. Unmeasured.

## What this document does NOT claim (the Gap)

**Gap 1 — no instrument for "does this improve output."** *Partly closed for BoFM 2026-12-04:* `5-machinery/scripts/witness_trend.py` (calibrated in-script) scores every published commit's line breaks against Skousen's lineation — F1 0.587 (11-30) → 0.722 (w37 ship, 12-03) → 0.745 (increment 26, 12-04). It measures the product against a witness, not gold, and still not the loops one by one; see [[2-evidence/self-audit-2026-12-04.md|self-audit-2026-12-04.md]]. No metric here connects loop activity to segmentation quality. The one real yardstick that exists (`bofm-atu-gold-yardstick.json`, 33 stratified verses, F1 ≈ 0.67 at 2026-05-28) measures the *product*, not the loops, and has not been re-run since. Nothing in this repo would currently detect a loop that ran faithfully and produced no improvement.

**Gap 2 — the track records are thin.** As of 2026-11-30: loop 2 has fired once (m27) after six months of capture; loop 3 has filed findings since August, and the edge that would turn one into a rule (Loop 5 edge f) got an owner only on 2026-11-30 (m12); loop 4's weekly GitHub run is days old. Only loop 1 has evidence of turning, and even there the evidence is *procedural* (audit declarations present in commits), not *outcome* evidence.

**Gap 3 — two loops are missing, not "maybe one."** The original text hedged that a substrate loop "may be the most important missing loop." That undersold it twice over.

There is **no substrate loop**: nothing systematically improves parse quality, which [`substrate.md`](../3-implementation/substrate.md) argues is *the* ceiling on output. UD corrections happen in waves when somebody runs one, not as a cycle with a trigger and a measure.

> **Corrected 2026-08-08 — "no measure" was wrong.** [[2-evidence/finding-substrate-loop-diagnosis.md|finding-substrate-loop-diagnosis.md]] establishes that the measure **exists**: `readers-bofm`'s Isaiah gold oracle (built 2026-05-27) projects BHSA-anchored gold onto 395 BoFM verses and produced a hard number — fabric-vs-gold **F1 0.561**, recall .448, **503 over-merges against 136 splits**, replicated on Malachi at 0.591. What is missing is the **filter**: Stan's GIGO correction demoted the oracle to candidate-generator and required every candidate to pass the *English* bidirectional test before becoming a boundary, and that filter was never built. So the diagnosis stands but the cause does not: the loop is not un-instrumented, it is stalled on one unbuilt component — which is a far cheaper thing to fix. *This correction is itself an instance of the defect: the finding sat in `2-evidence/` contradicting this paragraph for hours, because the author of both agreed with the newer one. See [[4-process/records/compounding-vs-additive.md|compounding-vs-additive.md]] §3c.*

And there is **no reader loop** — now written up as loop 6 above, because a missing loop governing whether the product serves its users deserves a named status rather than a line in a gap list. Between the two: the substrate loop bounds how good this *can* get; the reader loop tells us whether any of it *matters*. Neither exists.

## How this document stays true

**Every audit revises this file** (Stan, 2026-08-07). An audit that finds a loop weaker, stronger, or differently-shaped than recorded here, and leaves this file unchanged, has produced a private observation rather than a correction — and the next reader inherits the stale status. Statuses move in both directions: on 2026-08-07 Loop 5 was upgraded after completing its first cycle while Loops 1 and 4 were downgraded on the same pass.

The mechanical trigger for the next audit is a **move count**, not a calendar: `loop_health.py` reports the audit due after 20 commits across the tracked repos or 7 days, whichever comes first, and the audit records its own mark. That choice is deliberate — a scheduler firing into genuine dormancy produces reports nobody reads until someone returns, at which point the dormancy check surfaces the gap anyway. It buys an earlier timestamp, not earlier action. *(2026-11-30: m21 added a weekly GitHub run alongside the move count. It emails Stan on a new failure, which answers "reports nobody reads" for the checks it covers; see Loop 4.)*

## History

- [2026-12-16] Audit (`atu-audit-tier`), overdue by move count (159 moves in a day), on Stan's question "confirm whether there's any other work YOU should be doing". **No loop status changed.**
  **Mechanical:** 0 broken anchors, 55 broken doc paths, 4 broken wikilinks (the known archival "drift" links), 175 files scanned.
  **The finding: the engine-defect ledger and the rulings-execution file rot silently.** Nothing reconciled an "owed" entry against what readers-bofm had since built. On 2026-12-15 atu-method told Stan that a lever 2 trial was unstarted (it had run and failed on 12-11) and that parse classes were owed (six were already fixed). A receipts-backed reconciliation the same day (four agents) found:
  - of 228 owed ledger classes, 92 done or superseded, plus 11 already closed but never moved;
  - of 48 rulings listed as not carried out, 20 done;
  - 11 switches never classified;
  - one Stan decision never filed (m203);
  - two blind spots in cleared_vs_shipped.py (a figure-valued flag; publish-step flags).
  **Converted to edits:** the reconciliation itself (8cd933e, 674eea2, 8043a37, 157cb70), and a standing step in the audit skill. Each full audit now samples 10 random owed ledger classes and 5 owed rulings against the repos, and a stale rate over 20% triggers a full reconciliation.
  **Standing defaults:** #7 broken twice in one day (both stale-ledger claims relayed without checking the repo); the new sample step is the check.

- [2026-12-14] Audit (`atu-audit-tier`), on Stan's question ("when was the last time you did any sort of lints or audits"), overdue by move count (708 moves in 4 days). **No loop status changed.**
  **Mechanical:** 0 broken anchors, 55 broken doc paths and 4 broken wikilinks (unchanged; the 4 are the known links to a missing "drift" page in archival records), 310 advisory (235 at the last audit), memory indexes complete, CLAUDE.md 20,164 bytes. health_ci ran before every commit of the day and passed.
  **Found and fixed:** seven rulings (m191-m195, m197, m198) had no execution row, so loop_health failed; rows added. This session's error classes, each now with a check rather than a note: (1) "the engine does X" read off v5-pregold on a held or pinned verse (the wiki's 1 Ne 1:19; my w319 count): `gold_challenges.protected_refs` drops protected verses from every engine comparison, calibrated; the measurement-lane skill says v5-pregold is not the raw engine. (2) A verse awaiting Stan's blind retest shown on his pages (1 Ne 1:1, 1:18): `retest_pending` and `withhold` in gold_snapshot, used by all four builders, calibrated. (3) A switch's reach measured on seam_sim alone, missing post-hold steps (Alma 10:17 through w218): the reach of record is now a dry-run publish diff (measurement-lane rule and skill). (4) "Past the bound" judged from words (2 Ne 4:10): the skill states the 35-syllable bound. (5) m137's one-week warning ended unreviewed: reviewed (not noisy) and put to Stan as m199.
  **Open:** dated promises inside rulings ("a week", "until …") have no check that fires when the date passes, which is how m137 slipped; a board item asks for one in rulings_execution. The 2026-12-12 rename of the decision files left readers-tanakh, -gnt, -lxx and -vulgate's CLAUDE.md pointing at the old names; editing those needs Stan's OK. readers-tanakh's retraction log has no promotion and is 125 days untouched; rulings m1-m99 are still unclassified.

- [2026-12-10] Audit (`atu-audit-tier`), long overdue by move count. **No loop status changed.**
  **Mechanical:** 0 broken anchors, 55 broken doc paths and 4 broken wikilinks (all unchanged; the 4 are the known inline-code false positives), 235 advisory (211 at the last audit), 0 broken reader pointers, memory indexes complete, CLAUDE.md 20,022 bytes.
  **Found and fixed:** the gate packets for secs. 57–59 showed the edition's punctuation, against m95; re-run stripped with the same verdicts (sec. 60), and the rule is now in the release train. A check that depends on the packet builder remembering a ruling is not a check.
  **The recall-claim class recurred** (a cause inferred from a short note, withdrawn; a book-wide reach shown to Stan without saying it crossed w87 (b)). Still no mechanical guard (m137).
  **Open:** the readers-bofm validator baseline predates its corpus (loop_health FAIL; theirs to refresh); readers-tanakh's retraction log has no promotion and is 121 days untouched; rulings m1–m99 are still unclassified.

- [2026-12-04] **Self-audit at Stan's request** (*"determine whether our rules set, approach, and output are getting more cohesive, consistent, and in line with our stated objectives"*), recorded in [[2-evidence/self-audit-2026-12-04.md|self-audit-2026-12-04.md]]. **Gap 1 partly closed** (witness_trend.py, above). **Loop 1 reshaped:** amendment runs fast and is better grounded (source citations 1 → 79 in four days) but is additive in text: framework.md 45.7K → 140K bytes, holds and deferrals 8 → 41, one passage ever retired, so a consolidation pass is owed after W102. **Loop 5 shows diminishing return:** one Stan decision (the w37 ship) moved F1 +0.125; twenty-six increments since moved +0.023. Refused: no status upgrade, because recall (0.69) is unexplained, and nothing yet splits it into canon departures and over-merges. Loop 4 finding converted to an edit: four closed defect classes were still counted open (57 → 53, `defect_classes_closed`). Not a full atu-audit-tier run: the retraction-log and memory-index checks were not run; `.loop-audit-last-full` not touched.
- [2026-12-03] Full audit (`atu-audit-tier`), due after 117 moves (atu-method 61, readers-bofm 56), at Stan's request to audit both repos' entry points (*"is there any sort of audit/lint needed for your claude.md's or other components that make the proverbial car drive down the freeway"*). **No loop status changed.**
  **Mechanical:** 0 broken anchors, 55 broken doc paths, 4 broken wikilinks, unchanged. The 4 wikilinks are a checker miscalibration, not rot: a wikilink to *drift* is quoted inside inline code in `4-process/records/compounding-vs-additive.md:80`, and the checker does not skip code spans (writing this entry tripped it again, the same way). Converted: a board card (skip inline code, with a must-find/must-not calibration assert). One memory-index link fixed in `memories/_index.md` (the *grammar-constrains-not-determines* slug now names its file, *feedback_grammar_constrains_not_determines*).
  **atu-method CLAUDE.md, converted to edits:** default #2 and the audit row said to use a `Workflow` "where that tool exists"; the tool now exists and its own rule requires Stan's opt-in, so both now say so. The keystone still read "Bidirectional ATU test is SOLE arbiter", with the m14 (b) supersession appended as a warning; it now states the current rule (guard, not sole arbiter; w65; genre never a criterion, never a label, m47). Two stale file counts were dropped. 20,022 bytes / 128 lines.
  **readers-bofm, found and not edited here** (its own repo; reported to Stan):
  - its CLAUDE.md names the live parse as `data/parses/v0-cache-conllu/`; the live parse is `v0-cache/` (`readers-bofm/scripts/bofm_generate.py:242`, `CACHE_DIR`), and v0-cache-conllu is its export;
  - its "What is true today (2026-08-07)" block is four months stale (line 16 says v3 is "not built", but `readers-bofm/data/text-files/v3-adjudication/` holds three overlays), names `bofm_v1_fabric.py` where the w37 engine is `seam_sim.py`, and its baseline text predates the m113 re-baseline.
  **Gate drift, new and load-bearing:** readers-bofm's line validators still read `data/parses/llm-direct` (`readers-bofm/5-machinery/validators/parsing/line_mapping.py:44`; `BOFM_CONLLU_DIR` unset in the hook), the May parse the lever-2 review found malformed. readers-bofm a26 (repoint the validators to the live parse) was never done, so today's re-baseline (2b7a325) was taken against the stale parse. Sent to readers-bofm as owed work; its re-baseline needs Stan's OK in that session.
  **Loop 2:** retraction logs: bofm 16 entries, 1 promoted, last 2026-12-01; gnt 10, 1 promoted, last 2026-11-30; tanakh 5, 0 promoted, untouched since 2026-08-11 (its ratifications wait as m69). Nothing new due.
  **Standing defaults:** the session kept Pending open-only after Stan caught a "decided under delegation" section that had survived two days against his 2026-11-30 directive; removed (9140c6b) and filed as a memory. One recommendation was stacked on another (m110), which made a ruling ambiguous; filed as a memory. **Pending-Decisions:** one open entry (m66, deferred by Stan to 2027-01-02).
  Refused: editing readers-bofm's CLAUDE.md from this session without Stan's word (a sibling's constitution is its own).

- [2026-12-02] Full audit (`atu-audit-tier`), due after 116 moves in one day (atu-method 60, readers-bofm 54). The moves were the m91 framework rewrite and the Mosiah 18 calibration under Stan's delegation. **Loop 5 upgraded in its description: the round trip now runs inside a day.**
  - Stan's Mosiah 18 reactions were entered as anchors by readers-bofm (edge d, measured on the w37 simulation).
  - The wiki ruled on the theory they raised (w51–w55), and atu-method carried those rulings into canon (edge b): m100 (S-h, the *even*-phrase case, the point of departure), after three two-lens audit rounds.
  - Simulation findings became rules (edge f): m98 (resumption), m99 (a straddling line is a check), m101 (the verb-pair weight, three audit rounds; round 1 FAILED the detector).
  - Edge c (deploy) has not fired: publication waits on Stan's judgment of the simulation (w37).
  **Loop 1 (canon amendment) enacted at every step:** each canon edit carried its two-lens audit, with receipts. One wording-only change, w55, was marked audit-skippable, with the reason given in the commit.
  **Standing defaults:**
  - #6 enacted: every new detector was calibrated in-script before reporting (the m99 straddle scan, the m101 gate, the m90 must-find and must-not).
  - #7 broken once: atu-method told readers-bofm that "bare" means "no auxiliary of its own", from recall. §2.1 defines it as "no complement or adjunct of its own". readers-bofm pushed back with the quote; the claim was retracted, and m101 replaced it. Lesson filed.
  **Mechanical:** 0 broken anchors, 55 broken doc paths, 4 broken wikilinks (all in `4-process/records/`, left as record), unchanged; health CI clean.
  **Pending-Decisions:** one open entry (m66, deferred by Stan to 2027-01-02); the eleven stalled entries of 2026-12-01 are closed.
  **Gate drift, recurring:** readers-bofm's regression baseline predates today's parse and corpus commits. Its re-baseline is in readers-bofm's shipping gates and needs Stan's OK; it is not decided here.
  **CLAUDE.md:** 20,070 bytes.

- [2026-12-01, third] Full audit (`atu-audit-tier`), due after 38 moves (m76/m77 rule-ID prefixes across four repos; m45 and m46 audited and landed in framework §2/§2.1, m80/m81). **Loop 5 upgraded in its description:** edge b carried two wiki rulings into canon in one day — w34 (copula reworded) and w9 (m46, through a four-lens §7.3 audit) — and for the first time ran *back* the other way inside the lanes rule: the m46 audit routed three theory questions to atu-nlp-wiki instead of answering them here (m51), the wiki answered at `889b2ca` (Chafe's clause-level focus; Kintsch's four "arbitrarily chosen"; a period member only on Marschall T3(b)), and the answers entered footnote 15 and the class-2 candidate the same hour. Edge f fired too: readers-bofm a40's Mosiah 18 observation became m45, audited and landed as class 1. Edges c→d have not: readers-bofm measures class 1 next (m80 step 3). The re-adjudication obligation is now partly *recorded in canon*: class 0 names the six §F allowances, m40 and the cataphoric carve-out as owing re-audits (board). Mechanical: 0 broken anchors, 55 broken doc paths, 4 broken wikilinks, unchanged; both memory indexes cover every file (three "dangling" hits are path-qualified links or rename notes — false positives of the probe, checked by hand); retraction threshold: nothing due; CLAUDE.md 19,733 bytes / 128 lines, unchanged. **Converted to an edit:** seven `2-evidence/` findings are pinned to readers-bofm commits whose data has since changed (`loop_health` WARN), tracked nowhere — now a board card to re-measure those still cited as current and mark the rest as records. **Recurring, not new:** the eleven decisions stalled >2 weeks (m66; m67–m70; m71–m73; m60, m62, m74) were surfaced by name this morning and have not moved; re-surfacing them a second time is the failure Loop 2 already diagnosed (ratification, not detection, is the bottleneck), so the conversion is a yes/no sitting offered to Stan, as m16 did. **Lapse observed:** one Python heredoc reached the shell and was stopped by the E1–E2 hook — the guard worked; no rule change.

- [2026-12-01, second] Full audit (`atu-audit-tier`), due after 73 moves in one day, almost all decision bookkeeping (m48–m61, the decision sweep). **No loop status changed.** Mechanical: 0 broken anchors, 55 broken doc paths, 4 broken wikilinks, unchanged since the morning audit; health CI passes; one waiver retired (the log's pointer to a reader index no longer appears). **Loop 1 strengthened in its ratification edge, not upgraded:** `health_ci.py` now fails when a proposal has no open or logged decision ID, or when an ID is reused (Stan: *"no decisions hide"*), so the weekly run checks the decision queue as well as the files. **Loop 2:** readers-tanakh's log is still untouched since 2026-08-11 — its three ratifications wait as **m69**; readers-lxx and readers-vulgate are frozen (m59), so their missing logs are no longer a gap, and a board card makes `loop_health` skip frozen repos. **Standing defaults:** #2 and #6 enacted — parallel fan-outs in one message, and six new checkers each calibrated in-script before reporting; #7 broken once (commit 021afaa claimed "health_ci PASS" while it failed), corrected in 95036b5. **Converted to an edit:** `board_add.py` listed the whole 400-item board once per card, and adding 33 cards exhausted the GitHub GraphQL hourly quota at card 30; it now has `--batch`, which lists once. **Stalled >2 weeks, surfaced by name:** m66 (Apr), m67–m70 (May), m71–m73 (Jun), m60, m62, m74 (Aug) — old questions the sweep found and filed today. **CLAUDE.md:** 19,733 bytes / 128 lines. Refused: weighting the audit trigger by move type (a bookkeeping day still earns its audit, and the audit is cheap).
- [2026-12-01] **Loop 5 edge b fired** (theory → canon, read-only). Stan ruled two theory questions in atu-nlp-wiki — **w9** (an ATU is the smallest complete *part* of a thought; ATUs form arcs bounded by working memory and breath) and **w7** (parallelism an activating cue weighted by register, read from the passage) — and the wiki session reported them without editing this repo. atu-method adjudicates locally: queued as **m46** and **m47** with recommendations; nothing enters canon before a proposal, its §7.3 audit and a gold-yardstick measurement. First instance of the edge running as m12 designed it.
- [2026-12-01] Full audit (`atu-audit-tier`), due after 161 moves in two days (m29–m42 reorganisation, m42 folder renames). **Loop 4:** status unchanged (partial). Mechanical: 0 broken anchors, 55 broken doc paths (61 in August), 4 broken wikilinks (all a missing drift note, cited in dated records); both memory indexes cover every file. Findings converted: **m43** — readers-bofm a38 adopts the camera-angle cue Stan demoted 2026-05-13, found only because the audit read the memory index (standing default 5a, consult prior work, would have caught it at ruling time); **m44** — CLAUDE.md: default #2 names a `Workflow` tool this environment lacks, 21,538 bytes over budget, line 33 names retired folders. **Loop 2:** retraction logs — atu-method, readers-bofm and readers-gnt each promoted once (m27); readers-tanakh 6 entries, 0 promotions, untouched since 2026-08-11; readers-lxx, readers-vulgate, readers-gnt-morph, rev-reader still have no log. **Gate drift:** readers-gnt's validator baseline is stale at HEAD (R10 +62, R18 +14, R28ext +9, R4 +7 with the fix removed) — the board item "GNT: reconcile validator baseline after corpus restore" is that drift, and it now blocks the R4 negator fix. Refused: auto-fixing memory-slug wikilinks (dangling name-slug links are allowed by the memory convention).
- [2026-11-30, docs review] **Current-state pass.** A read-only review of `4-process/` and `5-machinery/` found the Summary, the diagrams, the Loop 3 and Loop 4 headings and Gap 2 still describing the August state; the day's upgrades had gone only into History. Rewritten to the current statuses. Loop 4's heading now says what the GitHub schedule covers and what it does not (`loop_health.py` does not run there). The Loop 2 table carries a footnote with the deduplicated counts. No status was upgraded or downgraded by this pass.
- [2026-11-30, m12] **Renamed Improvement → Maturation Loops; Loop 5 redrawn.** The wiki's findings→theory edge is removed (the wiki is write-protected from the field); atu-method recorded as loop-closer (edge f: findings → rule proposals / m22 cases); a Stan-gated `raw/`-graduation edge (g) added; the re-adjudication obligation added — and flagged as due now, because m14 (b) moved the thesis lens. F-001 received into `2-evidence/` as a pinned pointer.
- [2026-11-30, later] **Loop 2 upgraded: fired once.** The m16 sitting put the four open lessons and the one due retraction sub-pattern to Stan as yes/no items; he promoted *rhetorical-figure smuggling* (m27, narrowed to "cues activate, grammar licenses"), promoted two lessons (m23 into CLAUDE.md #6; m25 as a mechanism in the health run), fixed one (m26) and retired one (m24). Evidence the bottleneck was ratification, not detection: every item had been flagged by `loop_health` since August. **Loop 4 upgraded in part:** the out-of-session scheduler now exists — `.github/workflows/health.yml` (m21) runs weekly on GitHub and emails on failure; the SessionStart hook was restored (m18).
- [2026-11-30] First full audit after a 108-day dormancy (`atu-audit-tier`). **Loop 4:** status unchanged (partially implemented); added the environment-dependence finding above and the `check_environment()` + `check_baselines()` repairs to `loop_health.py`. **Loop 2:** unchanged — still stalled, 0 promotions in any repo, retraction logs last touched 2026-08-10/11; the one sub-pattern the 2026-08-12 recount found due (`rhetorical-figure smuggling`) counts *breath-tests retired* among its three strikes, which now collides with Stan's 2026-11-30 breath-criterion proposal — surfaced in `method-pending-decisions.md`, not decided here. **Loop 6:** unchanged, still missing. **Mechanical lint:** 0 broken anchors, 62 broken doc paths (baseline 61), 4 broken wikilinks — stable; most unresolved targets are pages in sibling wiki repos this hub cannot see. **Indexes:** two memories existed unindexed (`feedback_skills_live_in_the_project.md`, `feedback_walkthroughs_are_one_step_at_a_time.md`) — indexed. **Pending-Decisions:** every entry >3 months old and none ever closed. Converted the same day to Stan's `readers-bofm` convention — open-only queue with permanent IDs (`m`-prefix), closed decisions to a new `method-decision-log.md`: eight closed (m1–m8, each verified against files), seven open (m9–m15, two of them decisions that had existed only in chat). **CLAUDE.md:** 20,150 bytes / 134 lines (first recorded here as 90 — that count skipped blank lines; corrected by the same day's inventory agent) — inside the ~150–200-line budget; no byte budget is defined, so the byte check cannot be scored. **The SessionStart hook is gone:** the 2026-08-16 reinstall rebuilt `~/.claude/settings.json` without the `loop_health.py --brief` registration, so this loop currently has *no* automatic trigger at all — it runs only by hand. Restoring it was blocked by the permission system (a user-level settings edit); it is Stan's to restore.
  Not changed: no loop was upgraded. The reproducibility gate's first real run (2026-11-30) is evidence for Loop 1's future regression control, not a cycle of any loop here.
- [2026-08-07] Revised after a hostile audit from the meta-wiki session (`_LOOP-AUDIT-2026-08-07.md`, archived). Accepted and acted on: **Loop 4 downgraded** to partially-implemented — its SessionStart trigger is activity-triggered and contradicts the loop's own thesis (verified: zero commits in July 2026 across four repos, so it would have fired zero times during the dormancy that motivated it); a dormancy stamp was added to `loop_health.py` so silence is at least visible when it ends. **Loop 1 downgraded** from OPERATIONAL — the real denominator is 50 canon-touching commits in the last 60, of which 12 declare audit status (24%), where the original text quoted 12/60 with no denominator. **Loop 5 status changed** — the claim that the wiki "finally has a destination" was unchecked and wrong (its constitution's self-contained-universe clause would have rejected reader results); one cycle has now completed via `findings/F-001-marschall-1ne3.md`. **Loop 6 added** (reader experience, MISSING) and **Gap 3 rewritten** to name two missing loops rather than hedging one. **Plain-language summaries added** to every loop after Stan noted he could not read the register ("i don't know what n=5 vs. n=1 means").
  Rejected on evidence: the audit's hypothesis that Loop 2's threshold is unreachable because the sub-pattern taxonomy is too fine-grained. Tested by grouping all logged entries on their verbatim sub-pattern keys and pooling across repos as the protocol permits — four sub-patterns have already crossed three strikes. The taxonomy is not the bug; the diagnosis upgrades to "never scheduled *and* measurably overdue."
- [2026-08-06] Loop 5 (theory ↔ experiment) added from Stan's framing the same day. It is the loop the program exists to run and the original four all missed it, because they were drawn from *this repo's* machinery while loop 5 spans three artifacts. Its return edge is evidenced but mis-routed: experimental results discharge into [[memories/operational/_north_star.md|_north_star.md]] as settled decisions instead of revised theory. Filed here rather than left in chat per standing default #5(c).
- [2026-08-06] Created per the wake-up directive's study-and-author assignment, after the memory-loss incident. Written against the traps its sibling `meta-wiki/wiki/ops-improvement-loop.md` recorded having to audit out of an earlier draft: no compound-interest analogy, no manufactured symmetry with the wiki's four loops, no "internalised habit" rung (a category error for a stateless agent), no plateau claim that assumes fixed scope. Loop statuses are deliberately unequal and three of four are reported negatively.

## Related

- [`framework.md`](../1-method/framework.md) §7 — the change discipline loop 1 runs on
- [`retraction-log-protocol.md`](retraction-log-protocol.md) — the mechanism loop 2 runs on (fired once, m27)
- [`../CLAUDE.md`](../CLAUDE.md) — audit tier (loop 4) and standing default #5c (loop 3)
- [`substrate.md`](../3-implementation/substrate.md) — the substrate ceiling named in Gap 3
