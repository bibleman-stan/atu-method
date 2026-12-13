# Component map: what each part does, how they should interact, how they do

Written 2026-12-13 at Stan's request: *"it seems imperative to know what each part does and whether it has problems because ITS problems can appear to be problems in another component when that's not the case"*. It also asks where components are missing (*"it might be i have either forgotten other components, or we have failed to conceive of them"*).

This page replaces the parts of [architecture.md](architecture.md) ("Four Planes", 2026-11-30) that describe how the parts relate. That page has no theory, hypothesis, ruling, witness or consistency-check component, and it predates the m51 lanes. Its plane lists still describe the files.

Diagrams are Mermaid. They render in Obsidian and on GitHub.

---

## 1. The components

| # | Component | Job | Owner | Lives in | Its faults look like |
|---|---|---|---|---|---|
| C1 | **Source text** | The words, from a cited manuscript or edition (w280), plus the v1 fabric's input breaks | readers-bofm | `data/text-files/v1…`, `v4-assembled` | an engine break the engine never made |
| C2 | **Parse (UD → TF)** | Show the grammatical relations correctly. No theory. | readers-bofm (lever 2); the wiki measures | `data/parses/v0-cache/`, `parse_repair.py` at load, `data/tf/` | a rule misfire or a missed rule |
| C3 | **Scholarship** | What grammar, cognition, speech and reading research say | atu-nlp-wiki | wiki source pages | a hypothesis that seems unsupported |
| C4 | **Hypothesis** | The ATU thesis, what it implies, and what would falsify it | atu-nlp-wiki | the wiki's thesis page, `atomic-thought-unit` (Two epistemic tiers; Predictions; What would falsify the thesis) | a "wrong" rule that is in fact a faithful test of the thesis |
| C5 | **Stan's rulings** | Decisions by a skilled reader. They come in different kinds (§3). | Stan; logged by each repo | `method-decision-log.md`, the wiki's log, readers-bofm's log | whatever component the ruling was routed to |
| C6 | **Rules as written** | The canon. It joins C2–C5 into rules, each with its basis. | atu-method | `1-method/framework.md` | engine faults, if canon and code disagree |
| C7 | **Settings** | Numbers and choices the rules read: tuned thresholds, curves sized by a witness, theory switches (§3) | atu-method (canon); readers-bofm (code) | constants in `seam_sim.py`, `edition-flags.json` | rule faults ("the rule is wrong" when its threshold is) |
| C8 | **Rules as coded** | Carry out C6 on C2 | readers-bofm | `bofm_generate.py` → `seam_sim.py` → the ruled steps in `publish_edition.py` (w214, w218, w174, …) | canon faults, or parse faults |
| C9 | **Publication layer** | Hold back unreviewed change; keep per-verse decisions | readers-bofm | `final-pins.json`, hold lists, `edition-flags.json` | an engine that seems to ignore a ruling, or seems right when it is not |
| C10 | **Consistency harness** (m185, 2026-12-13) | Check the rules against each other and against the canon, from outside the rules | atu-method specifies; readers-bofm runs | `anchor-registry.json` + `anchor_replay.py` (before every build); the canon-versus-engine pass ([m185 bar pass](../2-evidence/m185-bar-pass-2026-12-13.md)); `health_ci.py`; `loop_health.py`; the engine's own calibrations | (when missing) collisions found by Stan's eye, one verse at a time |
| C11 | **Witnesses** | Measure the output against things outside the system. Each can show only some things (below). | atu-nlp-wiki decides how success is measured | Skousen (private, counts only); the gold study (w303); Stan's read-aloud | (when misused as input) circular success |
| C15 | **Hotspot detector** (m186, 2026-12-13) | Look at the *output* and rank lines worth a human read: long, choppy, changed since the last build, and (phase 2) the same construction laid out differently in different verses. A detector, never a criterion: it says where to look, not what is right. | readers-bofm builds; atu-method specifies and reports precision | Not built yet. Prototype and trial: [hotspot trial](../2-evidence/hotspot-trial-1ne-18-6-2026-12-13.md) | (when missing) problems found only where Stan happens to read; (when misused) a "fix" that only quiets the signal |

