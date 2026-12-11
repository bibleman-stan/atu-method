# Alignment audit, 2026-12-11 (Stan's directive: theory, method and tools in full alignment)

Fourteen read-only agents. This note is the compiled list from the twelve reports in hand; the two published-text reports (1 Nephi–Jacob, Alma–Moroni) are still out and get added as part B2 when they land. Each item names its owner. Nothing here is a ruling: items marked **Stan** or **wiki** are questions, not decisions.

## A. Live engines apply rules that were retired or amended (highest effect)

| # | What | Owner |
|---|---|---|
| A1 | Pins (411; 223 cite superseded m92) outrank every ruled post-step, against w262/w250. Pins also carry rules (135 for w261/w263/w279) and freeze whole verses. Four different meanings of "protected" across the steps. | readers-bofm; kind-of-pin split needs atu-method ruling (below) |
| A2 | Purpose *to* released by length (W135_INF_CEIL 17, R7_CAP 26, w135 (c) opening) against w259; R7INF tests motion verbs only. | readers-bofm |
| A3 | Indirect *that*/*whether* clauses released by length (W124, OUTER_CONTENT) against w254. | readers-bofm (+ wiki: whether-clauses and thought-verb clauses covered by w254?) |
| A4 | "And it came to pass" runs as a grammar bar (A73_RUNS_AS_BAR, owed since 12-04); *do as* runs as a bar, not a join-default (w180/w184). | readers-bofm |
| A5 | Core engine still applies w205's retired finite-purpose join and the w190 join w212 reversed; post-steps correct it only on unpinned/unheld verses. Same layering for m105 (w208/w225: Mosiah 21:23), m107 (w240/w261/w263), w54 (w215). Order-dependent results. | readers-bofm; decision: move rulings into the engine or keep post-steps (atu-method answer: into the engine, per m147) |
| A6 | Joining post-steps (a79, w238, w240, set expressions) have no length bound and run after w218 (1 Ne 6:4 became one 29-word line). series_groups has no couple guard. | readers-bofm |
| A7 | Unclassed/defining relatives barred below the bound instead of leaning (w87 (b), w256); 3-word floor barred on every side (w65 force); D6 continuity weight from one tail sign; S-a "under" part off. | readers-bofm |
| A8 | Ruled switches still off: W143, W87B, W130, W108/B, W144, W157, EVEN_SLOT, W115C, FROM_OBJ, syllable bound (SYLLABLE_BOUND); w132, w216, w264, w207/w226 weight, w265, w89, w90 not built. Parse still runs on punctuated text (bofm_generate.py:140-146), so w226's premise is false in the build. | readers-bofm (already on its list: default-on with held lists) |
| A9 | Hebrew live applier (readers-tanakh) still applies retired HEB-B6, un-narrowed B1 (vocative) and B5 (Gen 22:1, 22:4, 22:11). GNT still splits "I say to you" from content (Matt 5:34, 5:18). GNT canon still carries Category A by default / ≥80% (a48, w67 retired both for BoFM). | readers-tanakh, readers-gnt via wiki w69/w70; atu-method logs as ruled-not-live |
| A10 | Published defects named: Jarom 1:4, Ether 13:20 (pin vs w120/w254), Mosiah 4:30 (w187), 2 Ne 33:13, Mosiah 18:10 (W130 off), Ether 1:43, Omni 1:2, Alma 32:16 line against §2.2. | readers-bofm |
| A11 | Ledger drift: nine switches shown unshipped that are shipped (SA_DEFAULT, CONJ_CLAUSE, WO_CLAUSE, INV_COP, W115A, W146, W190_TRAILING, G7); REL_WHICHNOUN, W121, W47_COMMA entries overtaken. alma 42:22 hold has no stored lines (next publish stops). ruled-step-verses.txt is a static snapshot. | atu-method (ledger), readers-bofm |

## B. Contradictions inside the canon (atu-method fixes the wording)

Stale pointers and unreconciled amendments, all fixable by edit:
- B1 withdrawn w211/w214/w229/w253 still cited as live (framework lines 89, 106, 165, 187–191, 262); Rulings.md shows withdrawn rulings "in force" (rulings_list.py PASSIVE regex).
- B2 m92 "Stan's lines hold" sentences (165, 200, 81, 297, 164) vs w262; FW-COMPLETE and line 188 "published breaks wait for Stan" vs w258/w262.
- B3 w135 (c) text (165, 262) and w158 vs w259; FW-KEEP-R7 "weight" vs w259 force.
- B4 w254 narrowing leaves "may release at that/whether" (76, 269) beside "stays whatever its length".
- B5 w222 "open" (163); w207 "open" and "takes neither lean" (81) vs w207 (b), w256; "need Stan's yes" (277, 279) vs w251/w268.
- B6 FW-PUNCT: line 252 "comma not adopted", "zero force" (252, 339, substrate, cross-corpus-principles:131) vs w207/w226; "as activators" qualifier.
- B7 §2.2 still written as a licence and requiring closure under (A); a1/ "single lexeme"; the that-series bullet vs FW-WT-PAIR; §3 "no split below clause"; v3 description (a70, m95: two line-blind readers, stripped text); m14 Q3 should be m35 Q3.
- B8 definition "never a ground" (22, 150) vs w122/w106/w254; the "sole arbiter" bidirectional test wording (498, 624, substrate, apparatus) vs m14 (b)/w66 (7); FW-CLASS-1 "not extended" vs FW-SEAM-SA; "one line, one ATU" (22) vs w199.
- B9 §7.0/§7.4/§7.8 "canon IS the approval", ≥80% threshold vs a48/w67/FW-BASIS; §7.8 proposed/settled vocabulary; §7.9 regression gate rests on F1/LDHB (not held); the commit-msg gate named in §7.5 does not exist in atu-method; scholarship-file layout; m19 plant clause; "session's pending file" → Pending-Decisions.md.
- B10 Hebrew counts ("14 validated", "13 live") vs w66 (3); binding-rules-hebrew first-match vs w65; §6 gap 3 relatives vs FW-REL-BIND/w87 (b); BOFM-R21 docstring vs w66 (2); stage numbering (v0–v5, m34 vs m42) in glossary/architecture/toolset/substrate; folder-number clause line 384; moved paths (427, 428).
- B11 FW-KEEP-CEIL "save one" vs w101/w137/w139; line 228 w66 (6) lacks w87 (b)/w208 amendments; AICTP "never" (43) vs w66 (1); line 106 internal; w91/w84 held for re-grounding (w133) stated as live (29, D4); w3 that/those/such cue (250) now a weight (w75/w88).
- B12 base text: apparatus.md:15 (2020 canonical text), readers-bofm README/CLAUDE/text-files README (2020, NEVER alter punctuation) vs w266/w269/w272/w273; w274/w276 missing from apparatus.md; framework text with no ruling (w281 listing, "never Skousen's text" sentence, FW-QUOTE anchoring, 1830 comma weight extension) must carry `[ours]` or go to Pending.
- B13 amendment notes missing on wiki Decision-Log rows (w190, w196, w254, w257, w135, w219, w37, w98, w102, w72) — wiki lane; I send the list.

## C. Questions

**Stan:**
1. FW-BASIS "only Established rules may be bars" vs the ruled bars w230, w259, m37 (c).
2. Do verse-reading rulings (w194, w195, w200, w202, w245–w249, w252) count as "hand-set breaks" under w262?
3. w75 (delegated) made backward containment a weight against Stan's w46/w37 exceptions (w117: delegated cannot amend Stan).
4. w84 (delegated) lets alike/coordinator weight join, against w7/m27.
5. m41 "keep the published line" vs w244 "words together" for the v3/v4 queue (Mosiah 18:2); m87 status.
6. Extending the weak comma weight to the 1830 printing's marks (no ruling); scope of w277 (45 `*2020*` files remain in the public repo; site stays on current text per w278).
7. w240 against w261 (2 Ne 9:51), w265 against w222 (3-word repeated-opener members) and w219 weight condition.
8. w205, w208 (audited unmarked), w206 (no audit) under the w58 rule.

**wiki:** what replaces "until the gold pilot" for w66 (6), w71, w74 after w113; blind-witness evidence (w115 (b)) after w133; verse boundary as line criterion; w132 inert past the bound; D6 weight; w254 and whether-clauses; w212 vs w145 (according to his will); w266 follow-ups.

## D. Work order
1. atu-method now: B1–B12 as framework/doc edits (python scripts, CRLF), Rulings.md generator fix, ledger fixes (A11), glossary/stage numbering.
2. readers-bofm: A1–A8, A10 in the order pins → ruled steps into the engine → switches default-on with held lists.
3. wiki: B13 and the wiki questions.
4. Stan: C list, one batch.

## B2. Published text read against the rules (Alma–Moroni slice; 334 verses by hand plus screens)

About 11.7% of the verses read show a line against a current rule; four in five are already held or staged. Real misses (not pinned, not held), by class, for readers-bofm:
- Opening clause cut from its main clause (14): Alma 5:39, 13:20, 14:25, 18:21, 20:30, 22:14, 30:9, 30:34, 34:29; Ether 13:5; Moroni 7:11, 9:23; 3 Ne 28:37, 5:26.
- Verb cut from its indirect *that* clause (3): Alma 17:35, 26:17; Helaman 8:19. Fronted object cut from verb: Alma 40:4.
- Who/which pairs not in the batch: Alma 1:22, 51:29, Ether 14:3 (held as split by the gate). Shared-word pairs: Alma 41:7, Helaman 7:5, 3 Ne 24:3 (Alma 32:16 weaker).
- Cuts inside a constituent: Alma 36:21, 42:16; Moroni 7:31; Helaman 9:30, 1:28.
- Past the bound with an open seam: Alma 57:13, 3 Ne 1:23 (also Alma 22:29, 3:11). Aside not set off: Alma 44:13, 47:10.
- Size check: use 35 syllables with the frame uncounted, not 25 words (the 25-word proxy over-reports).

## B3. Published text, 1 Nephi–Jacob (748 verses sampled)

115 verses (15.4%) show a violation; 32 have no pin or hold. Misses by class, for readers-bofm:
- Rule names the verse as a join, site prints it split: Jacob 7:9, 2 Ne 28:4 (w178 (a)). Cut inside a constituent or verb from its object: Jacob 1:1, 1 Ne 8:14, 1 Ne 21:26, 2 Ne 32:7, 2 Ne 5:19.
- Conditional/oath frames cut: 1 Ne 17:51, 2 Ne 6:12, 32:4, 33:11, 27:31, Jacob 4:6.
- Who/which and shared-word pairs not in the verb-pair batch (12): 1 Ne 1:16, 17:52, 18:10, 21:22 (= 2 Ne 6:6), 2 Ne 2:8, 9:5, 15:26, 17:6, 18:22, 21:15, 24:1. Rule gap: FW-REL-PAIR covers *who/which* only; relative *that/whose* pairs (2 Ne 4:34, 28:31, 9:16, 1 Ne 21:1) unruled (wiki).
- w208 aside not set off: 2 Ne 29:14, Jacob 3:3. Others: 2 Ne 32:9, 1 Ne 7:12, Jacob 5:23, 1 Ne 11:31, Jacob 2:13.
- Committed pins that contradict rules (7): 2 Ne 26:30 and 1 Ne 17:41 (class pins, not Stan's), Jacob 7:14; Stan's lines 1 Ne 8:36, Jacob 5:16, 2 Ne 20:33, Jacob 3:10 (the last records its own conflict).
- 57 held verses; 26 are opening clauses cut from their main clause under a switch-gate hold, against FW-DEPLOY "a hold may not keep a ruled change out"; 15 grammar-bar cuts; 6 subjects alone on a line; 8 verb pairs.
- Rule gap: FW-RBAR-FLOOR (two-word side barred) vs FW-SHORT whole-utterance exception (1 Ne 21:9) (wiki).
