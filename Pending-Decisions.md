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
- **This file is the ONLY home of a question waiting on Stan.** **A proposal is a decision in draft** (Stan, 2026-12-01: *"proposals are really just decisions as well, right, so there should be no proposals floating out there w/o an entry in pending decisions; that ensures there's a single point of entry/exit on the human's decisions"*): every `4-process/proposal-*.md` names its ID on a `**Decision:**` line; the ID is entered here when the proposal is written and leaves for the Decision-Log when ruled. Any further question a proposal raises gets its own ID here in the same commit. `5-machinery/scripts/health_ci.py` fails any proposal whose ID is in neither file. (`4-process/records/` holds superseded proposals as history and is out of scope.) Work already decided but waiting on an audit or measurement lives on the board, one item per gate. A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own. (Stan, 2026-12-01: *"do you think it's a good idea or bad one to hide things in proposals multiple places instead of keeping a pending decisions ONE place"*.)
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m51**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m49 — [2026-12-01] Length: a weight, not only a detector (readers-bofm a41 amends a5)
In readers-bofm today (a41, `readers-bofm@c607bc9`) you said of purpose/prayer stacks and single result clauses: *"grammar/syntax alone can't be the SOLE arbiter; they are weights along w/others like length, parallelism, genre, etc."* That amends a5, and framework §2 still says, verbatim: *"**Line length is a detector only** — it ranks lines for a closer look and never places a break (readers-bofm a5)."* The wiki records the same collision (`atu-nlp-wiki/wiki/framework-grounding-map.md`, Collision 4: Marschall-2020 p. 16 gives a côlon "10–25 syllables normal, 5–30 acceptable").
**Recommendation:** rewrite the line as *length is an activating weight and a detector*: a long line activates a licensed, guarded break in it (as parallelism does); length never licenses a break, and never joins on its own (m27); the ceiling is set per language by calibration on that corpus's witness. **Cons:** a length ceiling breaks lines for size rather than sense if set too low, so the ceiling must come out of the gold measurement, not be picked; it touches every corpus, so the other readers take it only with their own evidence (§7.3 #11).
**Middle option (atu-nlp-wiki w20, option 2b, unruled there):** keep a5's flag and add length as a +1 weight that never splits on its own and blocks a tail-join once a line is past the ceiling. That is narrower than the recommendation: length can stop a join but cannot by itself tip a break. It reconciles a5, a41 and this entry; choose it if you want length to count without ever being the reason a line breaks.

### m50 — [2026-12-01] May the a41 weights *join* a break, or only take one?
§2 step 3 says, verbatim: *"A break that is licensed and guarded **is taken**, unless a ratified join-default or the read-aloud test affirmatively joins it … **Rhetorical and prosodic cues may only activate a break; a cue alone never joins** (m27) … **When activation is in doubt, take the break**."* a41 makes the weights decide (*"in some cases it will prob make sense, and others not"*). Where a ratified join-default already holds the clause (BoFM a21: purpose and reason clauses join by default), weights deciding *to break* is just activation, and fits the canon as it stands. The open question is the other direction: at a licensed, guarded break with **no** join-default, may a low score join it?
**Recommendation:** no. Weights may keep a join-default or override it toward a break. At a site with no join-default the break is taken, as now. That keeps m27 and over-merge as the costlier error, and it already covers every case a41 names: purpose stacks and result clauses all sit under a21. **Cons:** if your gold marks want joins outside any join-default, this variant cannot produce them. readers-bofm is asked to score both variants on the held-out half so you can see whether any verse needs the wider one.
**Evidence so far (reported, not yet in a committed file):** the atu-nlp-wiki session relays readers-bofm's held-out F1: weights at join-default sites only **0.793**, weights at every site **0.592**. That is the recommended variant winning by 0.2. The wiki's draft boundary-decision matrix (w20, unruled) independently places the score at the same step: it acts only inside step 3, never overrides licence, guard or join-default, and "one tail sign never joins". **Counter-source held open:** Marschall's tendency L7 (antithesis) joins as well as breaks (Marschall-2024 p. 217, 2 Cor 10:10), against m27's "a cue alone never joins".

