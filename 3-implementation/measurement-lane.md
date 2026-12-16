# The measurement lane: who runs what for BoFM

**Ruling:** m189 (a), Stan 2026-12-13: *"let's adopt your suggestions and try to eliminate bottlenecks; make sure everything is well-documented"*. The decision-log row has the full text.
**Why:** readers-bofm's queue was the long pole. Much of it changed nothing in its repo or on the site; it ran committed code and reported counts. Lever 2 and the "such as:" parse class sat queued all day behind it.

## Who does what

| Kind of work | Who | Examples |
|---|---|---|
| **Changes** | readers-bofm | code and data edits; identity chains; ship gates; re-baselines; deploy. Stan's OK is typed in readers-bofm's own session. |
| **Read-only measurement on committed code** | atu-method | reach reports; gauge packs (FW-GAUGE); sweeps; determinism runs; TF 1.1's leak and reader gates; m186's hotspot detector, which atu-method now builds and runs read-only (amends m186's "readers-bofm: build") |
| **Proposals that end as a data patch** | atu-method proposes, readers-bofm applies | lever 2's parse adjudications. atu-method runs the trial and scoring and hands over a corrections file. readers-bofm applies it through `validate.py` and its own gates. |
| **Theory, grounding, how success is measured** | atu-nlp-wiki | unchanged (m51) |
| **Design gates and two-lens audits** | atu-method, with independent subagents for the lenses | unchanged |

Nothing is written to readers-bofm's repo except by readers-bofm. That is the m51 lane, and m189 leaves it standing.

## The procedure

1. **readers-bofm commits what is to be measured.** A measurement switch is committed default-off, so the edition is unchanged. readers-bofm names the commit. A patch that exists only in a scratch worktree cannot be measured elsewhere.
2. **atu-method exports that commit.**

   ```
   py -3 -I 5-machinery/scripts/bofm_measure_export.py export --repo <readers-bofm> --commit <sha> --root <BOFM_MEASURE_ROOT>
   ```

   - The tool checks itself on a throwaway repo before it runs, and refuses if that check fails.
   - It writes `git archive` of the commit to `<root>/<sha12>/`.
   - Inputs that git ignores are **linked**, never copied: a directory junction, or a hard link for a file. They are hashed into `MEASURE-MANIFEST.json`. The default list is in the script: lever 2's `data/parses/audit/`, `6-stan-edits/`, Parry, `v1-clauses`, the Skousen break files, the v0 text, `parry_index.json`, `parallel_index.json` and `lds-scriptures.txt`.
   - It refuses to link a tracked path, a root inside the repo, or a root inside a synced folder (Dropbox, OneDrive and the like). A sync client could upload what the links point to, and Skousen's line data stays local.
   - Every link is checked before anything is written, so a refusal leaves nothing behind.
   - The manifest records the atu-method commit, and whether atu-method had uncommitted changes, because the engine imports atu-method's shared code.
3. **Run from the export, with readers-bofm's interpreter.**
   - Use `<readers-bofm>/.venv/Scripts/python.exe`, with `PYTHONPATH=<atu-method>`.
   - Engine runs use `-B -s -P` with `PYTHONHASHSEED=0`. `-I` would ignore the seed; see `2-evidence/tf-1-1-engine-edit-gate-2026-12-13.md`.
   - Analysis scripts that read the outputs use `py -3 -I`.
   - Outputs go inside the export or to the private reviews folder, never to readers-bofm.
4. **Verify, then report.** `bofm_measure_export.py verify --dir <root>/<sha12>` must pass after the run: every linked input is unchanged. The report names:
   - the readers-bofm commit;
   - the atu-method commit and its uncommitted-changes flag;
   - every flag and seed;
   - the manifest's hash.
5. **Remove** with `bofm_measure_export.py remove --dir <root>/<sha12>`. It unlinks every link first, then deletes. Never delete an export with a plain recursive delete; it holds links into readers-bofm.

## Rules every measurement keeps

- **A validator baseline rise from a ruled ship is re-set without asking Stan** (readers-bofm a99, decision log 2c72c25; Stan 2026-12-16: "is a99 really even a question? it seems like a clown question"). Three conditions:
  - readers-bofm's set-diff (violation_diff.py over every validator) puts every new violation inside the ship's reviewed reach;
  - atu-method has read the list and sampled the records against the reviewed layouts;
  - the list is saved privately.

  **atu-method's read is the gate.** It says either "all intended" or which verses to pull. A rise outside a ruled reach still goes to Stan. First use: a93 (3498150), where 104 new violations, all inside the w319 reach, were read as w332 (a) / w319 (b) layouts seen through validators that still encode the withdrawn joins.

- **A switch's reach of record is a test-publish diff, flags on vs off** (2026-12-14). seam_sim alone misses post-hold steps that import its helpers: SEAM_W115C reached Alma 10:17 through w218's renaming class, which no engine run showed (readers-bofm, a83's test publish). The engine run stays for the lenses' line-by-line reading; the reach Stan is shown comes from `publish_edition --dry-run` with the flags on, against the same with them off.

- **Calibrate in the script.** A must-find and a must-not are asserted before the measurement reports. A tool that fails its calibration reports nothing (standing default 6).
- **Where results go.**
  - Counts may go to atu-method's `2-evidence/` and to the wiki.
  - The private reviews folder takes only: verse keys from the pin, hold and override lists; anything derived from Skousen's or Parry's line data; and anything from licensed material. Never their break positions, in any public file (readers-bofm `CLAUDE.md`).
  - The 2013/2020 LDS text is consult-only and never copied out.
- **Licensed material is read where it already lives.** Lever 2's trials read PPCHE-derived gold and batches from Stan's private substrate folder. The trial script names that folder itself; it is outside every repo and happens to sit in a synced folder. It is read by path, never linked into an export and never copied. Only counts leave it (the licensed-material rule). The synced-root refusal guards against *placing* links into a synced folder. It does not forbid reading a source that is already kept there.
- **The deciding gates stay with readers-bofm.** atu-method's measurement can recommend a change. Only readers-bofm's identity chain and ship gate, with Stan's typed OK, can ship it.

## What moved on 2026-12-13

- **To atu-method:**
  - the per-item reach of m88's carry-over (FW-ACT's six kinds), once readers-bofm builds and commits its switches default-off. No carry-over code exists in the committed engine yet. Items 1–4 and 6 are new code; item 5, describing relatives, is SEAM_A1_DESC under m188 (a);
  - FW-GAUGE packs;
  - TF 1.1's leak and reader gates;
  - m186's hotspot detector, phases 1 and 2;
  - lever 2's open work.
    - Already done: C5 and C6a ran on the Book of Mormon on 2026-12-12. Stan judged C6a's blind slice, and the complement-wh candidates passed two audit rounds (m168–m173; `2-evidence/c5c6a-bom-run-results-and-slice-protocol-2026-12-12.md`).
    - Open:
      - none for lever 2 C7 (PPCEME): it was built (readers-bofm c56-bom bffc63e) and run on 2026-12-11, and FAILED m115's gate on NT (16 : 22, private score file of the 2026-12-11 run). w298 (a) keeps it provisional and query-only with no Book of Mormon run; whether a redesign is a new class or a re-tune m115 drops is pending m202 (corrected 2026-12-15);
      - the relative-that class brief (m171's second class);
      - C5's optional judging sitting.
    - readers-bofm corrected its ledger (d3b3018, reported 2026-12-13): C5_NOT_BUILT is closed, and the trial line now names C7 only.
    - **Where lever 2's BoFM code lives:** readers-bofm branch `c56-bom` (not on main; tip 3f5608a when reported), under `5-machinery/scripts/ppche/`: `lever2_bofm_c56_pilot.py` (C5/C6a question builder and run stages), `lever2_bofm_c56_slice.py` (slice cards) with its scorer and self-test, plus the audit-package, brief and relabel scripts. Export that branch's commit, not main. Run outputs and the silver correction log are in the private reviews folder, `c5c6a-bom-design-2026-12-12/`.
    - atu-method writes the C7 builder against readers-bofm's committed `ppche/lever2_trial.py` and the c56 builders, through the §7.3 design gate before code;
  - the "such as:" parse-class diagnosis.
- **Stays in flight at readers-bofm, finished there:** the describing part's ship gate (m188 (a)), and provenance v2's design and build. These are changes, or already running. Done 2026-12-13 (readers-bofm's report): a1np8gr2 differs from a1np8f only at the probe's one verse; a1np8h moves 0 verse-bands and relabels 190 oral and 160 silent records from S-a to M88, so the ship gate is a label-only commit.

## The ship list (m190)

Stan, 2026-12-13: readers-bofm should be *"largely/mostly doing things moving the website forward toward cleaner/better breaks"*, and atu-method, with the wiki where theory is in question, does the heavy lifting on theory, scholarship and mechanisms.

**How the work divides:**
- **atu-method** prepares each ship: the switch's reach from an export, oral and silent; a check that the switch does what its ruling says and nothing more (ruling → framework text → source, with gaps sent to the wiki); and the gauge where one applies. It hands readers-bofm one ranked list.
- **readers-bofm** works down the list: identity chain, ship gate with Stan's typed OK, deploy. It does not re-measure what the list already carries. Site-neutral script alignments (audit grades, ledger lines) ride along in its next commit instead of being tasks of their own.
- **Success** is measured by whether the published edition's breaks change, not by commits.

**The queue, from loop_health on 2026-12-13:**
- 17 ruled switches are still off, so their rulings are not live: SEAM_BAR_CPREP, SEAM_BAR_SHNAME, SEAM_EVEN_SLOT, SEAM_EXCEPT_BUT, SEAM_FRAME_ON_LINE, SEAM_FROM_OBJ, SEAM_G1_NP, SEAM_LEAD_ON, SEAM_M119_BECAUSE, SEAM_M122_WHOLE, SEAM_W108, SEAM_W108B, SEAM_W115C, SEAM_W121, SEAM_W130, SEAM_W144, SEAM_W157.
- 4 switches have shipped but their flags are not retired (m147 (4)): SEAM_COP_OUTSIDE, SEAM_FJ_VETO_FRAME_ONLY, SEAM_W172, SEAM_W176_TWO_FRAMES.
- The first export for the list is readers-bofm 241c830.

**Grounding status of the 17, from the wiki (2026-12-13; checked against its queue, its weak-ground register and the decision-log rows, not a full canon sweep):**
- *Ready on the wiki side (no open entry), measured first:* SEAM_EVEN_SLOT (w53, w147 (a); the code's "stay excluded until the wiki rules" exclusion can be lifted, since w147 (a) is ruled); SEAM_W130 (w130, w122 (a)); SEAM_W144 (w144 (a)); SEAM_W157 (w157 (b), a join weight, not a bar); SEAM_W115C (w115 (c2)); SEAM_G1_NP (FW-ADDRESS, m105); SEAM_M122_WHOLE (m122, a21, w285); SEAM_M119_BECAUSE (m119); SEAM_BAR_CPREP and SEAM_BAR_SHNAME (FW-BAR-COMP, FW-BAR-NP; nothing changes below the bound); SEAM_EXCEPT_BUT and SEAM_LEAD_ON (parse repairs).
- *Grounding open, ranked last:*
  - SEAM_W121 (w121 (b)): its join weight rests on Croft 1995, which w133 (a) left out. Before it ships, check that it does not still release long clauses, which w282 (a) withdrew.
  - SEAM_FRAME_ON_LINE: w282 (a)'s speech-frame bar, which rests on a ruling alone (w308, waiting).
  - SEAM_W108: the extraposed-subject bar is contested in the register.
  - SEAM_FROM_OBJ (w112 (e)): the class is grounded, its force as a bar is not (FW-BASIS, w65 (a); w308's territory).
  - SEAM_W108B (w108 (b) (2)): contested, but as built it releases only at Alma 41:2.
- The wiki re-grounds W121 (Croft under w133 (a)) and the force of the *from*-phrase bar as its next work.
- **Re-grounding results (wiki 28d5ae1, `admin/regrounding-2026-12-13/report.md`):**
  - W121: a *required* content clause stays with its verb on w254 and w260 (CGEL p.221), with Croft as agreeing speech evidence only. Still open: whether every speech, thought and knowledge verb's clause is required (w260 not yet applied verb by verb). The wiki tests that next.
  - FROM_OBJ: an obligatory *from*-phrase is awaited, so w254 bars the break. An optional one is a bar on w112 alone, and is now on w308's list (waiting on Stan). The wiki's suggested reading, a bar for obligatory and a strong join weight for optional, changes the rule's force, so it is a ruling. The framework stays as it is until w308 is ruled. atu-method supplies the switch's reach to w308, by side of the outer bound.

**The reach run (readers-bofm's own commands, 2026-12-13):**
- Engine: `seam_sim.py <out_dir>`. Shipped switches are the defaults in `edition-flags.json`, and environment variables override them (`edition_flags.apply()`).
- Environment: `PYTHONPATH=<atu-method>`, `PYTHONIOENCODING=utf-8`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONHASHSEED=0`. Unset `BOFM_V0_CACHE_DIR` and every `SEAM_*` not under test. Run from the export root with readers-bofm's `.venv` python, `-B -s -P`, logging to `<out>.log`.
- Reach is two runs, the switch off and then on, with nothing else changed.
- `reach_counts.py <off> <on> "<label>" <private.tsv>` counts the moved lines. It counts line starts in words (`--` is its own word) and classes each change against `final-pins.json`, `held-lines.json` and `overrides.json`.
- `cmp_runs.py <A> <B>` is the equality check: `.txt` byte for byte, `.json` as data with lists sorted.
- Both scripts are read from the private reviews folder, by path.
- A switch that exists only in a worktree cannot be measured; readers-bofm ports it onto HEAD default-off and names the commit.

**Owed by atu-method (2026-12-14):** a87 (Stan, readers-bofm: "newer ruling wins") needs a mechanism: where a `v4-editorial/overrides.json` line disagrees with a later numbered ruling that reaches its verse, the ruling's layout goes through (m191). Design it — each override's date or ruling basis checked against the later rulings — and take it through the §7.3 audit before code. Until it exists, readers-bofm releases conflicts one at a time as found (Alma 5:3 first).

## Checked so far

- The export tool's calibration passes.
- A real export of readers-bofm `acd84ff` linked 9 gitignored inputs; it was removed with `remove` on 2026-12-13. The export of `241c830` linked 9 inputs with 0 missing.
- The engine (`seam_sim`) imports from the export under readers-bofm's interpreter.
- `verify` showed the linked inputs unchanged afterwards.
- Full engine runs from the export of `241c830` have been done: a baseline plus one run per switch for the 12 grounded switches (m190 round 1, `2-evidence/m190-ship-list-2026-12-13.md`). 115 files each, calibrations passing, and `verify` ok afterwards.

## The UD class queue (atu-nlp-wiki `admin/ud-program.md` item 5; atu-method orders it)

Status on 2026-12-13, from readers-bofm's git log and `readers-bofm/Open-Work.md` l.323-348: **no class has been repaired in the parse data** (`v0-cache`). Two are worked around inside the engine: where-relatives by `SEAM_WHERE_REL`'s re-attachment (readers-bofm aec4f87, shipped for eight verses in 45aed16), and reason *for* read by its role, not its tag (a36, 3953a1a). The wiki's watch reads NEVER, which is correct.

Order, with the reason for each place. A fix belongs in the parse, not the engine, because every rule and the TF data then see the same tree:
1. **Where-relatives:** one rule decides (mode (a)). Move `SEAM_WHERE_REL`'s re-attachment into a deterministic repair at load (`parse_repair.py`, beside WO_CLAUSE), with the must-finds and must-nots already in Open-Work l.335-337, then retire the engine switch's own re-attachment. Cheapest, and it already has its gate.
2. **The misattached appositive *that*** (w96's eight plus one; Open-Work l.338-342): judgment per case, so two line-blind lever-2 readers into `v0-cache` with the `validate.py` gate. Small, and its readers' list exists.
3. **Correlatives** (CORRELATIVE_FAMILY_MISPARSE; Open-Work l.332-334): the largest class (inasmuch as 0/31 recalled, as much as 1/8, according as 2/20), but the candidate list is still owed and every case needs two readers. readers-bofm builds the candidate list first. atu-method then measures the published breaks it touches before the readers start.
4. ***for* read as ADP** (two verses) and **a PP on the verb's noun** (one verse): too small to rank on reach, so they go into the lever-2 queue next to the C5-C7 trial.
5. **Added 2026-12-14, from the w320 switch's audits** (readers-bofm 02f55c6):
   - **A one-word adverb set off by commas between a subject and a participle aside, attached to the participle instead of the main verb** (Alma 19:31 *immediately*, Alma 43:23 *also*; Alma 56:29's *thus* has the same attachment but reads with the participle). Judgment per case, since only the commas tell them apart and no rule may key on them: two line-blind lever-2 readers. Until repaired, both verses are held from w320.
   - **A left-dislocated subject the parse does not hang as dislocated** (Mosiah 20:3 *the priests of king Noah*, resumed by *they*, not hung on the main verb at all; Mosiah 7:21 *Zeniff*, made a second nsubj beside the resumptive *he*). One class: a topic taken up again by a pronoun should be `dislocated`. Two subjects on one predicate is the detectable sign. w320's shape (ii) cannot see these; W324 already reads 7:21 right through its two-subject test.
   - **Coordination attachments found by the w322 audit** (readers-bofm 5ebbb7b): a postmodifier shared by both conjoins hung on the second only (3 Ne 19:25 *the countenance and also the garments of Jesus*); a recipient conjoin hung on the object rather than the indirect object (Alma 31:32 *give unto me success, and also my fellow laborers*); a verb's adverbial hung as the conjoin's postmodifier (Alma 18:35 *according to my faith*). Judgment per case: two lever-2 readers. Held from w322 until repaired.
   - **A fold candidate, not a defect:** BOFM-R-CMP's runtime repair makes *that* the mark in Alma 36:30; it belongs in v0-cache with the next fold.

Item 1 is done: the where-relative repair is in v0-cache's correction ledger (readers-bofm 696d575, 2026-12-14; identity 0 differ), and the engine-time re-attachment is retired.

The order is by cost and readiness, because per-class reach on the published breaks has not been measured. atu-method measures it from an export once each class's candidate list exists, and re-orders if the reach says otherwise.

## The incident behind the root rules (2026-12-13)

The first real export pointed at a folder inside Dropbox, and it refused partway, on a link to a tracked file. By then seven links into readers-bofm's gitignored inputs had existed for a few seconds inside the synced folder:
- six directory junctions: `data/parses/audit`, `6-stan-edits`, Parry, `v1-clauses`, the Skousen break files and the v0 text;
- one hard link, to `data/parry_index.json`.

The clean-up deleted the partial export without following the junctions. Every linked folder still held its files. `v1-clauses` was already empty: its folder was last written 2026-11-30.

**What may have reached Dropbox:**
- A hard link is the file itself, so Dropbox saw `parry_index.json` as an ordinary file and may have uploaded it. The public code tree extracted there is harmless.
- Whether the client followed the junctions cannot be checked from here.
- Where to look: Stan's Dropbox deleted-files view for the folder `bom-reader-private/measure/acd84ff0fd5b`. If `parry_index.json` or any Skousen file appears there, delete it permanently.

The tool was then changed so that this cannot recur:
- every link is checked before anything is written;
- a synced root is refused;
- `remove` unlinks before it deletes.
