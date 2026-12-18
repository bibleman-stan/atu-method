# Lessons

The capture buffer between a correction and a rule. Corrections land here as they
happen; **only a periodic audit promotes one into [[CLAUDE.md]] or a guard, and only
Stan ratifies.** That promotion step is the bearing — without it this file becomes
worry-beads, which is the documented failure mode of exactly this pattern.

Promoted entries move to [[CLAUDE.md]], a guard in `5-machinery/hooks/`, or a check in `5-machinery/scripts/`, and are struck through
here with the date and destination.

**A lesson that recurs after it was promoted to prose is promoted next time to a check, never to more prose** (m137, Stan 2026-12-05). The evidence: standing default #7 was read every turn from 2026-08-09 and did not stop four recurrences; the promotions that held are the ones that became checks.

**Promotion audit run 2026-08-09** — the first time this loop has fired in the
program's history. Five captures became **two amendments, no new numbered rules**,
per the schema-budget principle that a constitution should compound discipline
without compounding length. Stan can veto either; both are behavioural rules
about my conduct, tightening existing defaults, and neither makes a scope or
precedence claim about the methodology.

| Captured | Disposition |
|---|---|
| proxy-trust · don't propose what was tried · don't architect uninventoried | **→ Standing default #7**, scope generalised from code-paths to *any artifact claim*. Displaces the old code-path-only wording. **Three captures, one amendment, net zero new rules.** |
| a detector is a claim | **→ Standing default #6**, new clause. Displaces nothing. Reference implementation `5-machinery/scripts/decision_log.py --calibrate`. |
| write the thing, not about the thing | **NOT promoted to prose — made mechanical instead.** `loop_health.py check_lessons()` now warns when captures accumulate unpromoted, which is the specific form this failure took. A rule with no trigger is a rule nobody applies. |

---

## Promoted

- ~~**[2026-12-02] / [2026-12-05] A definition or ruling stated from recall**~~ → **mechanism** (m137): `5-machinery/hooks/canon_claim_check.py`. Narrow by measurement: a read-check catches only recall, and three of the four instances were misreadings after a read, so it flags only negative canon claims whose subject no recent framework search touched (10 fires in 2,715 messages on the calibration transcript, the cleft message among them). Warning week from 2026-12-06, then the blocking decision.
- ~~**[2026-08-09] Proxy-trust — verify the artifact, never a stand-in**~~ → CLAUDE.md #7, 2026-08-09
- ~~**[2026-08-09] Do not propose what the repo has already tried**~~ → CLAUDE.md #7 (same amendment), 2026-08-09
- ~~**[2026-08-09] Do not architect from an uninventoried system**~~ → CLAUDE.md #7 (same amendment), 2026-08-09
- ~~**[2026-08-09] A detector is a claim — assert both poles in the script**~~ → CLAUDE.md #6, 2026-08-09
- ~~**[2026-08-09] Write the thing, not about the thing**~~ → `loop_health.py check_lessons()`, 2026-08-09
- ~~**[2026-08-11] A zero from an uncalibrated probe is not evidence of absence**~~ → CLAUDE.md #6 (one clause), 2026-11-30, decision m23
- ~~**[2026-08-09] I built a detector after promoting "calibrate detectors" — and did not calibrate it**~~ → mechanism: the scheduled health run tests every checker first (m21), 2026-11-30, decision m25
- ~~**[2026-08-09] The COUNTS-HEADLINE gate reads a year as a count**~~ → fixed in the hook with both poles, 2026-11-30, decision m26
- ~~**[2026-08-09] A multi-path `git add` fails atomically**~~ → **retired, not promoted** (one occurrence; the habit is practised), 2026-11-30, decision m24
- ~~**[2026-11-30] Editing a live guard piece by piece locked out its own repair**~~ → **mechanism**, same day, at Stan's request (*"write a skill or hook or something so you stop making the same mistakes?"*): `5-machinery/hooks/session_pitfalls.py` P4 refuses in-place edits of any guard file and points to `5-machinery/scripts/swap_guard.py` (compile → self-test → backup → one-step swap). The same hook blocks the day's three repeated PowerShell traps: P1 BOM-writing `-Encoding utf8`, P2 JSON piped into Python, P3 `gh run watch` fed from `ConvertFrom-Json`. Self-test 13/13; live probe refused; registered with the weekly health run (m25).
- ~~**[2026-11-30] A stated blocker is a claim — test it before scheduling around it**~~ → CLAUDE.md #7 (one clause), 2026-12-02, decision m63. Incident: six review agents stopped on a usage-limit error naming a 1 pm reset; I scheduled their resume and told Stan to wait while requests were plainly going through (Stan: *"the fact we're talking should have clued you in"*); resuming immediately worked.
- ~~**[2026-11-30] A one-folder search became "not on disk", and Stan paid for it**~~ → CLAUDE.md #2 (one clause), 2026-12-02, decision m64; mechanism `5-machinery/scripts/find_reference.py` (built 2026-11-30, 19 shelves, calibrated on BDF and Quirk). Incident: three review agents searched only `atu-nlp-wiki/raw/`, reported no Greek or Latin grammar on disk, and I relayed it into m32; BDF, Wallace, Robertson and Porter were in `work/koine-greek/raw/`, Runge in Dropbox (Stan: *"this is very tedious if they're already there and you were just lazy"*).

