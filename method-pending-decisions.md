# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m183**)

## Open

### m182 - How far to extend the Skousen-wording scrub beyond edition-flags.json

**Ask:** m180 (a) scrubbed the six Skousen-derived clauses in `edition-flags.json` (readers-bofm commit 1656310; hold keys, class and the rest of each reason kept; no published line moves). The same class sits in other tracked files of the public readers-bofm repo (counts only, from readers-bofm): the exact clause "a break-position claim by verse" in `held-lines.json` (4 entries, reason text), `final-pins.json` (3 entries carry Skousen strings), `v0-skousen-restorations.json` (10 entries, a data file), 2-evidence documents (34 mentions in 3 files, listing verse keys beside the clause), and one print label in `bar_audit.py`; 227 tracked text files mention Skousen or Parry in all (1,880 mentions), mostly measured-results documents and code naming the witness, not break-position claims. History: the clause was added in 1 commit to `edition-flags.json` and appears in 6 commits across all files; no rewrite done. What should be scrubbed now?

**Options:** (a) scrub the data files' reason text now (`held-lines.json` 4, `final-pins.json` 3; reason text only, lines unchanged), and have readers-bofm read the 3 evidence documents and bring you a list of break-position claims before any edit; leave `v0-skousen-restorations.json`, the witness-naming code and the 227 files as they are for now; (b) (a) plus scrub the 3 evidence documents and the print label; (c) everything that states a Skousen break position anywhere tracked, then report; (d) stop at `edition-flags.json`.

**Recommendation:** (a). The two data files are the same class as the one you just ruled and carry reason text only, so the change is mechanical and moves no line. The evidence documents list verse keys beside the claim and need a read before an edit. `v0-skousen-restorations.json` is a data file whose nature I have not seen (restoration readings versus break positions) and that is a different question from break-position claims; it goes to you only after readers-bofm describes what its 10 entries hold, counts only.

**Why:** your standing rule is Skousen lines local only; this applies it to tracked files in order of how mechanical and how exposed each is, without reading or editing what has not been classified.

**Cons:** (a) leaves the evidence documents' claims public until the list comes back; any history exposure remains until you decide on a rewrite.

**Evidence:** readers-bofm report of 2026-12-12 (counts only); m180 in the decision log. **Follow-up counts (readers-bofm, 2026-12-12, nothing edited):** the three evidence documents carry the clause 34 times, but only 3 verse keys sit beside it (2 in one document, 1 in another; the third document's 31 are per-rule rate rows with no verse key), so the exposure there is small. `v0-skousen-restorations.json` holds 10 word-level restoration readings (fields: reference, operation, anchor, inserted words, source, clausal warrant), not break positions; whether its inserted words come from Skousen's text is not yet established, and your w280 rule forbids Skousen's wording in the public base, so readers-bofm is asked to say, counts only, how many entries cite which kind of source (manuscript or edition versus Skousen) before you decide on that file.
