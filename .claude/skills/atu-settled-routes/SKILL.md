---
name: atu-settled-routes
description: The settled-decision detail for atu-method — closed routes, banked gold, parked work, the standing tactical answers (which parse is live, which Macula copy, where data lives), and the repo map of readers and live sites. Use before reopening or proposing any parser, substrate, treebank or bootstrap route; before naming a live parse, a Macula path or a data location; before saying which repo publishes which site; or whenever a closed route looks reopenable.
---

# Settled routes and repo map

Moved verbatim from `CLAUDE.md` on 2026-12-01 (decision m44: the constitution was 21,538 bytes, over its budget). `CLAUDE.md` keeps one-line headlines and points here; `memories/operational/_north_star.md` keeps the full record and warrants. **If something here looks reopenable, it isn't — bring it to Stan with evidence before touching.**

## Closed routes / banked-gold / settled tactical — DO NOT re-litigate

Headlines only; full record + warrants at [[memories/operational/_north_star.md|_north_star.md]] (mandatory orientation read). If something here looks reopenable, it isn't — bring it to Stan with evidence before touching.

- **CLOSED — BoFM *parser-training* route** (training a parser on out-of-register data to *replace* baseline Stanza). PCEEC-letters-trained parser lost a blind 2-adjudicator gate to off-the-shelf Stanza **21–6** (5–0 on polysyndeton). Register gap (letters ≠ scripture); encoder strength does not close it. Do NOT reopen without genuinely new *real in-register* gold — not another letters bootstrap, not a bigger encoder over the same supervision. **LLM post-editing of baseline Stanza output to `v0-cache/` is a distinct mechanism and is NOT closed (see "BoFM forward" below).**
- **TEMPERED — "BoFM mostly correct."** Per 2026-05-28 yardstick measurement: mostly-correct on SIMPLE verses; genuine both-direction defects on COMPLEX ones. Re-measure against the gold yardstick at `readers-bofm/private/substrate/emode-substrate/bofm-atu-gold-yardstick.json` — don't recite the stale framing. Detail at [[memories/operational/_north_star.md|_north_star.md]].
- **PARKED — LXX clause-syntax TF, Vulgate-OT, cross-corpus convergence query.** Inherit the closed bootstrap; do NOT start without real gold or a new reason.
- **BANKED real-gold — do NOT re-prove.** Hebrew/BHSA (live, Tanakh); GNT/Macula + CenterBLC-N1904 (`readers-gnt/private/substrate/N1904`); Vulgate-NT/UD_Latin-PROIEL → TF v0.1 (`readers-vulgate/data/tf/0.1`).
- **BoFM forward = three-lever framework over baseline Stanza** (none is the closed parser-training route): (1) `§2.2`-style **binding-rule additions** in `bofm_generate.py` (substrate-first permanent reader fix — try this first for any structural class); (2) **LLM-adjudicated UD-corrections to `v0-cache/`** (silver-tier semi-automatic treebank substrate via Sonnet+Opus + `validate.py` gate; primary value is TF-query consistency); (3) **`overrides.json` v2-spray** for judgment-residuals neither rule nor UD-correction reaches. Take what each lever reaches; accept the mechanical ceiling on what none does. Full record at [[memories/operational/_north_star.md|_north_star.md]].
- **Settled tactical (do NOT re-ask):** SUD = derived view of UD, not a fork (one parser on UD); each project's data lives in its own repo's `private/substrate/`; **genre is never an ATU criterion: never a genre label** (m47; w66 (7); no "prophetic oracle"-type holds); no git-history rewrite for method canon on public remotes (m13, 2026-11-30 — BoFM's rulebook is public at HEAD by the 2026-08-07 reorg; the sites publish only their guest lists); **BoFM live parse = `data/parses/v0-cache/<book>.json`** (lever-2-LLM-corrected; `bofm_generate.py` loads it and applies `parse_repair.py` at load) — `v0-cache-conllu/` is its CoNLL-U *export* and can drift from it; NEVER `data/parses/ensemble/stanza/<book>.conllu` (raw Stanza ensemble — superseded reference only). Any fabric-behavior diagnosis grounded in the raw ensemble parse is MOOT before audit. *(Corrected 2026-11-30 — this line named the export; `2-evidence/finding-bofm-parse-state-2026-11-30.md`.)* **GNT live Macula = `readers-gnt/research/macula-greek/SBLGNT/lowfat/`** (rich cltype/rule/role attributes), NEVER `biblical-corpora/.../sblgnt-lowfat/xml/` (lacks the rich attribute layer per 2026-06-03 Pipeline B finding).

## Repo map (atu-method's consumers)

| Repo | Role | Live |
|---|---|---|
| `atu-method` (this repo) | Methodology canon + shared binding-engine | — |
| `readers-tanakh` | Tanakh Hebrew + KJV | **tanakh-reader.com** |
| `readers-bofm` | Book of Mormon reader | **bomreader.com** |
| `readers-gnt` | Greek NT reader | gnt-reader.com |
| `readers-lxx` | Septuagint colometric reader (Gen+Ruth gold + Exod-Mal projection-v1) | **lxx-reader.com** |
| `readers-vulgate` | Latin Vulgate (NT gold UD_Latin-PROIEL) | vulgate-reader.com |
| `readers-gnt-morph` | GNT morph dashboard (separate from readers-gnt) | — |
| `rev-reader` | Revelation reader (separate) | TBD |
| `biblical-corpora` | Shared vendored clones: bhsa/macula-hebrew/greek-new-testament. Reader-specific substrate moved 2026-05-27 to each reader's gitignored `private/substrate/`. | — |
