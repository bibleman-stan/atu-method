# BoFM gates run 2026-12-05 after the second-pass fold

Filed by atu-method. Two-lens gates (over-merge and atomicity, one agent each per packet). Every packet carries one planted decoy per lens, and a lens that does not REJECT its own decoy voids its packet. Release needs both lenses to ACCEPT; REJECT holds the verse with an engine class; DOUBT keeps the published lines (m41). Verdict reasons are in the workflow journals (local; they quote Skousen, which stays out of git). Verse ids are book c:v as the hold list writes them.

## 1. Held verses the fold added or changed (wf_58138618-fe7)

The first Stage B gate (wcqetton6) judged the build before readers-bofm 6896f73 folded the second pass. 19 held verses differ on the new build: 15 newly held, 4 changed.

- **Released (11):** 1nephi 13:17, 3nephi 16:4, alma 32:12, alma 43:26, helaman 1:17, words-of-mormon 1:13, ether 13:11, ether 13:21, mormon 3:7, mormon 4:4, mosiah 2:24. Mosiah 2:24 is Stan's line.
- **Held (7):** 3nephi 20:41, alma 58:15, mormon 3:4, 1nephi 19:24, 1nephi 7:6, alma 52:19, ether 15:17.
- **Kept, doubt (1):** 4nephi 1:14.

## 2. SEAM_LINEEND_LONE (wf_f3360869-b50; switch on against the default build, readers-bofm 28e00f7)

- **Cleared (6):** 2nephi 28:21, 2nephi 30:4, alma 39:17, alma 58:34, helaman 10:4, helaman 2:8.
- **Held (1):** moroni 1:3. Both lenses accepted; atu-method overruled on {FW-KEEP-SCOPE} (w130): the switch lifts the lone *whithersoever* but the engine then breaks before the trailing adjunct *for the safety of mine own life* below the outer bound. Ledger W130_TRAILING_ADJUNCT_JOIN. The atomicity prompt lacked w130 and now names it.

## 3. SEAM_CONJ_CLAUSE (wf_cfd3c74b-1aa, then wf_95467e5d-816)

Run 1 had a void packet (its over-merge lens answered DOUBT on its decoy) and ran under the atomicity prompt without w130. Run 2 re-gated that packet and every verse run 1 cleared, with the amended prompt and new decoys; it governs those verses. It moved four run-1 releases out (Alma 33:10, Jacob 5:4, Mosiah 11:19, Mosiah 12:12).

- **Cleared (52):** 1nephi 13:29, 1nephi 15:20, 1nephi 1:6, 1nephi 20:20, 1nephi 4:2, 2nephi 1:9, 2nephi 24:2, 2nephi 28:5, 2nephi 32:4, 3nephi 11:22, 3nephi 14:13, 3nephi 14:25, 3nephi 14:27, 3nephi 17:15, 3nephi 18:13, 3nephi 18:32, 3nephi 18:8, 3nephi 1:19, 3nephi 20:41, 3nephi 28:10, 3nephi 2:10, 3nephi 6:4, 3nephi 7:13, 3nephi 9:16, 4nephi 1:40, alma 10:24, alma 19:18, alma 19:30, alma 19:33, alma 22:19, alma 30:6, alma 30:9, alma 3:3, alma 51:6, alma 60:12, ether 14:2, ether 15:17, helaman 16:2, helaman 16:8, helaman 9:13, jacob 7:26, mormon 8:41, moroni 7:38, mosiah 11:27, mosiah 21:15, mosiah 25:13, mosiah 29:12, mosiah 29:47, mosiah 2:10, mosiah 3:18, mosiah 8:8, omni 1:26.
- **Rejected (18):** 1nephi 17:52, 1nephi 20:5, 1nephi 3:25, 2nephi 15:14, 2nephi 28:22, 2nephi 33:10, 3nephi 19:27, alma 14:22, alma 33:10, alma 34:13, ether 13:11, ether 7:4, jacob 3:6, mormon 5:15, mormon 5:24, mosiah 10:13, mosiah 12:12, mosiah 19:6.
  - Breaks before a conjunct with no subject of its own: 1nephi 17:52, ether 7:4, mormon 5:15, alma 34:13, mormon 5:24 (ledger CONJ_CLAUSE_SUBJECTLESS_BREAK).
  - A pair whose verbs each carry a complement is joined (m107 not applied): 2nephi 15:14, 2nephi 28:22, mosiah 19:6, alma 33:10, jacob 3:6 (ledger FOLD_EXPOSED_ENGINE_MISREADS (a)).
  - Parse items: 2nephi 33:10 (vocative read as subject), mosiah 10:13, 1nephi 20:5.
  - Single cases: 3nephi 19:27, alma 14:22, ether 13:11, 1nephi 3:25, mosiah 12:12.
- **Kept, doubt (17):** 1nephi 3:15, 1nephi 3:29, 1nephi 4:28, 3nephi 14:6, 3nephi 15:9, 3nephi 26:16, 3nephi 8:1, alma 22:18, alma 31:38, alma 32:33, alma 48:15, enos 1:13, ether 12:25, jacob 5:4, mosiah 11:19, mosiah 14:4, mosiah 20:21.
  - 1nephi 3:25 and 1nephi 4:28: w83 against FW-BAR-COMP's coordinated-complements sentence, filed by the wiki as w140 for Stan.
  - 1nephi 3:29 with mosiah 12:12: the two runs split on *and this because of …*, so it is one class question (readers-bofm's item (6)).
  - 1nephi 3:15: an oath pair split inside a w137 frame join.
- 3nephi 20:41 and ether 15:17, held in section 1 because the default build joins their clauses, come out right with this switch on.

## What these runs taught the gate

- A lens accepted a break that a ruled keep-weight forbids, because its prompt listed only the bars. The prompt now names {FW-KEEP-SCOPE}; any gate prompt must carry the keep-weights as well as the bars.
- A decoy that joins a whole verse can be partly licensed by the canon (2nephi 8:10 removed a barred break as well), so a lens may fairly answer DOUBT. A decoy must be unambiguous; the void rule stood and the packet was re-run.

## 4. Stage B: every verse held after the first UD fold (wf_b4276e6c-a50, then re-checks)

Both lenses on 36 packets (every decoy rejected). Because the atomicity prompt then lacked {FW-KEEP-SCOPE}, every verse both lenses passed was re-checked by the atomicity lens with the amended prompt (wf_9981cd73-133, 17 packets, decoys rejected); it moved 11 out (Mosiah 15:24 and Alma 37:2 on w130 among them) and doubted 32. Five verses missing a lens verdict were re-run (wf_bb9935ba-b85, wf_83e427ac-9ec).

- **Cleared: 711** (1 Ne 4:17, Stan's m132 line, among them). Released only where the lines at readers-bofm HEAD equal the lines judged (`release_match.py`, calibrated on Mosiah 2:24 changed / 1 Ne 1:2 unchanged); anything changed since the gate comes back to be gated.
- **Held, rejected: 637**, each with the engine class its lens named. **Kept, doubted: 267.** 711 + 637 + 267 = the 1,615 gated.
- Found on the way: readers-bofm HEAD d8e4007 fails its own calibration (SEAM_LINEEND_LONE's 2 Ne 30:4 must-find still asserts the pre-ship published line); re-anchor before the release build.
