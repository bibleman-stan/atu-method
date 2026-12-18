# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m211**)

## Open

### m210 — The "1830 rebuild" that relative-word tagging waits on: a new base text, or a layer beside the current one?

**Ask.** Relative-word tagging (you, via the wiki, 2026-12-11) is specified as "built into the UD and Text-Fabric rebuild on the 1830 text, not patched onto the current text". It has never started, and nothing can start it:
- there is no 1830 base text in readers-bofm (its v0 is the 2020 LDS text, `data/text-files/v0-bofm-original/` README line 9);
- the only 1830 text is the wiki's Wikisource transcription, which the wiki itself calls unchecked (98% aligned);
- nobody has decided what the rebuild is.

(readers-bofm, 2026-12-18, checked in its files.)

**Options.**
- **(a) A layer beside the current text:** the UD/TF tokens stay aligned to the current text, and the 1830 readings ride as a column. Relative-word tagging is built now, on the current parse. The words readers see do not change.
- **(b) A new base text from 1830:** the readers' words change to the 1830 wording. This first needs a checked 1830 source aligned word for word, then a full re-parse and re-layout.
- **(c) (a) now, (b) later** if you want the 1830 wording on the page; (b) stays its own decision.

**Recommendation: (a)** (moderate). It unblocks the tagging today with no change to what readers see, and keeps the 1830 question separate. (b) changes the text Stan reads and needs a source nobody has checked yet. **Cons:** if (b) comes later, the tagging must be carried onto the new tokens, which is mechanical but not free.