---

## Open — captured, not yet promoted

*(none)*

---

## Archive — the captures behind the 2026-08-09 promotions

### [2026-08-09] Proxy-trust — verify the artifact, never a stand-in for it

Four of five errors in one session shared one cause: trusting a proxy instead of
the artifact. A shell loop's `echo` instead of `git log`. A grep over prose
instead of the structured field sitting right there. A written command instead of
a run one. My reading of an instruction instead of naming that it had two
readings.

**Candidate rule:** any state-claim about disk, git, or a live site requires a
fresh in-turn read of the artifact itself.

### [2026-08-09] A detector is a claim — assert both poles *in* the script

Four miscalibrated detectors in one day. The wikilink checker reported 0 while
the editor flagged links. The link-density metric penalised the comparator's link
style, inverting the conclusion. A USFM scan "found" 28,829 markers that were
`\n` and `\f` regex escapes matching newlines. And an audit dispatched to enforce
this very discipline reproduced that last one.

**Candidate rule:** no checker may report unless a known-good it must find and a
known-bad it must not are asserted in the file and pass. Implemented in
`5-machinery/scripts/decision_log.py`; not yet general.

### [2026-08-09] Do not propose what the repo has already tried

I proposed cross-corpus rule porting as "the single most informative experiment
available." It was run 2026-05-30 and failed — cardinality 44.1% → 44.7%, mean
Jaccard 0.6958 → 0.6879 — and recorded in [[1-method/binding-rules-lxx.md|binding-rules-lxx.md]], a file the
proposal cited and I had not read to the end.

**Candidate rule:** before proposing an experiment, grep the canon for its name.

### [2026-08-09] Do not architect from an uninventoried system

[[4-process/records/master-proposal-rebuild.md|master-proposal-rebuild.md]] was withdrawn with eight false inventory claims,
including measuring HTML renderers and calling them rule code, and proposing to
design a spec system that already exists — 62 YAML specs plus `spec_runner.py`.

**Candidate rule:** an architecture claim about a component requires opening that
component in the same turn.

### [2026-08-09] Write the thing, not about the thing

Seven documents discussed "the decision record." Zero implemented one, until Stan
pointed out he had asked for exactly that days earlier.

**Candidate rule:** when a component has been described twice without being built,
the next turn builds the smallest working version.

---

## Archive — the captures ruled in the 2026-11-30 sitting (m23–m26), and the same day's guard-editing capture

### [2026-11-30] Editing a live guard piece by piece locked out its own repair

Applying m26 (the COUNTS-HEADLINE year fix) to `~/.claude/hooks/_check_bash_discipline_biblical.py` as three separate `Edit` calls: the second landed and the third had not, leaving a `break` outside its loop — a syntax error. That file is the **PreToolUse guard on Edit and Write**, so from that moment every `Edit` and `Write` was blocked by the guard's own crash, including the edit that would have fixed it. Recovered only because the PowerShell tool was not guarded: an exact-anchor script, a compile check, then the hook's self-test (5/5) and a pass-through smoke test.

