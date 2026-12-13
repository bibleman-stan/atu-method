# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m177**)

## Open

### m175 — How to carry w297 (a), since the structural exclusion cannot be built from the parse

**Ask:** you ruled w297 (a): the comma-set appositive (the Son of God, the Father of heaven and earth) is not w231's God-the-Father expression, and the four held verses leave the set-expressions hold. readers-bofm found the exclusion cannot be a pure parse test: all 17 occurrences of the phrase in the corpus have the Father as an appositive in the parse, comma or not, and the appositive's head does not separate the 10 comma-set from the 7 no-comma sites; only the comma does, which FW-PUNCT bars as a rule test. Removing the four from the hold alone makes the step join them (wrong direction). Four are already published broken. How is the ruling carried?

**Options:** (a) leave the four in the set-expressions hold as they are (the published lines are already the broken ones, so the ruling's effect holds) and record w297 as the hold's reason; (b) add a comma test as a documented narrow exception to FW-PUNCT (it also reaches Hel 14:12 and the vocatives "O God, the Eternal Father" in Moroni, which you would then decide); (c) a hand list of the five verses as a pin-like fallback with a named exit.

**Recommendation:** (a). Nothing joins them, no line changes, no FW-PUNCT exception; revisit if a parse feature that separates the construction appears.

**Why:** the ruling is about the construction, but no parse feature separates it from the no-comma title today.

**Cons:** (a) keeps four verses in a hold whose stated reason no longer matches the ruling; (b) breaks the never-key-on-punctuation rule; (c) is a one-off carve-out.

**Evidence:** readers-bofm w297 report (counts only); wiki w297 note. Wiki wording point (2026-12-12): keep Stan's classification in the framework (the comma-set appositive is not w231's expression) and describe the hold as an implementation limit (the engine cannot tell the 10 comma-set sites from the 7 no-comma ones without the comma, which FW-PUNCT bars), not as a set-expression finding; if a non-punctuation discriminator is found, bring it back.

### m176 — What the public TF calls a break in a held, pinned or overridden verse

**Ask:** TF 1.1 labels each break `input`, `engine`, `derived` or `unmapped`. About a third of verses (held, pinned, overridden) take their final lines from earlier published lines or hand breaks, applied after the engine. The v3 design called these `input`; both audit lenses found that false for held lines and a leak (a long verse with no `engine` label is a tell). What do you want the public module to say about them?

**Options:** (a) a coarse public field: `engine` only where the verse is not curated and a row reconciles, otherwise `other`; curated identity and per-step detail stay private; (b) a separate public value `curated`; (c) label them `input` as designed.

**Recommendation:** (a). It is the cheapest and most private (m174 (a)), exposes no curated set, and loses only richness the published reader does not use. (b) publishes the curated set by itself; (c) is untrue for held lines.

**Why:** the published reader gains nothing from the finer public label; the risk is leaking which verses are hand-curated.

**Cons:** (a) cannot answer a public "how many breaks did the engine make?" for curated verses; that stays a private count.

**Evidence:** `2-evidence/tf-1-1-design-v3-audit-2026-12-12.md` (blockers 1 and 4).

