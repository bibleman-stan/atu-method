# Provenance — framework.md slice 5 (old lines 451-563), v3 (repair pass, 2026-12-11)

The old slice carries **no {FW-...} tag** (grep of lines 451-563 for `\{FW-` returned nothing; the only ruling ID in it is m34, line 456). Entries are keyed by section. Each holds (1) CITE/WHEN lines, (2) the Decision-Log row text the cite rests on (pasted, read 2026-12-11, truncated at ~500 characters where long), (3) old text removed or replaced, VERBATIM, with its old line number. The draft cites two tags from elsewhere in the file ({FW-REL-BIND} line 289, {FW-BASIS} line 214); their provenance belongs to the slices that hold them.

Types (repair C1): STAN only where the row says Stan ruled or quotes his ruling; LLM (atu-method, date) or LLM (delegated, date) where the row says so. v2 copies: `provenance-v2.md`.

---

## §3 v5 — Published edition (old 456)

CITE: STAN m34 (b) (folder rename by role) | WHEN: 2026-11-30
Row (atu-method Decision-Log): `| **m34** | 2026-11-30 | **(a) now, then (b)** (Stan: *"fine, we'll do a and then b once we're sure we're good"*): renumber the pipeline stages v0 source · v1 parse / clause atoms · v2 binding rules (was v1.5) · v3 LLM adjudication, optional (was v2) · v4 editorial review (was v3) · v5 published edition — in the documents first; then rename the deployed folders by role (never a stage number) as one cross-repo move once (a) is proven sound.`

No text moved.

## §3 v4 tail (old 452)

CITE: UNCITED | WHEN: not stated

No text moved.

## §4 Per-corpus instantiation (old 460-467)

