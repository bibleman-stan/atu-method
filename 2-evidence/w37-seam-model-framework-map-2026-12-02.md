# How the framework's ratified rules map onto the seam model (atu-nlp-wiki w37)

**Written 2026-12-02** at atu-nlp-wiki's request, before Stan rules w37. Read fresh this session: `atu-nlp-wiki/wiki/seam.md` (at cdaefc5), w37 in `atu-nlp-wiki/Pending-Decisions.md`, and `1-method/framework.md` §2, §2.1 and §2.2 (lines 20–87). **Nothing here changes a ratified rule:** w37 is open, and the decisions this raises are m86–m88. The mapping is Claude's analysis.

The seam model answers three questions (seam.md, "Three questions, kept apart"):
- **seams:** where a line *can* break, ranked, with only a veto list from grammar;
- **motivations:** why one is used;
- **counterforces:** why one is not used.

The framework answers two:
- **licence + guard:** where a break may fall and whether both lines can stand;
- **activation:** step 3.

The map below says what each rule becomes.

## Survives as it is

| Rule | Becomes |
|---|---|
| Clause boundaries license (§2 step 1) | S-a, the top-ranked seam ("a very good place", Levelt p.304) |
| A gapped later conjoin is an elliptical clause (m37 (a)) | S-a/S-b seam |
| The N=3+ cliff: every member of a finite chain keeps its line | S-a seams |
| A guard failure never joins two independent sentences; in doubt → v3/v4, published lines kept (m37 (e), m41) | unchanged; seam.md says nothing against it |
| Punctuation has zero force, including parser labels conditioned on it | unchanged, **but see conflict 4** |
| Outside witnesses measure, never activate (step 4); the retired gold (w26) | unchanged |
| m65: a whole-turn address takes its own line | S-c/S-e seam that the too-short counterforce does not hold |
| γάρ and a new-sentence *for* stand (a22) | S-a, top rank |

## Becomes a seam rank or a calibration

| Rule | Becomes |
|---|---|
| m46/m81 named classes and their gate (a)–(g) | no longer the only route below the clause. The gate survives as the **audit protocol** for calibrating a sub-clausal seam type in a corpus |
| Class 0: the six BoFM §F allowances (serial participial chains …) | calibrations of S-a non-finite seams |
| Class 0: m40's parallel heavy members | a calibration of S-b |
| Class 1 (m45): descriptive participial asides | S-a non-finite / S-c (non-integrated) calibration; its seven conditions become that seam's BoFM detector |
| Candidate class 2 (m84): rhetorical-period members, T3(b), the uneven-series question | S-b calibration; the uneven series becomes a seam-rank question |
| §2.2 marker licence (*yea*, *or rather*, *that … that …* stacks) and its registry | the markers become a **motivation** (D5), not a licence. A sub-clausal line no longer needs a marker to exist as a seam. The registry's firewall purpose, no analyst-overlay producer, carries over as "seams are structural, motivations are closed lists" |
| a1 verbless amplifier | S-e (regulatory) seam |
| BoFM join-defaults a21–a23, a27 (reason, purpose, fronted *if* join) | per-corpus counterforce calibrations at S-a seams. **See conflict 2:** today they join clause seams |
| m47: parallelism weighted by register | a calibration of the D4 motivation. w37 item 4 says "in any register", and seam.md quotes Scheppers p.32 that it is "typical of public speaking"; both can hold if register sets D4's weight, not whether it counts |
| Length (w21, w36) | replaced by size pressure and the outer bound. w37 amends w21; the framework paragraph is rewritten on the ruling |

## Becomes a counterforce (no longer a guard failure)

| Rule | Becomes |
|---|---|
| m37 (b) two-remnant floor; "a single remnant is a coordinated phrase" | S-b member seam, held by too short / continuity. The floor stops being a veto |
| m37 (c) bare coordinated verb, same event = tail (Mark 5:23); m39 new event in doubt | continuity counterforce (D6/D7), which is how step 3 already words it |
| Mosiah 2:21: a verb series with a bare member stays whole | too-short and binding counterforces |
| Valency note: a transitive verb missing its complement is not closed | binding counterforce. seam.md: a verb's object is "a low-ranked seam held by strong counterforces" (Chafe-1988 p.421, 75% of readers broke when both sides were new) |
| Complement-bind (οἶδα ὅτι; "I know that X") and the performative matrix ("I say to you that …") | binding counterforce. **See conflict 3** |
| Restrictive relatives bind to their head | binding counterforce in seam.md. **But w37's own text makes it a veto, see conflict 1** |
| Quote rules (deictic shift m33, citation rule, BoFM a42 indirect-speech join) | the quote boundary is an S-a/S-c seam with a discontinuity motivation; the bind/stand tests become the binding counterforce for indirect speech |
| Form of address and interjection never alone (step 1); hortatory δεῦτε stays with its clause | too-short counterforce (except m65) |

## Not placed by the seam model

