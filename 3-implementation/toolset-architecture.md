# Toolset Architecture — Mechanical-First Pipeline

This document specifies the pipeline implementation. The framework spec ([`framework.md` §3](<../1-method/framework.md#§3 Architecture — mechanical-first>)) defines the v0→v4 stages; this document specifies WHAT each stage runs.

The pipeline is **mechanical-first**: parse-derived clause units are merged into ATU candidate groups by feature-driven binding rules. LLM adjudication is OPTIONAL and narrow-task. Editorial review handles residuals.

---

## v0 — Source text

Per-corpus canonical text with verse markers:

| Corpus | Source | Path convention |
|---|---|---|
| Tanakh | Westminster Leningrad Codex (WLC) | `data/text-files/v0/prose/{book-folder}/{book-stem}.txt` |
| GNT | SBLGNT | `data/text-files/v1.5/grk/…` (live; the `v4` name was retired 2026-05-24) |
| BoFM | 2020 LDS Book of Mormon | `data/text-files/v5-published/` (live, pure-method; was `v2/`, m42) |
| LXX | Rahlfs-Hanhart | `data/text-files/v1.5/` (live) |
| Vulgate | Stuttgart | `data/text-files/v1.5/` (NT live) |

The v0 file is verse-level (one verse per paragraph, headed by `BB:NN` verse marker). No pre-applied segmentation.

## v1 — Parse-derived clauses

Each language uses its own parse layer:

| Corpus | Parse layer | Clause unit | Tooling |
|---|---|---|---|
| Hebrew | BHSA (ETCBC) | `clause_atom` | Text-Fabric |
| Greek | Macula Greek (Clear-Bible) | clause node | XML / direct read |
| EME English | Stanza CoNLL-U | sentence | parsed directly |
| Latin | UD_Latin-PROIEL (NT gold) | clause | UD tools |

For Hebrew specifically, v1 extracts each `clause_atom` with these features:
- `cid` — BHSA node id
- `verse` — chapter:verse
- `typ` — clause type (Way0, WayX, WXQt, xQt0, Voct, Defc, NmCl, etc.)
- `rela` — relation to mother clause (Cmpl, Attr, Adju, etc.) — *empty in every pilot extract (359 records checked 2026-11-30): BHSA stores `rela` on `clause`, not `clause_atom`*
- `head_verb_lemma` — lemma of clause's predicating verb
- `text` — pointed Hebrew text

Output: JSONL with one record per parse-derived clause, in document order.

## v2 — Binding rules (was v1.5)

A small catalog of binding rules merges adjacent v1 clauses into ATU candidate groups. Each rule:

- Fires based on parse-derived features (clause type, head lemma, text-prefix after pointing-strip)
- Is justified by the bidirectional test
- Operates only within a single verse (no cross-verse binding)

For Hebrew, see [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md) for the 13 live rules (B1–B14; B4 retired).

Output: JSONL with one record per ATU candidate group + binding-history per group.

## v3 — LLM adjudication (optional; was v2)

When the mechanical layer's output diverges from editorial expectation on specific patterns (e.g., length-dependent restrictive ʾăšer), narrow LLM calls can adjudicate:

- One call per ambiguous group, with 2-3 prior groups as context
- One narrow question (e.g., "how many ATUs in this group, with which split points?")
- 3 independent passes; aggregate to UNANIMOUS / MAJORITY / ALL-DISAGREE

The LLM does **not** do chapter-level rendering. Its scope is narrow per-group adjudication on flagged residuals.

For pilots and validated chapters, the mechanical layer alone is publishable. v2 is reserved for production scaling where edge cases recur.

**Dispatch options:**
- Direct API call via `anthropic` SDK (requires `ANTHROPIC_API_KEY`)
- Agent-dispatch from a host Claude Code session (no external API key needed)

## v4 — Editorial review (was v3)

The editor sees:
- The mechanical-first ATU group sequence (v2 output)
- Any v3 LLM verdicts on residuals
- Flagged-uncertain cases

Editor produces the final ATU rendering, committed to the corpus's published folder (`data/text-files/v5-published/` in BoFM; the others keep their current names until renamed under m42).

For chapters where the editor has produced a hand-validated rendering, v0-v2 serve as a comparison cross-check (see `v3_three_way_compare.py` in the pilot).

---

## Coarse-anchor principle

The mechanical signal should be the COARSEST reliable signal. Finer signals (te'amim, editorial punctuation) are informational, not adjudicative.

| Signal | Role |
|---|---|
| Versification | Hard upper bound on ATU spans in the *mechanical* layer (no binding crosses a verse); the v4 editorial cross-verse exception is framework §3 |
| Parse-derived clauses (BHSA / Macula / CoNLL-U) | Primary mechanical unit (clause-atom) |
| Te'amim / cantillation | Informational (performance/breathing anchors, not cognitive) |
| Editorial punctuation (KJV, Stephanus, Masoretic) | Calibration evidence at audit time only; not piped into pipeline |
| Strong's / TAHOT / TAGNT alignment | English-layer rendering (separate concern from ATU segmentation) |

---

## Pilot artifacts

The pilot scripts at `readers-tanakh/2-evidence/atu-pilot-mechanical-first/` are the reference implementation:

| Script | Stage |
|---|---|
| `build_baseline_docx.py` | Generates 3-layer cold-eye docx (Hebrew / transliteration / KJV) |
| `v1_extract_clauses.py` | v0 → v1 (BHSA clause-atom extraction) |
| `v1_5_apply_bindings.py` | v1 → v2 (binding rules applied; the script name keeps the old number) |
| `v2_llm_atu_judgments.py` | v2 → v3 (Opus 3-pass; optional; old number in the name) |
| `v3_three_way_compare.py` | Compare pipeline / cold-eye / LDHB |
| `parse_ldhb.py` | Parse LDHB markup for calibration |
| `pilot_config.py` | Single source of truth for chapter selection |

Each script reads from `pilot_config.py` for chapter-specific paths. To run on a new chapter: edit `pilot_config.py`'s 5 lines (BOOK_NAME, CHAPTER_NUM, BOOK_FOLDER, BOOK_FILE_STEM, CHAPTER_DISPLAY).

---

## Productization (TODO)

The pilot scripts are research-quality. Productizing for full-corpus rendering requires:

1. **Batching across chapters** — currently config is single-chapter; needs orchestration
2. **Integration with `refresh_book.py` cascade** — automatic v0→v2/heb pipeline triggering
3. **Regression fixtures** — per-binding-rule test cases
4. **Cost / time monitoring** — for any v3 LLM scale-up

These are engineering moves, not methodology moves. *(The criterion itself is under amendment — m14 (b), 2026-11-30.)*

---

## Cross-references

- [`framework.md`](../1-method/framework.md) — methodology specification
- [`binding-rules-hebrew.md`](../1-method/binding-rules-hebrew.md) — the 13 live rules (B1–B14; B4 retired)
- [`apparatus.md`](apparatus.md) — scope statement
- [`methodology-position.md`](../4-process/methodology-position.md) — LDHB relationship
