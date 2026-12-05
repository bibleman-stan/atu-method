# Consolidation plan: one rule source, parse-first, retire what is superseded (2026-12-04)

Stan, 2026-12-04: *"get the parsings right, make sure you're critically examining decisions, figure out how to get ballooning data implemented, consolidated, retired, or whatever needs to happen; there should be compounding improvement."* The self-audit ([[2-evidence/self-audit-2026-12-04.md|self-audit-2026-12-04.md]]) measured the problem. This note is the design. It passes the §7.3 audit before anything is executed.

## Why the work is additive today (measured 2026-12-04)

| store | size now | what goes wrong |
|---|---|---|
| `1-method/framework.md` | 140 KB (46 KB on 11-30) | each ruling is written on top of the rule it amends; 41 holds and deferrals; one passage ever retired; cited by line number (the ledger has 140 `l.NN` cites, which go wrong on every edit) |
| readers-bofm's colometry canon (its 1-method folder) | 287 KB, BOFM-R1–R29 (v3.0, May) | a second rule source, still edited (12-03) and enforced |
| readers-bofm validators | 25 `validate_rule_NN_*` | they enforce the old R-rules; Rule 15 enforced the opposite of m65 until today |
| readers-bofm `seam_sim.py` | 7,416 lines, 129 `SEAM_*` env reads, 57 flags | live switches are never folded into the code, so every class adds a branch for good |
| parse fixes | lever-2 C2: 605 audited, unapplied since 12-03; a61 overlay: 55, simulation only | the one lever that compounds (a right tree helps every rule) was the one that was blocked; unblocked by m135 today |
| ledger | 53 open classes, free-text status | closed classes stayed counted; statuses cite line numbers |

## The design

**1. Parse first (running; m135).**
- A class caused by a misparse is fixed in the parse, through an a61 round or a lever-2 class into `v0-cache/`. It is never fixed by a new engine switch that routes around the label.
- An engine rule is built only when the tree is right and no rule reads it.
- Measure: parse precision on a held-out sample after each fold (C2's sample is about 94%).

**2. One rule source.** `framework.md` is the only canon for line rules.
- Each BOFM-R rule in readers-bofm's colometry canon is mapped to the framework rule that now governs it, and gets one of three outcomes:
  - **(a) absorbed:** the framework states it. The R-section is replaced by a one-line pointer.
  - **(b) superseded:** the framework rules otherwise, as R15 was by m65 and R7's "MUST split" by l.187. The section is retired to readers-bofm's archive.
  - **(c) BoFM-only fact:** a formula list or a lexeme list, kept in a short instantiation file the framework points to.
- Every validator is pointed at a framework rule ID, or deleted with its rule. **A validator may only enforce a rule the framework states.**

**3. Stable rule IDs.**
- Each bar, seam, default and weight in §2 and §2.1 gets an ID, for example `BAR-COMP` for l.75 or `SEAM-S-a`. IDs exist already for the seams S-a … S-h.
- The ledger, peers and validators cite IDs, never `l.NN`.
- `rule_index.py` (m61) indexes them.

**4. Rewrite `framework.md` §2 and §2.1 (98 of its 140 KB) into one entry per rule.**
- Each entry gives:
  - the rule in the present tense;
  - its **force** (bar / default / weight / review);
  - its grounding: the source, or `[ours]`;
  - its anchor verses.
- The ruling chain ("Stan 2026-12-04 *W87 b*; amends w47 and w66 (6); audited d300168") moves to a provenance table (a new framework-provenance file beside framework.md, to be created), keyed by rule ID. Each rule keeps a link to its row.
- Superseded wording is deleted; git and `Decision-Log.md` keep the history.
- **No change of force.** A rewrite that changes what any rule does is out of scope and goes back as a ruling.

**5. Conservation check: a gate, calibrated in-script.**
- `5-machinery/scripts/canon_conservation.py` compares old and new canon.
- Every decision ID (`m`, `w`, `a` + number), anchor verse, source page cite and `[ours]` tag in the old text must appear in the new framework or in the provenance table.
- Calibration: an unchanged copy reports nothing; a copy with one anchor verse removed reports it.
- It cannot see force, so the two lenses read for force: (i) any rule now stronger, weaker, wider or narrower; (ii) any rule or exception lost.

**6. Retire engine switches (readers-bofm, ordered today).**
- A live, cleared switch becomes the code's default; its flag and dead branch are deleted. Gate: an empty v5 republish diff, byte for byte.
- An off switch that was never ruled gets a reach report or is deleted.

**7. The ledger.**
- Closed classes move out (started today: 57 → 53).
- Each class carries a structured `state` (open / held / closed) and cites rule IDs.

**8. Critical examination: a guard on clearances.**
- A clearance in the ledger carries a verbatim quote of the rule it applies, and health_ci checks that the quote exists in the framework at HEAD.
- This catches the four relay errors of 2026-12-04 at commit time. Each was a rule named without being read against the case.

## How compounding is measured

These are reported in loop_health and in each increment's ship note, as a curve, not a count of commits:
- witness agreement (`witness_trend.py`, HEAD);
- parse precision on the held-out sample;
- open classes;
- `seam_sim.py` lines and flag count;
- `framework.md` bytes;
- the count of validators enforcing a rule the framework does not state, which should be zero.

**Compounding means:** agreement rises while the engine, the canon and the class count shrink or hold.

## Order

1. Parse fixes in, now (C2, the a61 fold).
2. Switch retirement, in parallel (readers-bofm).
3. The conservation check, then the IDs and the §2 / §2.1 rewrite, one subsection per commit, each with the check plus two lenses.
4. The colometry-canon mapping and validator re-pointing, which need the IDs.
5. The ledger and the clearance guard.

## What this does not do

- It changes no rule's force and makes no ruling. Any rewrite that would change a rule's force goes to Stan or the wiki.
- It does not touch other corpora's canons.
