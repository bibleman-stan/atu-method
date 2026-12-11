# Provenance — slice 6 (framework.md lines 564–676)

Repair pass 3 (2026-12-11): rows pasted below were read this turn with grep (atu-method `Decision-Log.md`, whose header reads "The record of decisions Stan has made"; atu-nlp-wiki `Decision-Log.md`; readers-bofm `Decision-Log.md`). v2 files kept as `*-v2.md`.

Material removed or replaced in draft.md, quoted VERBATIM from framework.md as read 2026-12-11 (HEAD ecea6c5, framework.md clean in the working tree). The slice carries no `{FW-...}` tag; entries are by heading and footnote. Each entry opens with its CITE / WHEN line.

Date sources: dates marked (old) are in the old slice; (fw) are elsewhere in framework.md; (DL-wiki) from the `atu-nlp-wiki/Decision-Log.md` row read this turn; (DL-atu) from `atu-method/Decision-Log.md` read this turn; (heb) from `binding-rules-hebrew.md` read this turn. None is in the audit note, which gives no dates.

---

## §7.4 (body, lines 564–569)

CITE: UNCITED (no ruling, source or analysis named; origin per atu-wiki: pre-reorg `change-protocol.md`, moved in 70f2a71) | WHEN: not stated (file moved 2026-08-07)

Nothing removed; wording tightened only.

## §7.5 Audit-evidence in commit messages

CITE: rule UNCITED (origin: pre-reorg `change-protocol.md`, 70f2a71) | gate sentence LLM (alignment audit B9, atu-method, 2026-12-11; hook receipts 2026-12-11) | WHEN: rule not stated; gate correction 2026-12-11

SCOPE CHANGE (logged per repair list, slice 6): the gate sentence now names where the gate exists. No Decision-Log row rules it; it is a fact checked on disk. Replaced sentence (line 578), verbatim:

> The mechanical commit-msg gate detects extension patterns and requires an audit-evidence keyword; the explicit declaration is the editor-side discipline that front-loads (and complements) the gate.

Receipts: atu-method `.git/hooks` holds only `*.sample` files, `core.hooksPath` unset; `commit-msg` in readers-bofm (1243 bytes), readers-gnt (883), readers-tanakh (607), each running `check_canon_extensions.py` ("blocks commits that introduce them without audit evidence in the commit message"); readers-bofm's script matches `AUDIT_KEYWORDS` (line 87) and `SKIP_SAFE_KEYWORDS` (line 139). "explicitly" (line 573) restored in pass 3.

## §7.6 Self-test before commit

CITE: UNCITED (origin: pre-reorg `change-protocol.md`, 70f2a71) | WHEN: not stated

Pass 3: reverted to the old "the session's pending file". Audit B9's `Pending-Decisions.md` has no Decision-Log row (repair C3), and the file exists only in atu-method and readers-bofm (`ls */Pending-Decisions.md`, 2026-12-11), not in readers-gnt or readers-tanakh. Listed as open in brevity.md.

## §7.7 Self-consistency audit trigger

CITE: UNCITED (origin: pre-reorg `change-protocol.md`, 70f2a71) | WHEN: not stated (file moved 2026-08-07)

Nothing removed; wording tightened only.

## §7.8 Proposed-rule adoption protocol