This is meta-wiki's recorded failure, verbatim: *"A mechanism can block… the repair of its own defect"* (`policy-without-mechanism.md:77`; its fix #79 is **stage and swap**). The audit that recommended against adopting meta-wiki's guard machinery cited exactly this risk — and the same session then reproduced it while editing a guard it *already had*.

**Candidate guard:** never edit a live guard in place in more than one step. Write the whole new version to a staging copy, compile-check and self-test the copy, then swap it in with one operation (and keep the old file to swap back).

### [2026-08-11] A zero from an uncalibrated probe is not evidence of absence

The promoted rule says *"when a scan says most of the corpus is broken, suspect the scan."* **The mirror image is the one that actually bit, six times in one session: when a scan says nothing is there, suspect the scan.** A false positive announces itself — there is output to inspect and it looks wrong. A false negative produces an empty result that reads exactly like a clean finding, so nothing prompts a second look.

Every instance was an ad-hoc `grep`/`python -c` typed in conversation, and each one's zero went straight into a claim:

| Probe | Reported | Actual | Defect |
|---|---|---|---|
| `grep ' cltype='` across macula-greek | attribute exists nowhere, in any format | **461** in `SBLGNT/nodes/` | case — it is `ClType` |
| `grep -oE "py -3 …"` over hook files | bofm has no stale paths | **2** stale calls | bofm spells it `python3` |
| phrase-span count in `hardy_phrase_index` | 0 spans | **1,109** spans | walked the wrong nesting level |
| absolute-path grep in `settings.json` | 0 machine paths | **6** | over-escaped the pattern |
| tier survey for `3-project` | atu-method missing a tier | complete | it is named `3-implementation` |
| `grep -ci 'hardy'` over tracked files | 3 PDFs leaked | **0** PDFs | matched unrelated filenames |

**The sharpest one is the `settings.json` case, because the evidence was already on screen.** The diff I had just read showed `C:\Users\bibleman\...` in the file. My grep then said zero machine paths, and I printed it. **When a probe contradicts an artifact I have already seen, the probe is wrong — not the artifact.** That should be automatic and it was not.

The `cltype` one cost the most. A single case-insensitive retry reversed a conclusion I had already stated twice, and had I not retried, the standing recommendation would have been to substitute Nestle 1904 for SBLGNT — a text substitution, on a false premise, in the corpus the readers are built on.

**Why §6 did not prevent this.** §6 says a detector is a claim and must assert a known-good and a known-bad *in the script*. That rule is written for checkers under `5-machinery/`, and every one of the six failures above was a throwaway command that will never be a script. **The rule's principle covers them; its mechanism does not reach them.**

**Candidate guard, cheap enough to always do:** before believing a zero, run the same probe against a known-positive. `grep -c 'class=' file` before trusting `grep -c 'cltype=' file` returns nothing. If the control also returns zero, the probe is broken, not the corpus. For vocabulary I have not personally read, probe case-insensitively and for both plausible spellings first, then narrow.

**Two adjacent misses in the same session, same family — asserting without opening:**

- I reported a suite total as *"exactly the gate's expected baseline"* from recall of an earlier session. The baseline file said something else. The number was one `Read` away and I did not run it.
- A `git push` loop printed "pushed" for every repo because the `printf` did not check the push's exit code. One push had failed — rev-reader, which is on `master` with no remote. **Reporting success is a claim too, and mine was generated by the same script that was supposed to verify it.**

And one scope miss with a different shape: `git add -A data books` swept in **45** unrelated backup parse caches plus three modified READMEs. Caught only because I listed the staged set before committing. **`-A` over a directory is not a targeted stage; it is a bet that nothing else in that tree is dirty.**

### [2026-08-09] A multi-path `git add` fails atomically — and the commit still succeeds

`git add .gitignore private/README.md` staged **nothing**, because the README had
already been deleted from disk and git treats an unmatched pathspec as fatal for
the whole invocation. The subsequent `git commit` then captured only what a prior
`git rm --cached` had staged, `git push` succeeded, and my own output printed
"pushed". Every signal said done; the `.gitignore` change was not in `HEAD`.

Caught by chance — I ran `git show HEAD:.gitignore` while investigating something
else. **No check would have caught it**, which is the point.

