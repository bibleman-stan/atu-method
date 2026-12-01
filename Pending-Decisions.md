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
- **This file is the ONLY home of a question waiting on Stan.** A proposal may hold the argument, never the open question: any question a proposal raises gets an ID here in the same commit, and the proposal points to it. Work already decided but waiting on an audit or measurement lives on the board, one item per gate. A proposal's status line points to the Decision-Log row and the board item; it never carries status of its own. (Stan, 2026-12-01: *"do you think it's a good idea or bad one to hide things in proposals multiple places instead of keeping a pending decisions ONE place"*.)
- **IDs are never renumbered or reused.** A new decision takes the next unused number
  (next: **m49**).

Converted to this convention 2026-11-30 per Stan's directives in `readers-bofm`:
*"start creating an identifier per pending decision … so that we can close out
decisions w/o ambiguity"* and *"pending-decisions doesn't get a 'resolved' section;
this is a decisions document; the resolved should be in a log somewhere."*

---

## Open

### m48 — [2026-12-01] Back up atu-nlp-wiki's source PDFs?
`atu-nlp-wiki/raw/` holds 141 source PDFs (6.4 GB: Chafe, Marschall, Kintsch and the rest behind the framework's grounding). It is gitignored (`.gitignore:12`), so the GitHub remote has the wiki pages but none of the sources; the PDFs exist only on this disk (`C:\Users\bibleman\work`, outside Dropbox) and as Zotero attachments.
**Recommendation:** move or mirror `raw/` into Dropbox (already pinned offline on this machine) and leave it out of git. The PDFs are copyrighted, so a public or even private GitHub copy is the wrong home, and 6.4 GB is past what GitHub handles well. **Cons:** Dropbox space (6.4 GB), and one more path the wiki session must know about; if moved rather than mirrored, the wiki's `raw/` links need a junction or a repoint.

