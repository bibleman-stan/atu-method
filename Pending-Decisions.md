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
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m46**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m45 — [2026-12-01] readers-bofm a40: may a bare participial that describes a place or person just named take its own line?
readers-bofm a40 (proposed, not built; `readers-bofm@564ff7e`) wants Mosiah 18's long lines opened: 18:4 "…to a place which was called Mormon, / having received its name from the king, / being in the borders of the land …". **Two of its three examples need no new canon:** 18:5 "there being near the water a thicket of small trees" and 18:12 "he being one of the first" are subject-bearing participial absolutes, which BoFM's active rule R21 already sets on their own line (finite paraphrase stands: "he was one of the first"); both are joined live, so that is an R21 implementation gap. **Only 18:4 is new:** a participial with *no subject of its own* describing a noun just named. R21 excludes it (routes to M3), and framework §2.1's serial-participial allowance (`readers-bofm/1-method/colometry-canon.md` §F) covers only ≥2 participials describing *the subject's* distinct activities. §F allowances hold in every corpus, so this would be a new cross-corpus allowance.
**Recommendation:** treat it as a *reduced non-restrictive relative* (≈ "which had received its name from the king"): it may take its own line only when (i) the clause before it is finished, (ii) its head is the noun ending the line just before (backward containment by immediate chain-continuity), (iii) it carries its own complement, (iv) it describes rather than identifies (a restrictive, identifying participial binds like a restrictive relative), and (v) never inside a subject before its verb (18:1 "Alma, who had fled …, repented" stays whole). Before it enters canon: a §7.3 two-lens audit and a cross-corpus check (Greek attributive vs circumstantial participles; Hebrew participial clauses). BoFM may build it behind a flag and measure it on the gold yardstick; it does not ship until ruled. **Cons:** the identifying/describing call is per instance (lever-3 territory), and the participial line is verbless-finite, so it rests on the participial-predication allowance stretched from the subject to a just-named noun.


### m43 — [2026-12-01] Camera angle: does readers-bofm a38 supersede your 2026-05-13 demotion?
On 2026-05-13 you demoted the "camera angle" diagnostic (*"should probably either drop out or be caveated as 'when it is its own complete thought'"*; `memories/feedback_camera_angle_diagnostic_demote.md`): it never rescues a line that fails the test, and when the test passes it "adds nothing". On 2026-11-30 you ruled readers-bofm a38: a camera-angle shift (Event Indexing Model: time, place, cause, intention, protagonist) **activates** a break grammar licenses and the guard passes, overriding a join-default. a38 keeps the May red line (never rescues a guard failure) but reverses "adds nothing" — under m14 (b) a licensed, guarded break that a join-default holds is exactly where an activating cue does work. a38 is built and switched off; a39 decides which sites ship.
**Recommendation:** confirm a38 as superseding the May demotion *in part*: camera angle may only activate (m27) and never rescues a §2.1 failure; the May memory is annotated, not deleted. **Cons:** reopens a channel you closed because it carried aesthetic reasoning; the new operationalisation (a new protagonist = a named subject not already in the sentence; pronouns never count) is mechanical, which is the safeguard.

### m44 — [2026-12-01] CLAUDE.md: three repairs the audit found (your file — not edited)
(a) **Standing default #2 requires a `Workflow` tool this environment does not have**; the m14 and m37 audits therefore ran as background `Agent` calls launched together, with receipts required — the shape #2 asks for, minus the tool. (b) **Over its budget by bytes:** 21,538 bytes in 91 lines (`feedback_lean_entry_points.md` sets ~150–200 lines, but the per-wake cost is bytes; long lines hide the size). (c) **Line 33 (standing default #8) names retired folders** — `v2-adjudicated/` → `v4-editorial/`, `v2/` → `v5-published/` (m42).
**Recommendation:** (a) reword #2 to "a `Workflow` script where the tool exists; otherwise one message launching the parallel `Agent` calls, each with required receipts"; (b) move the "Closed routes" detail and the repo map into an on-demand skill, leaving one-line pointers; (c) repoint line 33. **Cons:** (b) is the largest edit to the constitution since the 2026-06-28 split.


### m39 — [2026-11-30] A bare verb that names a new event in a narrative: tail or its own line?
m37 (c) makes a bare coordinated verb a tail. In narrative that also catches a distinct new act: Matt 21:39 `καὶ ἀπέκτειναν.` ("and killed him"), Matt 13:25 `καὶ ἀπῆλθεν.`, Gen 27:38 `וַיֵּבְךְּ`. Up to 181 GNT and 689 Tanakh lines stand alone like this today (auditor's upper bounds; 27 of 30 hand-checked held). Many are fine to join (Matt 14:20 "ate and were filled"). cross-corpus M1 says sequential distinct actions split.
**Recommendation:** a bare verb that is the same event or its result joins (be healed *and live*; ate *and were filled*); a bare verb naming a new event in a narrative sequence is in doubt → v3/v4, not a default join. **Cons:** a v3/v4 list of several hundred lines to work through.

### m40 — [2026-11-30] A single remnant with its own complement: may it stand?
m37 (b) says a single remnant never closes a line. Live Tanakh has up to ~975 such lines standing (upper bound), many of them full phrases in a list under one verb: Gen 45:8 `וּמֹשֵׁל בְּכָל־אֶרֶץ מִצְרָיִם` ("and ruler over all the land of Egypt"); and Mark 10:45 `καὶ δοῦναι τὴν ψυχὴν αὐτοῦ λύτρον ἀντὶ πολλῶν` is one remnant that is itself a clause.
**New evidence (readers-bofm a37, Stan-ruled, shipped `416b464`, 2026-11-30):** BoFM let a coordinated phrase carrying a clause of its own take its line (Mosiah 18:2 "Yea, concerning that which was to come, / and also concerning the resurrection of the dead, and the redemption of the people, which was to be brought to pass …"). Measured on the gold yardstick, **the broad form lost 10 gold verses to 0** — the gold keeps a clause that is only a tail on the last member joined (1 Ne 15:14, Mosiah 5:15); only the narrow form held (gold neutral): **both members carry a clause** (two parallel heavy members), never inside a subject whose verb is still to come. a37 needs m40 to be canon-conformant — until m40 is ruled, a §2.1 guard (forward closure) still forbids a line with no main predicate, and a per-corpus ruling cannot waive the guard.
**Recommendation (revised on that evidence):** a single remnant may stand only when it and its parallel member **each** carry their own clause or full complement — two parallel heavy members (Mosiah 18:2; a Gen 45:8-style list of full titled phrases); a remnant that is heavy only because a clause trails off its last member still joins (1 Ne 15:14), and a bare remnant (καὶ Ἕλληνι; γυμνός) still joins. Mark 10:45's infinitive clause is then a per-instance call. **Cons:** narrower than the first draft; Tanakh list lines whose members are not parallel-heavy would join.

### m41 — [2026-11-30] What does the edition print while a case waits for v3/v4?
m37 (e) and (f) send cases to v3/v4 (Rom 9:16, a whole sentence that fails the guard; quotes with no deictic coordinate). Today Rom 9:15b–17a sit on one line.
**Recommendation:** keep the current output until v3/v4 rules, and list every such case in the v3/v4 queue; never auto-change it either way. **Cons:** a known merge stays visible until it is adjudicated.

