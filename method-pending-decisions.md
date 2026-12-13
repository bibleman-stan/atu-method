# Pending Decisions — atu-method

Open decisions waiting on Stan; close one by ID. Ruled ones: [`method-decision-log.md`](method-decision-log.md). How this file works: [`4-process/decisions-convention.md`](4-process/decisions-convention.md). (next: **m188**)

## Open

### m187: keep fixed grounds, theory switches and rollout switches apart in canon and code (opened 2026-12-13)

**Ask.** Stan, 2026-12-13: *"some of my breaking decisions are theory-based (i.e. FACs represented as complete lines or not) … some of those can and should be dynamic … others are fixed (i.e. a definitino of a clause, what chafe says the attn window is, etc.) … being clear aout that and letting those differences crystallize is important"*. Today the code does not tell these apart. m185 (3) (switch retirement) would delete a theory switch along with the rollout switches. Background: [component-map.md §3](3-implementation/component-map.md).

**Options.**
- **(a) Three kinds, kept apart. (Recommended.)**
  - Every setting the rules read is labelled in the framework as one of: a *fixed ground* (a constant, with its source); a *theory switch* (a named setting tied to one claim on the wiki's thesis page, its value set by the wiki, kept permanently, and buildable both ways so the two layouts can be witnessed side by side); or a *rollout switch* (retired under m147 (4) / m185 (3)).
  - readers-bofm keeps theory switches in a separate list in `edition-flags.json`, which retirement never touches.
  - **One switch per thesis claim, not per rule.** The wiki's kind list (2026-12-13, `atu-nlp-wiki/admin/kind-sort/kinds-2026-12-13.md`) names seven, TC1–TC7, each flipping every rule under it. Your FAC example is TC1 (openings). Which rules count as theory-dependent is the wiki's call; you confirm the switches under w309 (parked).
  - m185 (3) retires no flag whose rule the list marks T. readers-bofm has agreed.
- **(b) Tag only, no mechanism.** Mark each rule's kind in the framework, but keep the code as it is. This is cheaper. A change of theory would still mean editing code, and retirement could still delete a theory switch unless someone remembers.
- **(c) Leave as is.**

**Why (a).** It lets a theory choice be tested rather than frozen. A fault can then be placed (component-map §5): a line that is wrong under a theory switch is evidence about the thesis, not a rule to patch. It also protects the switches m185 (3) would otherwise delete.

**Cons.**
- More build variants to keep.
- "Dynamic" could become a way to avoid deciding. The guard: every theory switch names its thesis claim and the witness that could settle it, and its default is the current ruling.
- It delays m185 (3) until the wiki's list exists.