**Candidate guard:** after any commit, diff the intended file list against
`git show --stat HEAD` and fail loudly on a mismatch. This is the mechanical form
of standing default #7 — the rule already covers it in principle and did not
prevent it in practice, because nothing enforced it.

### [2026-08-09] I built a detector after promoting "calibrate detectors" — and did not calibrate it

`check_private_tracked()` was written an hour after *"a detector is itself a
claim — calibrate before sweeping"* went into standing default #6. It flagged
five files as leaks. Three were; two were `!private/README.md` **negations** —
deliberate publication decisions the check would have had Stan reverse.

The miss was structural, not careless: `git check-ignore` silently skips tracked
paths unless `--no-index` is passed, so it returned nothing for the tracked files
and that reads exactly like *"no rule matches"*.

**What actually caught it** was Stan's instruction to go repo by repo, not the
rule I had just promoted. **Candidate guard:** a new checker may not be wired
into `loop_health.py` until it carries in-file pole assertions, the way
`decision_log.py` and `build_log.py` do. Remembering the rule demonstrably does
not produce the calibration.

### [2026-08-09] The COUNTS-HEADLINE gate reads a year as a count

The `Stop` discipline hook blocked an outgoing message for *"a bare integer 2023 not contextualized as a reference."* The integer was a **year** — "a 2023 transcript" — in a sentence that led with what changed, which is exactly what the rule asks for. The gate's own examples of valid context are "verse, chapter, line, word, file"; a four-digit year is not among them and so reads as a count.

**Why this is worth capturing rather than bypassing.** It is the first live test of standing default #6's new clause — *a detector is itself a claim* — and the gate fails it: no known-bad case asserts that a year must NOT trigger. Bypassing with `<!-- counts-ok: -->` would spend an override on a defect and leave it in place for every future message.

**Candidate fix:** exempt four-digit integers in `19xx`/`20xx` range, and integers immediately preceded or followed by a date-shaped token. Then assert both poles in the hook: a genuine count-headline must trigger; "a 2023 transcript" must not.

**Blast radius: hook.** Per the sequencing rule this is the tier that can block every session, so it gets fixed carefully and tested, not patched in passing. The hook also lives in `~/.claude/hooks/` — the global bucket — so the fix does not travel with the repo, which is the same defect already flagged for Gate 10.

### [2026-12-02] A definition stated to a sibling from recall, and wrong

While deciding Stan's Mosiah 18:10 target ("serve him and keep his commandments"), atu-method told readers-bofm that the m37 (c) shared-auxiliary bar already held it, because "bare" means "no auxiliary of its own; having an object doesn't matter." Framework §2.1 says the opposite: a bare coordinated verb has "no complement or adjunct of its own." readers-bofm quoted the line back. It also measured what the wrong reading would have done: join 89 Mosiah breaks, 18:23 among them, against Stan's objective of finer splits.

**Why it slipped past standing default #7:** the claim was about canon this repo owns and had cited all day, so it felt like knowledge rather than a claim about an artifact. The litmus test still applies: *if a sentence asserts what an artifact contains, open it this turn.* A canon term's definition is an artifact claim.

**What caught it:** a sibling session that implements the canon and checked the quote, not this repo. That is the lanes design working (atu-method implements, readers-bofm measures), but the check should not have depended on it.

### [2026-12-05] The 2026-12-02 lesson recurred three times in one session

Same class as the entry above: a claim about this repo's own canon, or about readers-bofm's code, stated to Stan or a sibling from memory.
- **Clefts "not ruled anywhere"** (ledger PARSE_IT_CLEFT, 0bce994, and a message to atu-nlp-wiki). FW-BAR-CLEFT has barred cutting a cleft all along. atu-nlp-wiki caught it (its be8285d); retracted in 6e796de.
- **The R-REL instruction** "a noun head + *of*" to readers-bofm. Its own check showed 28 genitive *of him / them that* repairs were right; the partitive-only guard replaced it.
- **"The length limit"**, said to Stan of the 35-syllable bound. FW-SIZE-OUTER calls it "a strong size pressure, not a law", and below it only weights act (FW-KEEP-CEIL, w114 (a)). Stan caught it.