**C10 and C15 are separate on purpose.** C10 checks the rules (rule against rule, canon against code) before a build, and it can refuse the build. C15 checks the output after a build, and it can only point at lines. They meet in one place: a C15 hit is traced to the rule that made the break (§5). If two verses laid out differently come from two rules that disagree, that becomes a C10 anchor. If they come from one rule applied inconsistently, it is a code fault (C8). If they come from a parse difference, it is a parse fault (C2). C15's phase 2 is the output-side mirror of C10.
| C14 | **Evaluation design** | The metric, the floors, the dev/test split, and the walls (w292, w303, w304) | atu-nlp-wiki | the wiki's rulings and gold-study plan | a bad engine, when the metric is what is wrong |
| C12 | **Delivery** | The published edition and the site | readers-bofm | `v5-published/`, bomreader.com | — |
| C13 | **Operators** | The sessions that read, relay, build and audit | each repo's session | session JSONLs; peer messages | a "rule problem" that is really a relay error |

**Who runs what for BoFM (m189, 2026-12-13):**
- readers-bofm makes every change to its repo and the site.
- atu-method runs the read-only measurements (reach reports, gauges, sweeps, TF 1.1's leak and reader gates, and C15, which it now builds) and lever 2's trials, from an export of a named readers-bofm commit.
- Procedure: `3-implementation/measurement-lane.md`.

A measurement's report names both repos' commits. That way a fault in a measurement (C13) can't pass for a fault in the rules as coded (C8).

C14 and the witness limits below were added on 2026-12-13 from the wiki's review of this page. The wiki's own theory-side map is `atu-nlp-wiki/admin/component-map.md`, linked from its Start-Here.

**What each witness can show** (the wiki's reading):
- **Skousen** is one editor. He is a gauge for sizing values and a diagnostic, not a test of the thesis's first tier.
- **The gold study** is Stan measuring the engine and himself, not agreement between annotators. Under w113, the first tier's test as specified is not run.
- **Only the reading-benefit test** (not built) witnesses the second tier.

**Stan sits in both C5 and C11.** He rules, and he is also a witness. This is the live circularity on the thesis page. The guards are the blind test chapters, the retests, and Skousen as an independent second reading.

---

## 2. How they should interact

Authority runs downward; measurement runs back up. A dotted line is a check, not an input.

```mermaid
flowchart TB
  subgraph THEORY["Theory (atu-nlp-wiki)"]
    C3["C3 Scholarship<br/>grammar · cognition · speech · reading"]
    C4["C4 Hypothesis<br/>ATU thesis · implications · falsifiers"]
    C3 --> C4
  end
  C5["C5 Stan's rulings<br/>tagged by kind"]
  subgraph CANON["Rules (atu-method)"]
    C6["C6 Rules as written<br/>framework.md, each rule with its basis"]
    C7["C7 Settings<br/>fixed grounds · tuned values · theory switches"]
  end
  subgraph BUILD["Build (readers-bofm)"]
    C1["C1 Source text"]
    C2["C2 Parse UD/TF"]
    C8["C8 Rules as coded"]
    C9["C9 Publication layer<br/>holds only"]
    C12["C12 Edition + site"]
    C1 --> C2 --> C8 --> C9 --> C12
  end
  C10{{"C10 Consistency harness"}}
  C11[/"C11 Witnesses"/]
  C14["C14 Evaluation design<br/>metric · split · walls"]
  DEB["Open debates<br/>(wiki)"]
  STAN(("Stan"))
  STAN --> C5
  STAN -.->|"also a witness: guarded by<br/>blind test chapters, retests"| C11
  C14 --> C11
  C15[/"C15 Hotspot detector<br/>points, never decides"/]
  C12 -.-> C15
  C15 -.->|"lines worth a read"| STAN
  C15 -.->|"traced hit: two rules disagree"| C10
  DEB -->|"where a side-by-side build earns its cost"| C7

  C3 -->|"fixed grounds"| C6
  C4 -->|"claims a rule rests on"| C6
  C4 -->|"theory switch values"| C7
  C5 -->|"grammar kind"| C2
  C5 -->|"marking and theory kinds"| C6
  C6 --> C8
  C7 --> C8
  C10 -.->|"canon vs code"| C6
  C10 -.-> C8
  C10 -.->|"rule vs rule replay"| C9
  C12 --> C11
  C11 -->|"does the output hold?"| C4
  C11 -->|"size the curves"| C7
  C11 -.->|"parse accuracy, separately"| C2
```

The properties this design should have:

1. **The parse carries no theory.** A grammar error is fixed in C2, never worked around in C8.
2. **Every rule in C6 names its basis:** a fixed ground (C3), a hypothesis claim (C4), or a ruling of a stated kind (C5). FW-BASIS says which bases may be bars; w308 is still open.
3. **The publication layer only holds.** It keeps back change nobody has reviewed. It never makes a break the rules cannot.
4. **Witnesses test, they do not build.** Gold is never an engine input (the w292 wall). Skousen sizes a curve and never moves a bar (FW-GAUGE).
5. **The harness stands outside the rules.** It checks them against each other and against the canon. It is not itself a rule.
6. **Each component can be measured on its own,** so that a fault can be placed.

---

## 3. Fixed and dynamic: the three kinds of setting

Stan, 2026-12-13: *"some of my breaking decisions are theory-based (i.e. FACs represented as complete lines or not) … some of those can and should be dynamic … others are fixed (i.e. a definitino of a clause, what chafe says the attn window is, etc.)"*.

The wiki's rule/hypothesis sort (`atu-nlp-wiki/admin/homework-2026-12-11/rules-vs-hypotheses/framework-sort.md`) already sorts 75 break-making rows by reason. Its kinds are G (grammar correction), M (marking preference) and C (conditional on ATU theory), with candidate kinds L (length), A (activating cue), W (fitted to a witness) and P (default take of a licensed seam). It found that *"Almost no ruling states which of G, M or C it is"*. It lists the TAC/FAC asymmetry under w254 among its "hypothesis operating as rule" items.

That gives three kinds of setting, and today the code does not tell them apart:

| Kind | Examples | Should be | Today |
|---|---|---|---|
| **Fixed ground** | what a clause is; Chafe's account of the attention span | A constant with a source. It changes only if the scholarship changes. | Mixed in with everything else in code and canon |
| **Theory switch (dynamic)** | whether a finite adverbial clause takes its own line | A named setting tied to one hypothesis claim (C4). Its value comes from the theory. Alternative builds can be laid side by side and witnessed. | Hard-coded, or a `SEAM_` flag that m147 (4) and m185 (3) would retire as a rollout switch |
| **Rollout switch** | a new rule on its way to shipping | Temporary. Becomes the default with its flag deleted. | 8 shipped flags not yet retired and 17 still off (loop_health, 2026-12-13) |

**The wiki's kind list** (2026-12-13): `atu-nlp-wiki/admin/kind-sort/kinds-2026-12-13.md`, with a TSV row for each item. This is the one copy; it is not repeated here. After the wiki's w58 audit (2026-12-13) it covers every `{FW-…}` tag in framework.md, plus the rulings named inside them. Its build fails if a tag has no row. The kinds are F fixed ground, **D the thesis's own definition** (fixed by ruling, not by a source: FW-COMPLETE, the ATU definition, and the subject bars m105, m117 and w79), T theory switch, P preference by ruling, S sized, and X not a break rule. Stan confirms the switches under w309 (parked). Its text names three calls he may want to make testable: the subject bars, verb pairs, and *it came to pass*. Two points shape the mechanism:
- **A switch belongs to a thesis claim, not to a rule.** There are seven, TC1–TC7, worded as the thesis page states them: openings, trailing clauses, complements, phrases, members, relatives, and cues (register and parallelism only). Each flips every rule listed under it. Stan's example, whether a finite adverbial clause takes its own line, is under TC1.
- Verb pairs (FW-GOAL-PAIR, FW-SHARED-WORD, FW-REL-PAIR, …) are P, not T: the thesis page makes no claim about coordinated predicates. Chafe's bands are F. The 25-word bound is S, because it is a proxy.

**The collision to avoid:** m185 (3) retires switches. Applied to a theory switch, it would delete the one place where the theory stays open. **m187 (a), ruled by Stan 2026-12-13,** keeps the three kinds apart. There is one theory switch per thesis claim. No flag that carries a T rule is retired.

```mermaid
flowchart LR
  R["A ruling or rule"] --> Q{"Why does it break or join?"}
  Q -->|"G: the grammar"| P["C2 parse fix<br/>or a C6 rule with a fixed ground"]
  Q -->|"C: depends on the thesis"| T["C7 theory switch<br/>named after its C4 claim<br/>value from the wiki"]
  Q -->|"M: how we choose to mark it"| M["C6 rule marked as preference"]
  Q -->|"L or W: size, fitted to a witness"| S["C7 tuned value<br/>FW-GAUGE limits"]
  T --> V["side-by-side builds,<br/>witnessed (C11)"]
  V --> H["evidence for or against<br/>the C4 claim"]
```

---

## 4. How they do interact (checked 2026-12-13)

The build order was checked this turn against `readers-bofm/5-machinery/scripts/publish_edition.py` (l.429–479). The anchor replay runs first and refuses the build on a red entry. Then `seam_sim.py` runs and refuses on a failed calibration. Then pins, then holds, then the ruled steps (w214, w174, w218, then list layout …).

```mermaid
flowchart TB
  C1["C1 v1 fabric<br/>input breaks"] --> V4["v4-assembled<br/>engine INPUT"]
  C2["C2 v0-cache parse<br/>+ parse_repair at load"] --> GEN["bofm_generate.py"]
  GEN --> V4
  REG{{"C10 anchor replay<br/>(refuses build)"}} --> SIM
  V4 --> SIM["seam_sim.py<br/>engine + calibrations"]
  SIM --> PIN["pins<br/>(per-verse, permanent)"]
  PIN --> HOLD["holds<br/>(restore from v5)"]
  HOLD --> STEPS["ruled steps outside the engine<br/>w214 · w174 · w218 · lists …"]
  STEPS --> V5["C12 v5-published"]

  C5["C5 rulings"] ==>|"often straight to code"| SIM
  C5 ==> STEPS
  C5 -.->|"sometimes after"| C6["C6 framework.md"]
  C6 -.->|"m185 (2): 41 of 91 bars match"| SIM
  C11[/"C11 witnesses"/] -.->|"mostly through Stan"| C5
  PIN -.->|"can conflict with a later ruling"| C5
```

Where this differs from §2:

- **Rulings reach code before canon.** The m185 (2) pass found 91 engine bars: 41 match the canon, 9 are helper artefacts, and 41 do not match ([m185 bar pass](../2-evidence/m185-bar-pass-2026-12-13.md)).
- **Rules live outside the engine.** The ruled steps in `publish_edition.py` are rules as coded, but the m185 (2) pass covered `seam_sim.py` bars only. **Owed:** extend the canon-versus-code pass to the ruled steps.
- **The publication layer makes breaks.** Pins are permanent per-verse layouts, applied before the holds and the ruled steps. A pin can conflict with a later ruling. Input breaks in v1 survive into the edition without the engine deciding them (the gold-study plan records one at w254).
- **Witness feedback reaches the rules mostly through Stan,** not as a measured signal to the hypothesis.
- **Rulings are not tagged by kind** (§3), so a failure cannot be routed to theory, grammar or preference.

---

## 5. Where faults hide: one component's problem showing up in another

Examples found on 2026-12-13:

| What it looked like | What it was | Components |
|---|---|---|
| Engine errors in the gold-study pre-fill | The prototype read `v4-assembled`, the engine's input, not its output | C9/C1 seen as C8 |
| Relative clauses breaking far too often (A1 reach) once a lean was added | The engine types relative-on-noun seams as clause seams (S-a), against FW-SEAM-SA's note | C8 seen as C7 |
| A rule missing a break after *such as:* | A parse error (lever 2) | C2 seen as C8 |
| The engine "ignoring" a ruling | A pin made before the ruling | C9 seen as C8 |
| A canon citation pointing to the wrong verse | A relay error between sessions, caught by grep | C13 seen as C6 |

**A first test for placing a fault.** Before changing a rule, ask in this order:

```mermaid
flowchart TB
  A["A line looks wrong"] --> B{"Is it pinned, held,<br/>or an input break?"}
  B -->|yes| B1["C9 / C1: publication or text"]
  B -->|no| D{"Is the parse right here?"}
  D -->|no| D1["C2: fix the parse (lever 2)"]
  D -->|yes| E{"Which step made the break?<br/>engine rule ID or ruled step"}
  E --> F{"Does the code match the canon<br/>for that rule?"}
  F -->|no| F1["C8: code drift"]
  F -->|yes| G{"Is the rule's setting a tuned value<br/>or a theory switch?"}
  G -->|tuned| G1["C7: the value"]
  G -->|"theory switch"| G2["C4: the thesis is being tested here.<br/>Record it, don't patch it."]
  G -->|neither| H{"Does it collide with another rule?"}
  H -->|yes| H1["C10: add an anchor; settle the precedence"]
  H -->|no| I["C6: the rule itself"]
```

---

## 6. Components missing or under-built

These came from drawing the diagrams. The wiki confirmed items 1 and 3–7 on 2026-12-13; item 2 is m187, built on the wiki's kind list (§3). Each still needs a check before it becomes work.

1. **A kind tag on every ruling and rule** (G / M / C / L / W …). Without one, §5's test stops at C6, and a theory question gets patched as a rule. The wiki's sort is a first draft, and most of its tags are Claude's analysis.
2. **Theory switches as their own kind of setting** (§3, m187).
3. **A parse measure on its own,** separate from the layout, so that C2 faults stop showing up as C8 faults. **Owed:** check which parse yardstick is live. FW-WITNESS says the BoFM gold is retired.
4. **A record of what made each break:** for every line break in v5, whether it came from an input break, an engine rule (by ID), a ruled step, a pin or a hold. The first question in §5 needs it. **Measured 2026-12-13 (TF 1.1 first-build gate):** 33 engine breaks had no record of the step that made them, and one of them (Ether 13:10, an input break moved by one word) is named by no log at all. **Design chosen, atu-method 2026-12-13:** a provenance list that rides with the layout through the engine's branch selection, so only the kept branch's record survives, written to its own side file. It is one mechanism for four consumers: TF 1.1's ledger, the gold-study trace, m187's direct/induced classing, and §5's first question. Draft and lenses come before any build. **Draft v1 (readers-bofm e29e3f7) failed both lenses, 2026-12-13.** The carrier held: an in-memory probe over every verse in both bands passed the replay gate. Two faults decided it:
- The record stopped at seam_sim. publish_edition then applies pins, holds and 14 ruled steps that record nothing, so for any verse with a pin, hold or override the record would have named an engine rule as the owner of a break the engine didn't put in the published text. This is the very C9-seen-as-C8 confusion §5 warns of.
- `_w17x_settle` was treated as a step over the first layout when it is really a choice between two layouts. That gave 17 breaks the wrong owner, and no gate or calibration in the draft noticed.

v2 must carry gap verdicts and selection entries on the same carrier, extend the diff through publish_edition to v5, and stamp each verse's protections from the existing `guard_protected()`.
5. **A spec of what a line is for.** The oral and silent editions, and Stan's w305 *"what i can read out (silently)"*, describe the product. That is not the same as the hypothesis, which is about thought. A rule can be right for the thesis and wrong for the reader, or the reverse. The wiki notes that w199's *"a chunk a reader can take in as it stands"* is a claim about the product that now sits inside the thesis.
6. **The operators as a source of fault (C13).** Relay errors and recalled claims are a real fault class, and so far the only checks on them are the verify-before-claim rules.
7. **Versions.** Which rules and settings built which verse, so that a change of theory setting knows what it must rebuild and witness again.

Two others that may belong in the map: the cross-corpus comparison (another corpus segmenting a construction correctly points to a missing rule, per standing default 1), and the English/translation layer, which BoFM does not have but the other readers do.

---

## Related

- [architecture.md](architecture.md): the file-level planes (older; superseded for relations by this page)
- [framework-claim-inventory.md](../2-evidence/framework-claim-inventory.md): claim types, including `[TUNED]`
- [m185 bar pass](../2-evidence/m185-bar-pass-2026-12-13.md): canon versus engine
- [gold-study build plan](../2-evidence/gold-study-build-plan-2026-12-13.md): the w292 wall; the pre-fill stage check