- **Backward containment** (§2.1 item 2: an antecedent more than one line back, anaphoric failure, m82's reach-of-the-relation test). seam.md defines a seam as a point "with neither side left unprocessable", but neither its veto list nor its counterforces include a referential test. Without one, a line opening "these things …" two lines from its antecedent would pass. **Recommendation:** keep it as a guard (a veto) alongside the veto list. It is a processing condition, not a grammar licence (m86).
- **Forward closure itself.** Under w37 (b) it narrows to the veto list plus S-f resumption, so the interrupted clause is tested across its aside (1 Ne 19:10). That is the core change; every "counterforce" row above follows from it.

## Conflicts

1. **The wiki's two texts disagree on vetoes.** w37 item 3: "It never cuts a restrictive relative or a first complement from its head." seam.md (cdaefc5, later): "A restrictive relative and a verb's object are low-ranked seams held by strong counterforces, not vetoes." The framework today binds both. This is for the wiki to settle before Stan rules, because it decides whether ~all complement- and relative-bind rules stay as guards. Sent to atu-nlp-wiki.
2. **The default under the span reverses step 3.** w37 item 5: "Under span … A seam is taken only on strong cues." Framework step 3: a licensed, guarded break "**is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it"; "When activation is in doubt, take the break — over-merge is the costlier error." Applied to clause seams, w37 item 5 would merge short clause lines that are split today, which is the red line. seam.md says "the clause stays the first seam to use", which suggests item 5 means sub-clausal seams only, but neither text says so. → **m87.**
3. **"I say unto you" is regulatory in seam.md (S-e) but binds its content in the framework.** Framework §2.1: a first-person performative "begs 'say *what?*' … and **binds** its content — it is a complement-taker, not a quotative frame." seam.md S-e: "in the Book of Mormon this covers *behold*, *I say unto you* and *and it came to pass*". If S-e makes "I say unto you" its own line, it reverses the performative rule. Sent to the wiki; it is folded into m86 for the roll-out.
4. **S-c detection uses punctuation.** seam.md's S-c row detects "a punctuation-bounded insertion" and the `parataxis` label. The framework bars punctuation as a licensor *and* an activator, including parser labels conditioned on it; it names `parataxis` after a comma as the example. Detection must key on punctuation-invariant features. Sent to the wiki; in roll-out the detector inherits the punctuation bar (m86).
5. **New join grounds against m27 and step 3.** Too short, balance and accessibility are counterforces, reasons not to use a seam. Framework step 3: "**One tail sign never joins**"; m27: "a cue alone never joins." For a seam already taken today (a clause boundary), letting balance or accessibility join it would be a new join ground. → **m88.**

## The wiki's answers (atu-nlp-wiki 2504cdf, same day)

All five accepted; w37 and seam.md now agree.
1. **Complements and restrictive relatives are low-ranked seams held by the strongest binding counterforce, not vetoes** (Chafe-1988 p.421; Levelt-1989 p.304). The bind rules survive as that default counterforce, not as guards.
2. **S-e now lists only a stand-alone *behold* or *yea*.** "I say unto you, that …" and "it came to pass that …" are verb + complement, held by binding; the performative rule stands.
3. **S-c detection is structural** (an adjunct interposed between a head and its later dependents, `appos`, `vocative`), must survive a punctuation-stripped parse, and the punctuation bar stands.
4. **Backward containment is kept as a reference veto**, separate from grammar's vetoes, with a tuned reach (Givón-1983 p.13: "that arbitrary upper bounds at 20 clauses to the left").
5. **Clause seams keep step 3's default under the span;** only sub-clausal seams need a motivation (Chafe-1994 p.66).

**Answer 1 is withdrawn (same day).** Stan, in readers-bofm (2026-12-02 17:30, from that session's transcript): "grammar and syntax should absolutely remain on the matrix and can't be broken; my fear is we were claiming breaks were ungrammatical, when in reality we were using a "only split at obvious clauses" rule". The wiki corrected seam.md, the matrix and w37 (atu-nlp-wiki 7e780de). The grammatical binds stay **guards**, not counterforces:
- restrictive relatives;
- first and required complements, verb chains included;
- the speech frame with its content;
- the bare-verb tail.

They are joined by these bars:
- adjective + complement;
- clefts;
- correlative pairs;
- postposed negators;
- line-final *save* / *except* / *than* / *as* / *if* / *lest*;
- inside a subject (m40);
- an unclassifiable relative, which goes to v4.

The "Becomes a counterforce" rows above for complements, restrictive relatives, the valency note, the bare coordinated verb and Mosiah 2:21 are therefore superseded: these stay §2.1 guards. **What w37 changes is the licence, not the guard:** seams S-a to S-g replace "only split at obvious clauses". Chafe-1988 p.421 (verb broken from object) is held open, not adopted. readers-bofm's simulation applies this (`seam_sim.py`, `grammar_bar`).

On m88 the wiki's position is that counterforces are reasons a seam goes unused, not cues that join, so m27 is not breached; Marschall's L7 antithesis join stays held open.

## What it would cost

- BoFM's published edition has 2,001 lines over 25 words, 26% of its text (the wiki's count; not re-measured here).
- Under w37 (b) each is a defect to split at its best seam.
- Readers-bofm's simulation sheet (w37 (b)) is where the span, the vetoes and conflicts 1–5 get tuned, judged against Stan's own lines (1 Ne 19:10, Mosiah 18:2, 18:4).