**What this shows:** two lessons on one class, and standing default #7 already states the rule. The rule is not missing. What is missing is a check: every gate this repo runs reads files, and none reads an outgoing message. All four instances were caught by a reader (the wiki, readers-bofm, Stan), never by the machinery. Enforcement proposal: Pending-Decisions m137.

### [2026-12-07] A calibration that could not fail, because its exemption list only grew

readers-bofm's input-guard calibration demotes a failed fixture to a printed note while any unshipped switch is on, since a reach run under a new switch may legitimately move a fixture. The list it checked (`_batch_on`) also counted retired switches, which are constants and always on. From the first retirement onward, every publish run had a "switch on", so **no fixture failure could ever fail a build**. That is how merge e775b67 silently blinded two veto fixtures (Jacob 1:11, 1 Ne 4:35) that SEAM_BAR_NAMING_SCOPE turned into no-ops, while the release still built. readers-bofm found it while re-deriving fixtures (60f9536); fixed in 6c165fd: shipped switches never count, and the calibration first asserts that a planted failure raises.

**The class:** an escape hatch whose trigger set grows monotonically (here, a list the release train appends to on every retirement) ends up always open. The litmus extends default #6's "a zero is a claim too": a gate that has not failed in a long time must show that it *can* fail. Any check with a "demote to note when X" branch must assert in its own calibration that, in a normal run, X is false and a planted failure raises.

**What caught it:** readers-bofm's own fixture work, prompted by atu-method's "no-op notes are not allowed". Not a release check: the v5 diff and the live check see output, never whether a self-check still bites.

### [2026-12-17] Three gates that reported clean without looking, in one day

Three checks gave a clean answer they had not earned:
- **readers-bofm's udtools helper** looked for its validator at a path that does not exist inside a worktree and reported "0 errors". Every lever 2 record gated from a worktree had a vacuous pass. The re-check on main found today's records clean, but two older folds had each left a new level 3 error.
- **atu-method's own break comparator** split words on whitespace while the project's word identity counts a dash as its own token, so it reported four dash-junction verses as word changes. The supposed "anomaly" cost a trace.
- **A switch built for a class the engine already handled** (SEAM_W285_NOUN_PURPOSE): a full build and calibration before anyone measured that 0 sites would change.

**The class:** a check, or a build, whose premise is never tested before its result is trusted. This is default #6's "a zero is a claim too", widened to the PREMISE of a piece of work.

**The rules taken:**
- every gate asserts that its tool exists, and it must catch a planted failure before it reports (the udtools helper now refuses otherwise);
- a comparator uses the project's own identity normalization (lens_packet W);
- a builder's first step is the line-effect estimate, and it stops and reports before writing a switch that would move nothing (now in readers-bofm's builder briefs).

**What caught them:** readers-bofm's planted-error rerun, its trace of the four verses, and its builder's own estimate. All three were caught before any line moved.

### [2026-12-17] A gate designed from a model of the engine, twice in an hour

atu-method ruled the regeneration's input-break gate twice before a probe showed what the engine actually does:
- First, a bar check keyed to score() alone. score() is one stage of the engine's verdict, not all of it: a later pass (DIRECT_SPEECH) takes seams score() bars (Alma 45:16).
- Then a whole-layout agreement test ("would the engine break here with the break joined back"). The engine is built to rely on input breaks for clause seams, so that test blocked the corrected parse's ordinary clause breaks: the improvement the regeneration exists to deliver (25 of 42 verses).

**The class:** ruling a mechanism's design from a picture of the code rather than from a probe of it. That is standing default #7's "STOP signal", committed by the ruler, not a builder.

**The rule taken:** before ruling a gate over engine behaviour, ask for (or run) a probe over the actual population, here all 49 added breaks, and read its result first.

**What caught it:** readers-bofm's builder, which probed every added break and refused to build past a contradiction instead of forcing the rule.

### [2026-12-18] A ruling called a habit, and a review nobody held

Asked whether the ship order was sound, atu-method told Stan the one-at-a-time rule was "a working habit, not a ruling". It had grepped for the wrong phrases. The rule is m147 §1, Stan's own ruling, and the bundle atu-method then ordered amended it without saying so. The same look found that m147's one-week review (2026-12-13) was never held, though its tracking row had recorded the gap since 2026-12-15.