CITE: STAN decision-index gnt-2-11 (the earliest Stan statement of the ≥80% protocol found, not its origin; force: adoption threshold; status overtaken) | STAN atu-nlp-wiki w67 (a) (force: retirement, under readers-bofm's canon) | STAN w65 (a) = {FW-BASIS} (force: "A rule's force may not exceed its basis") | open: no row decides the ≥80% protocol outside the Book of Mormon (not in the w69/w70 batches); no row grounds "as authoritative as an adopted one" | WHEN: gnt-2-11 2026-04-20; w67 (a) 2026-12-03; w65 (a) 2026-12-03

Rows, verbatim (cut at 260–520 characters):

> | gnt-2-11 | 2026-04-20 | overtaken | Stan (transcript) | Rules 27 (ὥστε consecutive-result binding) and 28 (speech-act announcement after adverbial frame) are added as proposed rules under the 80 percent clean-categorization protocol, walk back if non-converging. Stan: *"≥80% clean categorization = adopt; <80% after 2–3 refinements = walk back"* | readers-gnt |

> | **w67** | 2026-12-03 | **Origin:** *Claude's batch from the hostile canon audit, ruled by Stan* (Stan: "w67 - a"). **Adopted as listed** (the batch as it stood in Pending, under w65): readers-bofm's canon keeps as bars only BOFM-R9, BOFM-R11, BOFM-R12 (a), B… Retired: … line reordering; the ≥80% adoption threshold; §F-5; the 130-character backstop.

> | **w65** | 2026-12-03 | **Origin:** *Stan's direction* … **Ruled (a)** (Stan: "w65 - a"). A rule's force may not exceed its basis. Established … may be a bar. Posited or ruled: a weighted criterion on the matrix. …

Live canon agreeing: readers-bofm `colometry-canon.md:2031`, "*(the ≥80% adoption threshold is retired, atu-nlp-wiki w67 (a), Stan 2026-12-03)*". The {FW-BASIS} words are framework.md line 214's: "Every rule in every canon takes the force its evidence earns."

Pass 3 dropped a48 from the cite. Its row ("| **a48** | 2026-12-01 | **Ratified as drafted** (Stan: *"a48 - approved per your rec"*). The retraction log is ratified; its 2026-05-17 entry supersedes the M1–M4 merge-overrides, so **BOFM-M4-1 is superseded** … **BOFM-R19's PRON/DET split is superseded** …") says nothing about the threshold. Pass 3 also removed the v2 NEEDS-RULING mark on the last paragraph ("canon IS the approval"; audit B9 only, no row: repair C3). It is listed as open in brevity.md.

Old text, verbatim, for reference:

> **Adoption criteria.** A proposed rule is adopted when its first corpus sweep produces **≥80% clean categorization** — 80%+ of matched instances resolve to unambiguous SPLIT or MERGE decisions without heuristic ambiguity. Ambiguous residue ≥20% signals the rule needs refinement before adoption.

> 3. If clean ≥80% → apply clean decisions mechanically (Category A per [§7.0](<#§7.0 Categories A / B / C>)), remove "proposed" label; capture the adoption evidence (sweep counts, audit verdicts) in the commit message.

> **Do not flag clean categorizations for per-item review.** A proposed rule whose conditions are met is as authoritative as an adopted rule on those specific instances; the "proposed" label only gates corpus-wide sweep confidence, not per-instance application.

## §7.9 Binding-rule design checklist

CITE: checklist UNCITED (oldest file found: pre-reorg `change-protocol.md`, 70f2a71) | STAN m14 (b) (force: the test *guards*; grammar decides where a break is allowed; a read-aloud test decides which to take) | STAN atu-nlp-wiki w66 (7) (rewords the north star's genre line only; no ruling on §7.9) | STAN m27, w7 (the parallelism ban agrees; quote is w7's) | STAN w26 (gold retired), w29 (new gold), readers-bofm a43 (gold retired) for item 3 | WHEN: checklist not stated; m14 (b) 2026-11-30; w66 2026-12-03; m27 2026-11-30; w7 2026-12-01; w26 2026-12-01; w29 2026-12-01; a43 2026-12-01

Rows, verbatim (cut):

> | **m14** | 2026-11-30 | **(b):** grammar decides where a break is *allowed* (clauses, interjections, forms of address); the bidirectional test guards against stranded fragments; a read-aloud test decides which allowed breaks to *take*; success is measured against outside witnesses (Skousen lines, te'amim, the gold yardstick). |

> | **w66** | 2026-12-03 | … (Stan: "for w66, we'll go w/your recs") … (7) **b**: the north star's "Genre is NEVER an ATU criterion — only the bidirectional test" is reworded to m47's "never a genre label", dropping "only the bidirectional test"; …

> | **m27** | 2026-11-30 | **Promoted, narrowed form:** *no rhetorical or prosodic cue may LICENSE a break; such cues may only ACTIVATE a break that grammar already licenses.* …

> | **w7** | 2026-12-01 | **Origin:** *Claude's proposal (d), ruled by Stan* … **Ruled (d):** atu-method m27 governs, register-sensitive. Parallelism is a first-class *activating* cue: in heightened, sermonic passages it activates a break before each parallel member; in narrative summation it does not; it never licenses or joins. …

Replaced sentence (line 624), verbatim: "The bidirectional test [§2](<#§2 The criterion — what licenses a standalone ATU>) is the substantive criterion." Pass 3 restored the next sentence verbatim ("Any proposed binding must trace back to it."). It also turned v2's "a line's breaks must be licensed, guarded and not joined" into a "see §2" pointer (framework.md line 22 wording, not a §7.9 obligation), and removed the v2 NEEDS-RULING mark on item 3 (audit B9 only, no row: repair C3), which is listed as open in brevity.md. The forbidden-rules sentence stays verbatim, with a NEEDS-RULING mark that the m27/w7 rows support.

## Where to read next

CITE: STAN atu-nlp-wiki w66 (3) (force: HEB-B6's bind retires) | STAN w66 (4) (force: HEB-B5 narrows to a default) | WHEN: 2026-12-03

Row, verbatim (cut): "(3) **b**: HEB-B6's casus-pendens bind retires; TNK-JM156 becomes a strong split weight … (4) **b**: HEB-B5 narrows to "*wayhi* never stands alone", a default (Wickes vol. 2 p.37); the frame-to-main-clause seam is weighed …". binding-rules-hebrew.md headers: HEB-B4 "REMOVED", HEB-B5 "Narrowed 2026-12-03", HEB-B6 "Retired 2026-12-03".

Replaced item (line 631), verbatim: "- [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md) — the 14 validated Hebrew binding rules". Pass 3 restored "validated". The HEB-B5 clause is a correction outside revision-notes B, logged here and supported by the w66 (4) row.

## Notes and references (intro, line 640)

CITE: STAN m14 §2 amendment (via m35) | LLM (the notes' quotation check) | WHEN: 2026-11-30

Pass 3 restored the "Added 2026-11-30 in answer to Stan's vault notes …" sentence verbatim (it is the antecedent of "the notes" and the scope of "no rule's wording or scope changed"). Nothing is removed now.

## [^5]

CITE: SCHOLARSHIP Quirk et al. 1985 §14.9 p. 996; Abbott 1884 §403 p. 290, §402; Görlach 1991 (not found) | STAN atu-nlp-wiki w34 (a), item (7) only: routes the Abbott §403 finding to atu-method | LLM atu-method commit 6b232bb (applied the finding to fn 5) | WHEN: sources 1985, 1884, 1991; w34 (a) 2026-12-01; 6b232bb 2026-12-01; search 2026-11-30

Removed, verbatim:

> Reworded 2026-12-01 under atu-nlp-wiki w34 (a) from "EME English requires overt copula" to a working default; testing KJV and Book of Mormon prose is open.

> *(Corrected 2026-12-01, found by the wiki: this note said Abbott does not state the point — the search looked for "copula", a word §403 never uses.)*

## [^8]

CITE: LLM `[ours]` | STAN m14 (b) (force: grammar licenses; the test guards; a read-aloud test decides which allowed breaks to take) | STAN m86 (force: widens the licence, "not the guard") | STAN m27 (force: cues may only ACTIVATE a break grammar already licenses) | SCHOLARSHIP Givón 1983; Lambrecht 1994 (comparison only) | WHEN: m14 (b) 2026-11-30; m86 2026-12-02; m27 2026-11-30

Row, verbatim (cut): "| **m86** | 2026-12-02 | **As recommended, revised on Stan's correction** (Stan: *"m86–m88 approved"*) … w37 (b) widens the licence, not the guard: §2 step 1 becomes the seam list …". Pass 3 moved "widened by m86" onto the licence.

Replaced, verbatim:

> Restated 2026-11-30 under Stan's m14 (b) ruling: grammar licenses, the test guards, activation decides.

## [^9]

CITE: SCHOLARSHIP Lambrecht 1994, 108; Joüon–Muraoka 2006 §170d–da p. 599, §170h p. 600; Halliday and Hasan 1976, 230–231; Waltke and O'Connor p. 666 | STAN m82 (Stan: *"m82 - go w/your rec"*); atu-nlp-wiki w35 (a) (Stan: "w35 a"); m14 amendment | LLM atu-nlp-wiki guard grounding audit (reads), `[ours]` (open question) | WHEN: m82 2026-12-02; w35 (a) 2026-12-01 (row); m14 2026-11-30; audit correction 2026-12-02

Removed or reworded, verbatim:

> So the English words are conjunctions, and the line was reworded to test the reach of the relation, not a demonstrative (m82, 2026-12-02; atu-nlp-wiki w35 (a)).

> *Corrected 2026-12-02 by atu-nlp-wiki's guard grounding audit (`atu-nlp-wiki/wiki/guard-grounding-audit.md`, d9008d1; both reads): this note had said neither PDF has a text layer, which is false.*

> *Fixed 2026-11-30 by the m14 amendment (recorded here):*

## [^11]

CITE: LLM `[ours]` | STAN m14 amendment | WHEN: 2026-11-30 (old)

Reworded, verbatim:

> *Fixed 2026-11-30 by the m14 amendment:* `ἀμὴν λέγω ὑμῖν` is no longer listed among the frames that *stand*.

## [^12]

CITE: STAN m33 (a) (force: quote-status counts only when shown by a deictic shift) | STAN m35 Q2 (scripture citation counts as quotation cross-corpus) | STAN readers-bofm a33 (a) (BoFM: needs no deictic shift) | WHEN: m33 (a), m35, a33 (a) all 2026-11-30

Removed or reworded, verbatim:

> Stan ruled 2026-11-30 (m33 (a)):

> Applied 2026-11-30 (m14 amendment).

## [^15]

CITE: SCHOLARSHIP Chafe 1994, 65, 66, 69; p. 293 per wiki commit 889b2ca (page not reopened; atu-wiki finding) | LLM atu-nlp-wiki reading, `[ours]` | WHEN: Chafe 1994; wiki reading not stated; finding 2026-12-11

Removed, verbatim (commit hashes of the wiki section): `889b2ca, corrected 5bba3d6`. In v2, 889b2ca returns in the footnote as the source of the p. 293 attribution.

## Footnotes with no removal

[^1], [^2], [^3], [^4], [^6], [^7], [^10], [^13], [^14], [^16], [^17] and the References list: wording only, or unchanged. Their cites are in preservation.md.


## Pass 4 (wiki meaning check, 2026-12-11): rows read this turn, verbatim (cut)

- **m14** (atu-method L33): "**(b):** grammar decides where a break is *allowed* (clauses, interjections, forms of address); the bidirectional test guards against stranded fragments; a read-aloud test decides which allowed breaks to *take*; success is measured against outside witnesses …". The coordinator's suggested fn 8 wording ("the test guards and decides which licensed breaks to take") would give the deciding role to the bidirectional test. The row gives it to *a read-aloud test*, and the draft follows the row.
- **m27** (L34): "*no rhetorical or prosodic cue may LICENSE a break; such cues may only ACTIVATE a break that grammar already licenses.*"
- **m33** (L44): "**(a):** quote-status is not sufficient by itself; it counts only when shown by a deictic shift … **Extended for BoFM by readers-bofm a33 (a), 2026-11-30 (`2b56a2d`):** a citation of scripture counts as a quotation with no deictic shift …"
- **m35** (L48): "… Q2 scripture citation counts as quotation cross-corpus (speech/writing verb, complete clause, per-corpus placement) …"
- **a33** (readers-bofm): "| **a33** | 2026-11-30 | **(a) — a citation of scripture is a quotation.** … Needs no deictic shift (atu-method m33's test cannot see citations of third-person narrative scripture). From Stan's re-break of Alma 12:21."
- **m46** (atu-method L59): "| **m46** | 2026-12-01 | **As recommended** (Stan: *"we'll go w/your recs on m46-m47"*): adopt wiki **w9** — an ATU is *the smallest complete part of a thought* — as the §2 definition …"
- **w9** (wiki): "**Origin:** *Claude formulated option (b) from Stan's introspection* ("sub-thoughts part of a greater arc"); *ruled by Stan*. **Ruled (b):** an ATU is the smallest complete *part* of a thought …"
- **w34 (a), item (7)** (wiki): "(7) the Abbott §403 finding routed to atu-method (applied there, 6b232bb)." Commit 6b232bb (2026-12-01): "framework fn 5: EME overt-copula claim is contradicted in verse (Abbott 1884 §403) - footnote, claim inventory, notes-answers corrected".
- **w7** (wiki): "Parallelism is a first-class *activating* cue: in heightened, sermonic passages it activates a break before each parallel member; in narrative summation it does not; it never licenses or joins."
- **w26** (wiki): "**Ruled:** "on w26, my vote is we need to dump the current 'gold' and use our other criteria; we can try a new 'gold' effort". The current gold is retired as the yardstick. … A new gold is to be built (w29)."
- **a43** (readers-bofm): "**The gold yardstick is retired** (Stan, ruled in atu-nlp-wiki w26 …) … every F1 / WindowDiff reported against it stands as agreement with a retired gold. Until a new gold exists (wiki w29 …), rules are judged by the self-consistency audit and by conformance to their grounded criteria."
- **w29** (wiki): "*Claude's proposal, ruled by Stan* ("w29 as recommended"). **Ruled:** the new gold has at least 2 independent blind annotators besides Stan …"
- **w69/w70** (wiki `Pending-Decisions.md` from line 289, both sections, 51 lines): 0 hits for "80%". The same extraction does find the w69 "Retire: … every invented number as a threshold" line, so the extraction reads the right block. No ≥80% protocol is in either batch.

Pass-4 changes to the rule text: the §7.8 "Other corpora" marker reworded; a NEEDS-RULING mark on "as authoritative as an adopted one"; FW-BASIS quoted as "no rule's force exceeds its basis"; §7.9 item 3 now says the gate is dead as written until w29's gold; the §7.9 m14 (b) sentence follows the row, and w66 (7) is described as rewording the north-star genre line only; the forbidden-rules NEEDS-RULING mark is dropped (rows settle it); the closing note calls gnt-2-11 "the earliest Stan statement … found"; fn 5 credits w34 (a) item (7) and 6b232bb; fn 8 follows m14 (b) and m27; fn 12 adds the scripture-citation exception; fn 14 records w9's formulation by Claude and m46.