CITE: STAN w66 (3) (HEB-B6's casus-pendens **bind** retires; TNK-JM156 becomes a strong split **weight**) | WHEN: 2026-12-03
Row (wiki Decision-Log): `| **w66** | 2026-12-03 | **Origin:** *Claude's recommendations, ruled by Stan* (Stan: "for w66, we'll go w/your recs"); … (3) **b**: HEB-B6's casus-pendens bind retires; TNK-JM156 becomes a strong split weight (Joüon-2006 pp.551, 554; Waltke–O'Connor p.77; Wickes-1887 vol. 2 p.59). …`
CITE: STAN w66 (4) — HEB-B5 **narrows** to "*wayhi* never stands alone", a **default** | WHEN: 2026-12-03
Row (wiki, w66): `(4) **b**: HEB-B5 narrows to "*wayhi* never stands alone", a default (Wickes vol. 2 p.37); the frame-to-main-clause seam is weighed, as w54 does for English.`
v4 note (wiki meaning check): w66 (3) covers HEB-B6 only; HEB-B4's removal is cited to binding-rules-hebrew.md, not to w66.
CITE: LLM (atu-method, 2026-12-11) — HEB-B4 "removed": binding-rules-hebrew.md line 3 ("Catalog of the 14 numbered mechanical binding rules (13 live; HEB-B4 removed)") | WHEN: not stated in that file
CITE: LLM (atu-wiki accuracy finding, revision-notes B, 2026-12-11): "Hebrew: 14 numbered, HEB-B4 removed, HEB-B6 retired (w66 (3)), so 12 in force; pilot scripts live in readers-tanakh, not atu-method; directives/replies/ does not exist". Re-verified 2026-12-11: `find` lists `readers-tanakh/2-evidence/atu-pilot-mechanical-first/{pilot_config.py, v1_extract_clauses.py, v1_5_apply_bindings.py, v3_compare.py}`; `directives/replies` exists only under `_archive/2026-05-19-pre-unification/` of readers-tanakh, readers-gnt and readers-bofm (plus readers-bofm worktree copies); calibrated: the same `find` located `atu-pilot-mechanical-first` | WHEN: 2026-12-11
CITE: UNCITED for the data layer, "validated" and "Currently validated" | WHEN: not stated

Replaced text, verbatim (old 463-465):
> 2. **Binding-rule catalog**: language-specific (Hebrew HEB-B1–HEB-B14 validated; Greek / EME / Latin TODO)
> 3. **Pipeline scripts**: chapter-parametric `pilot_config.py` + `v1_extract` + `v1_5_apply_bindings` + `v3_compare`
> 4. **Editorial review surface**: per-batch review file in `directives/replies/`

## §5 Validation status (old 471-482)

CITE: UNCITED (measurements with no author, session or date in the text) | WHEN: not stated
CITE: STAN w66 (3) — the correction "as tested (14 rules)" | WHEN: 2026-12-03 (row above)
CITE: LLM `[ours]` (Claude, 2026-12-11) — "the test predates w66 (3)": `git log --follow -S "Lev 11 (v.1-12)"` / `-S "14-rule mechanical layer"` → 1d10aa2, 2026-05-18, "docs: mechanical-first rewrite" (confirmed by the added-rule checker) | WHEN: 2026-12-11 (analysis); 2026-05-18 (table)

Replaced text, verbatim (old 480, last sentence):
> **The 14-rule mechanical layer produces ATU drafts requiring 5-25% editorial absorption depending on genre.**

Reworded, verbatim (old 482; v3 restores "consulted as" and drops v2's "only"):
> **Lexham Discourse Hebrew Bible (LDHB)** is consulted as a calibration reference; the pipeline does not depend on it at runtime. See [`methodology-position.md`](../4-process/methodology-position.md) for the "Lexham-consulted but not utilized" framing.

## §6 Known gaps (old 486-492)

Gap 3 (old text restored in v3; the canon it now sits beside is quoted, and the conflict is marked NEEDS-RULING):
CITE: UNCITED — the old gap-3 text itself, including "(Stan's editorial choice)", which names Stan with no ruling ID or date (not converted into a citation) | WHEN: not stated
CITE: SCHOLARSHIP via {FW-REL-BIND} (framework.md line 289): Quirk et al. 1985, §17.22, p. 1258; Joüon–Muraoka §158a, p. 557 ("of two kinds, limiting and non-limiting", and אֲשֶׁר introduces both) — the restrictive-relative **bind**, and its release "only when neither line would then carry a constituent of the other's phrase" | WHEN: Quirk 1985; Joüon–Muraoka year not stated in the old text
CITE: STAN w66 (6) — the restrictive-relative bind "stay[s] a **bar** for now" | WHEN: 2026-12-03
Row (wiki): `| **w66** | 2026-12-03 | … (6) **a**: the restrictive-relative bind (a48, w47) and the subject bar (m105) stay bars for now; both are tested in the gold pilot against Chafe-1994 pp.100, 293, Quirk pp.1258, 1358 and Skousen. …`
CITE: STAN w87 (b) — a clause-final relative is a **seam** whose pull rises with line length | WHEN: 2026-12-04; amends w47 (date not stated) and w66 (6) (2026-12-03)
Row (wiki): `| **w87** | 2026-12-04 | **Origin:** *Claude's proposal, ruled by Stan* (Stan: "W87 b"), from Stan's flag on 1 Ne 3:12. **Ruled (b):** a relative clause that ends its clause is a seam whose pull rises with line length, sized against Skousen (w85); a describing relative leans toward a break, a defining one toward a join, more weakly as the line grows; a relative inside its clause (before the verb) stays barred (Croft). Amends w47 and w66 (6), …`
CITE: LLM (delegated, 2026-12-10) w206 — "w87 (b) … is the relative rule for the book" (framework.md line 81) | WHEN: 2026-12-10
Row (wiki): `| **w206** | 2026-12-10 | **Origin:** *Stan's delegation.* Stan (atu-nlp-wiki session ae6672c8, 2026-12-10), asked whether his relative rule was …: "i'm going off of instinct right now, so that's for you to assess". ***Claude's proposal, quoted back:*** the "relative rule" was Claude's; … **Decided by Claude unde[r Stan's delegation]** …`
CITE: LLM (atu-method, 2026-12-11) m158, under STAN w244 (2026-12-10) — "in doubt the words stay together" (licensed by revision-notes A) | WHEN: m158 2026-12-11; w244 2026-12-10
Row (atu-method): `| **m158** | 2026-12-11 | **Decided by atu-method under w244, atu-wiki agreeing: in doubt the words stay together; m87 is marked amended by w244; m41 survives only as the reach-report rule (report what moves).** w244 is later; w258 and w262 already removed the protection of published lines.`
Row (wiki): `| **w244** | 2026-12-10 | **Origin:** *Claude's proposal, ruled by Stan* (atu-nlp-wiki session ae6672c8, 2026-12-10): to "A long line is a smaller fault than a broken thought, to my mind." Stan: "100%". **Ruled:** where it is unsure whether a break would part a thought, no break is made and the line stays long. …`
v4 (wiki meaning check): w66 (6)'s bar is cited "as amended for a clause-final relative by w87 (b); not ruled for Hebrew" (w87 row: "Amends w47 and w66 (6)"). w87 (b) names no corpus limit; "the relative rule for the book" is w206's (delegated). w244's row: "It opens no break and closes none that a ruling has named." m158's "in doubt the words stay together" conflicts with FW-REL-BIND's "In doubt → v3/v4, not a default bind" (framework.md line 289); the draft says so.
CITE: LLM (atu-method, 2026-12-11) m159, under STAN w262 (2026-12-10) — gap 3 (i), Stan's stand-alone choices: hand breaks without a ruling yield to ruled changes; reach to Hebrew unstated | WHEN: m159 2026-12-11; w262 2026-12-10
Row (atu-method): `| **m159** | 2026-12-11 | **Decided by atu-method under w250, w258 and w262, atu-wiki's test: a verse-reading ruling (w194, w195, w200, w202, w245 to w249, w252) is a ruling, not a hand-set break. It stands unless a later ruling withdrew or narrowed it, whatever its date; only breaks Stan made by hand without a ruling yield to ruled changes.** …`
Row (wiki): `| **w262** | 2026-12-10 | **Origin:** *Stan's correction* ("remember what we just said: my breaks are no longer authoritative"), *then ruled* …: "Yes". **Ruled:** breaks Stan set by hand before w254 are not protected: ruled changes apply to those verses like any other, with no side-by-side. They remain test cases. … Breaks Stan sets from now on stand. …`
Open (draft `[NEEDS-RULING]`): whether w87 (b)'s length weighting reaches Hebrew ʾăšer. (v3's mark (i) is replaced by the m159/w262 sentence.)
CITE: UNCITED for gaps 1 and 2 and the closing v3/v4 sentence | WHEN: not stated

v1/v2 draft text replaced in v3, verbatim: v1 "a restrictive one binds to its head regardless of internal completeness, and a doubtful case goes to v3/v4 ({FW-REL-BIND}). Not mechanically decidable. (The length-weighted seam for a clause-final relative, w87 (b), is the Book of Mormon's rule.)"; v2 "3. **Restrictive ʾăšer** — … In doubt the words stay together (m158, w244). Not mechanically decidable. `[NEEDS-RULING: does w87 (b) (clause-final relative = length-weighted seam) reach Hebrew ʾăšer?]`"

Old text (old 490), now restored in substance in the draft:
> 3. **Length-dependent restrictive ʾăšer** — propositionally-weighty asher clauses with internal subject + verb sometimes stand as own ATU (Stan's editorial choice), sometimes bind. Not mechanically decidable.

Moved, verbatim (old 492; now the intro sentence of §6):
> All three are appropriate cases for optional v3 LLM adjudication or v4 editorial review.

## §7 Change discipline, intro (old 496-498)

CITE: LLM (Claude, 2026-12-11) — commit-msg gate: alignment audit 2026-12-11 B9 ("the commit-msg gate named in §7.5 does not exist in atu-method"), confirmed on disk (live state, not a row): atu-method `.git/hooks` holds only `*.sample` files, no `.githooks/`, `core.hooksPath` empty; readers-bofm `.git/hooks/commit-msg` exists ("Runs … check_canon_extensions.py — detects canon extensions (§7.3 trigger #1 patterns) and blocks commits that introduce them without audit evidence"). v3 keeps the old "enforces compliance" | WHEN: 2026-12-11
CITE: STAN m14 (b) — grammar decides where a break is *allowed*; the bidirectional test **guards**; a read-aloud test decides which allowed breaks to *take* | WHEN: 2026-11-30. Type note: the row does not name who ruled; framework.md line 22 records "Stan, decision m14 (b)".
Row (atu-method): `| **m14** | 2026-11-30 | **(b):** grammar decides where a break is *allowed* (clauses, interjections, forms of address); the bidirectional test guards against stranded fragments; a read-aloud test decides which allowed breaks to *take*; success is measured against outside witnesses (Skousen lines, te'amim, the gold yardstick). | **Not yet in canon.** …`
v4: the draft now cites "m14 (b), its licence widened by m86" — m86 row: `| **m86** | 2026-12-02 | **As recommended, revised on Stan's correction** (Stan: *"m86–m88 approved"*); … w37 (b) widens the licence, not the guard: §2 step 1 becomes the seam list (series members, asides, fronted frames and heavy-subject ends are licensed, not only clause boundaries) …` | CITE: STAN m86 | WHEN: 2026-12-02
Related (not cited in the draft): m27 (2026-11-30, row: "*no rhetorical or prosodic cue may LICENSE a break; such cues may only ACTIVATE a break that grammar already licenses*" (Stan: *"we could be creating false dichotomies at the very least"*)) is the source of footnote 8's "activation"; m86 (2026-12-02, Stan: *"m86–m88 approved"*) widened m14's licence to the seam list.
CITE: STAN w66 (7) — the north star's "only the bidirectional test" is dropped, so the test is not the sole criterion | WHEN: 2026-12-03
Row (wiki): `| **w66** | 2026-12-03 | … (7) **b**: the north star's "Genre is NEVER an ATU criterion — only the bidirectional test" is reworded to m47's "never a genre label", dropping "only the bidirectional test"; …`
v2 text removed in v3 (no row supports it): "and not joined".

CITE (for §7 through §7.3 wherever no ruling is cited): UNCITED, origin readers-bofm colometry-canon. The text entered framework.md in commit 83ed095 (2026-05-10, "docs/framework.md: extract universal framework from readers-bofm canon"; body: "Migrates §0 (Purpose and Stance), §1 (The Framework), §2 (Categories A/B/C), and §7 (Change Protocol) from readers-bofm/private/01-method/colometry-canon.md into the shared atu-method spec"); left the file in 23fa4a9 (2026-05-15, "extract §7 to change-protocol.md"); returned in 93d67f5 (2026-06-05, "extract §7.x change-protocol from _old/ into live §7"). Categories A/B/C were already in `readers-bofm/1-method/archive/colometry-canon-v1-retired-2026-04-19.md`:183-189 ("**Category A — Editorial slippage:** suboptimal break, no theological or rhetorical stakes. Apply confidently." / "**Category B — Rhetorical shape:** … Flag and ask Stan before applying." / "**Category C — Theological weight:** … Flag and discuss with Stan before touching."). No Decision-Log row found; the only Stan-attributed origin the wiki found (decision-index gnt-2-11, 2026-04-20, overtaken) concerns §7.8's ≥80% protocol. Force: keeps its force until Stan rules — LLM (atu-method, 2026-12-11) analogy to {FW-BASIS}, framework.md line 220, which names step 2 and every canon, not §7: "The current text of step 2 and of every canon keeps its force until Stan rules a batch" (labelled as an analogy in the v4 draft) | WHEN: by 2026-04-19 (readers-bofm canon); in framework.md 2026-05-10 to 2026-05-15 and since 2026-06-05
Correction to v2: the v2 `[ours]` tag and its source "change-protocol.md, 8e114ea" were wrong (8e114ea's change-protocol.md was a scaffold); repair list restricts `[ours]` to the §7.4 tail and §7.5-§7.9 (not in this slice).

Replaced text, verbatim (old 498):
> The bidirectional test [§2](<#§2 The criterion — what licenses a standalone ATU>) is the substantive criterion any binding rule traces back to. The change discipline below governs HOW canon changes (rule additions, scope claims, closed-list extensions) are proposed, audited, and committed.

Old 496, verbatim (v3 keeps it nearly whole, adding the gate's location):
> The change protocol governs: when a canon change requires hostile audit; what audit-evidence must appear in the commit message; how the commit-msg gate enforces compliance; the self-test, self-consistency audit trigger, and proposed-rule adoption protocol.

## §7.0 Categories A / B / C (old 502-518)

CITE: STAN a48 (readers-bofm) — for the Book of Mormon, Category A by default / no per-item flagging retired | WHEN: 2026-12-01
Row (readers-bofm Decision-Log): `| **a48** | 2026-12-01 | **Ratified as drafted** (Stan: *"a48 - approved per your rec"*). The retraction log is ratified; its 2026-05-17 entry supersedes the M1–M4 merge-overrides, so **BOFM-M4-1 is superseded** (its validator leaves the commit gate; the guard's `subject_reunion` decides its case) and **BOFM-R19's PRON/DET split is superseded** by framework §2.1 restrictive relative clause binding (the validator no longer flags it: 981 → 6).`
The row ratifies the retraction log and does not itself mention Category A. The retirement wording sits in readers-bofm `1-method/colometry-canon.md` (read 2026-12-11), cited in the v4 draft as lines 110 and 2912:
- line 110: "**Category semantics:** A = Mechanical, mandatory ~~(rule firing IS the approval; auto-apply by default)~~. … *Retired (readers-bofm a48, Stan 2026-12-01): "rule firing IS the approval; auto-apply by default". The ratified retraction log retracts validators as producers. A rule's force is now its level under w65 (a) (bar, weight, default, ground first) …*" — the source for adding "the canon IS the approval" to the retired list.
- line 65: "*Since readers-bofm a48 (Stan 2026-12-01), Category A no longer means "auto-apply" (see §3, Category semantics).*"
- line 18: the struck sentence "`STRONG-*-CANDIDATE` tags are application-ready Category A by default; …" followed by "*Retired (readers-bof[m a48 …])*"
- line 2912: the struck paragraph "**Validator output is a work queue, not a review queue.** … Category A by default per §2 "Mechanical-rule authority." …" followed by "*Retired (readers-bofm a48, Stan 2026-12-01): the ratified retraction log retracts validators as producers. A validator's label is its own confidence, not measured accuracy; its output is a list of candidates.*"
- line 2739 (BOFM-M4-1 status) carries the quote "approved per your rec".
Correction to v1/v2: the line number 2914 was wrong (the note is at 2912).
w67 removed from §7.0 in v3: its row retires "the ≥80% adoption threshold" (§7.8, slice 6), not Category A by default. Row (wiki): `| **w67** | 2026-12-03 | **Origin:** *Claude's batch from the hostile canon audit, ruled by Stan* (Stan: "w67 - a"). **Adopted as listed** … Retired: … the ≥80% adoption threshold; §F-5; the 130-character backstop.`
CITE: STAN w65 (a) via {FW-BASIS} ("The current text of step 2 and of every canon keeps its force until Stan rules a batch") | WHEN: 2026-12-03
CITE: w69, w70 — NOT ruled (wiki Pending-Decisions.md: "**Deferred** until the Book of Mormon reader is done") | WHEN: not ruled
Open (draft `[NEEDS-RULING]`): (i) other corpora under w69/w70; (ii) whether the bump limits and the failure-mode sentence still bind the Book of Mormon after a48 (added-rule finding F8: a48 retires only Category A by default / no flagging); (iii) whether a48 reaches the Default's first sentence for the Book of Mormon.
CITE: UNCITED, origin readers-bofm colometry-canon (see §7 intro entry) — the A/B/C definitions, the bump rules, the Default and the scope/precedence diagnostic | WHEN: by 2026-04-19; in framework.md since 2026-05-10 / 2026-06-05

Old text (old 508), verbatim; v3 restores it whole except the moved rationale clause:
> **Mechanical-rule authority.** When a settled mechanical rule's UD signature fires unambiguously and the rule's heuristics resolve without ambiguity, the change is **Category A by default**. The canon IS the approval — no per-item flagging is required. Bump to Category B only when rhetorical weight is independently implicated. Bump to Category C only when theological weight is independently implicated. **Default-bumping mechanical hits to B out of caution is a failure mode** — it inverts the canon's authority and creates unnecessary friction.

Rationale moved out of the rule text, verbatim (old 508): "— it inverts the canon's authority and creates unnecessary friction."

Reworded, verbatim (old 510):
> **Default.** When uncertain between mechanical and non-mechanical, treat as mechanical if the UD signature is clean. When uncertain between A and B/C on editorial/rhetorical grounds, treat as Category B.

Reworded, verbatim (old 518):
> This diagnostic catches the failure mode where a canon change is self-framed as "documenting existing practice" or "scope clarification" but substantively asserts a new judgment. [§7](<#§7 Change discipline>) operationalizes this diagnostic for commit-time discipline.

## §7.1 Authority (old 522)

CITE: UNCITED, origin readers-bofm colometry-canon (see §7 intro entry) | WHEN: by 2026-05-10 (83ed095)

No text moved.

## §7.2 Proposal requirements (old 526-539)

CITE: LLM (Claude, 2026-12-11) — scholarship-file path: alignment audit 2026-12-11 B9 ("scholarship-file layout"); confirmed on disk and by `2-evidence/scholarship/_index.md` ("Per-corpus subdirectories hold per-rule scholarship files"): subfolders `bofm/`, `gnt/`, `methodology/`. v3 path `<corpus or methodology>/` keeps a slot for cross-corpus rules (added-rule F12, lost-rule #11) | WHEN: 2026-12-11
CITE: UNCITED, origin readers-bofm colometry-canon (see §7 intro entry) — requirements 1-7 | WHEN: by 2026-05-10 (83ed095)

Replaced text, verbatim (old 537):
>    These elements live in the per-rule scholarship file (`2-evidence/scholarship/<rule-id>.md`), not in the operational canon entry.

Reworded, verbatim (old 528):
> 1. **State the target-language syntactic fact.** Cite the UD label and traditional-grammar vocabulary. If no such fact can be cited, the proposal is insufficient.

## §7.3 Mandatory-audit triggers (old 543-560)

CITE: UNCITED, origin readers-bofm colometry-canon (see §7 intro entry) | WHEN: by 2026-05-10 (83ed095)
Open (draft `[NEEDS-RULING]`): trigger 2's *proposed* → *settled* vocabulary vs FW-BASIS's four levels (audit B9 names it for §7.8).

Rationale moved out of the rule text, verbatim (old 558, trigger 12 (b)): "— finding one of a shape elsewhere is the predictable outcome of partial-sweep history."