**The class:** a negative claim ("not a ruling") made from a search that could not have found the answer. This is standing default #6's "a zero is a claim too". A second class: a dated review written into a contract with nothing that fires on its date.

**The rule taken:** before calling a process rule a habit, read the contract that governs it (`4-process/bofm-release-train.md`) and grep the decision log by topic. This is now line 5 of the bofm-measurement-lane skill's ship-order block. m207 records the amendment. The missed review is m208.

**What caught it:** the turn after, when Stan asked for the changes to be logged and atu-method opened the workflow document to record them.

### [2026-12-18] The 82-hour hang, diagnosed twice wrong before a stack dump

`loop_health.py` read its stdin to the end of input (it doubles as the SessionStart hook, which sends a JSON payload). A hook closes stdin, but a command run inside a session can inherit a stdin that stays open and empty, and the read never returned. That is how a 2026-12-15 one-off ran for 82 hours, and how a 2026-12-18 commit stalled behind it.

- **First wrong diagnosis, given to Stan:** "piping its output hangs it". A timed probe refuted it: file, full pipe and early-closing pipe all finished in about 18 s.
- **Second, a wrong fix:** reading stdin on a thread with a timeout. A stack dump showed the main thread blocked in `git show`. On Windows, the thread's pending read on the shared pipe stalls every child that inherits stdin.
- **What worked:** a stack dump after a timeout (`faulthandler.dump_traceback_later`), then a reader that never leaves a read pending. It asks the pipe how many bytes are waiting, reads only those, and gives up after 3 s. It is calibrated in the script, and probed with an open empty stdin (23 s, no hang), an out-of-family hook payload held open (silent at once), and an in-family payload (reports).

**The rule taken:** for a hang, take a stack dump before proposing a cause. A cause inferred from when it happens ("only with a pipe") is a guess. Default #7's "observe, don't infer" applies to hangs too.

**Side find, and a second miss:** 18 orphaned grep watch processes from 2026-12-11 to 12-17 (atu-method first said 19). readers-bofm stopped its 17, and atu-method traced and stopped its own (a 2026-12-14 watch). Then atu-method told Stan none were left. It had checked only the grep half of each tail -f | grep pipeline, and 18 tail.exe were still running. readers-bofm found and stopped them under Stan's rule, typed in its session 2026-12-18: "someone has to take ownership for this; if you can't figure out what is going on, it gets stopped". Both sessions had left the last grep for the other to own. **Teeth:** loop_health's stray-process check stops orphaned shell utilities over an hour old (both pipeline halves; never bash or sh, which can carry a detached job) and fails on orphaned python. It is calibrated in the script and probed with a real orphaned tail -f.

### [2026-12-18] Optimizing the machine before the path: one verse took about 4 hours

Stan asked why a one-verse change took "80" minutes. An independent audit found the 80 was time left on a running publish; the real path was about 4 hours (about 65 min queued, 32 min of engine work thrown away, a full 2-hour rerun).
- atu-method's speed decisions that morning (m207, m209) ranked parallel cores first. They missed the plainest fact in the publisher: pins, holds and gold apply after the engine, so a pin change needs no engine run at all.
- The same night atu-method's own ruling added a 23-minute recheck to every publish.
- Of the speed-ups recorded, only bundling was live; the rest sat uncommitted in worktrees while being reported as decided.

**The rule taken:** before ranking speed-ups, trace one real change end to end from its timestamps (flag, queue, each stage, live). Rank by minutes on that path, not by what makes the machine faster in general. A decided speed-up is not a delivered one: say which it is.

**What caught it:** an audit agent briefed with paths and facts but not atu-method's conclusions (m214).

### [2026-12-18] A rule decided in the morning, not applied by the afternoon

m207 (1) made bundling the default at about 03:00. By afternoon atu-method had handed readers-bofm three jobs that each needed a full engine run (W300, w299, the frozen-calibration moves), each as its own item, without checking them against the rule. Stan had to ask whether to stop everything, and then why bundling hadn't been suggested. He had been clear; the failure was handling each item as it arrived instead of re-planning the queue.

**The rule taken:** the check runs at the hand-off, not from memory. The bofm-measurement-lane skill's ship-order block now opens with step 0: before handing over any full-run item, list what else is queued and bundle the ones whose verses don't overlap.
