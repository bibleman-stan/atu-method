# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m215**)

## Open

### m211 — Should a ship be refused while old owed work sits untouched?

**Ask.** The wiki's audit (atu-nlp-wiki `admin/dropped-work-audit-2026-12-18.md`, fix 3) found owed work dropping out because nothing ever blocks on it: alarms print and are passed over (w300 sat "applied" while unapplied; the m147 review was missed).

**Options.**
- **(a) An aging gate on ship commits:** a ship is refused while any owed row older than 5 days has no movement and no dated park reason. Bypass marker `owed-ok`, with a reason.
- **(b) Report only:** the oldest rows print at every session start (fix 2, being built), but nothing blocks.

**Recommendation: (b) for one week, then (a)** if the oldest rows have not moved (moderate). The register is new, and blocking on a list that is still being filled could stop good ships over bookkeeping. **Cons:** a week more of rows that can be passed over.

### m212 — Should one builder slot in three go to owed work that moves no lines?

**Ask.** m190's rule sends builders only to work that moves published lines; m209 measures turnaround to a live fix. Together they starve parse fixes and records that move nothing (w300, C6a, the C2 overlay), and those items age out (audit cause 2). This amends m190.

**Options.**
- **(a) One slot in three** goes to the oldest owed item that moves no lines.
- **(b) Keep m190 as ruled.**

**Recommendation: (a)** (moderate). These items are what keep the parse trustworthy, and the remeasure shows that work pays. **Cons:** a third less builder time on line-moving fixes.

### m213 — May parse records that move no line ship without the two-lens verse gate?

**Ask.** A parse correction that moves no published line still waits for the two-lens verse gate, which has nothing to read. That holds up line-neutral records such as w300's 38.

**Options.**
- **(a) A mechanical gate for zero-reach records:** an identical dry run (no line moves, proved byte for byte), udtools no worse, and every calibration passing. The two lenses stay for anything that moves a line.
- **(b) Keep the two lenses for all records.**

**Recommendation: (a)** (strong). The lenses judge lines, and these records change none. The dry-run proof is stronger evidence of "no line moves" than a reader's look. **Cons:** a record could change a parse that TF queries read without any reader seeing it. udtools and the calibrations are the check there.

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

**Ground from the wiki (2026-12-18).** The current text is an edited text. The 1837 editors changed *which* to *who* or *whom* at about 954 sites (a published count, Skousen 2009, p. xxxvi; strong on the fact). So tagging on the current text records the editors' relative at those sites, not the book's own. That is harmless for line rules, since no known rule reads *which* vs *who*. It is wrong for any claim about the book's own relative usage.

**Recommendation: (c)** (moderate; changed from (a) on the wiki's ground). Build the layer now (a), with a field flagging the sites where the earliest text's relative differs, filled once a checked alignment exists. Decide (b) separately after that. **Cons:** the flag field stays empty until someone checks an 1830 alignment, which nobody owns yet.
