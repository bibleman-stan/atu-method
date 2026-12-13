# TF 1.1 engine edit — two-lens gate (2026-12-13)

atu-method's gate on readers-bofm's TF 1.1 engine edit (design v5 + v5.1 addendum, approved with nine conditions in [tf-1-1-design-v5-audit-2026-12-12.md](tf-1-1-design-v5-audit-2026-12-12.md)). The edit was built in a scratch worktree at readers-bofm 116a0d5; the diff and gate notes sit in readers-bofm's private reviews folder. Two lenses ran in parallel, read-only, each calibrated in-script before reporting. Counts only.

## What the edit does

Adds a fourth element to the engine's `info` tuple at the two take sites (aside, seam): the string `"<pa>|<S-types>"`, where pa is the alnum character offset and S-types are the sorted, `+`-joined types of `score()`'s local set after the W143 trim. The piece stays a 3-tuple. The raw side record (`changed-*.json`) gains a `tf` field. No public label is written.

## Identity lens — identity holds

- Base vs base at PYTHONHASHSEED=0: 0 of 115 files differ (deterministic).
- Base vs edit with the key projected out: 0 of 115 differ. Unprojected, only `changed-oral.json` and `changed-silent.json` differ; every layout, log, `summary.json` and `split-drops.txt` is byte-identical.
- Planted decision change (every seam of one held verse barred, oral): 9 of 115 files differ, so the comparison catches a changed decision.
- No code reads the new element: the only reader in the engine is the side-record writer; every consumer of pieces unpacks three names; the two readers of `changed-*.json` read fields by name. One diagnostic probe will print the key.
- S-types come from `why[0]`, built by `score()` from its post-trim local set and never altered after; a taken break always reaches that line.
- Note: `-I` ignores PYTHONHASHSEED (it implies `-E`), so engine runs that need a fixed seed use `-B -s -P`; analysis scripts stay `-I`.

## Design-conformance and leak lens — conforms; one leak-gate blocker

- 9,470 taken breaks (5,623 oral, 3,847 silent) carry a well-formed key; 0 missing, 0 malformed, 0 on a break not taken, 0 offsets named by two rows in a verse. Hand-checked against the verse text on two verses.
- No Skousen-derived data reaches the key: traced inputs are the published-path text, the tracked parse cache and tracked audit files; observed file reads during probe runs touched nothing private; calibrated greps found no read of the Skousen break files in the engine's modules.
- **Blocker for the leak gate as m179 (a) designs it:** the engine reads a gitignored source-text folder (`data/text-files/v0-bofm-original/`) on every run, for the restored-verse check and the register stamp that sets a weight. A clean `git archive` cannot run the engine, so "exact recomputation from tracked public files" cannot run as designed. Sent to readers-bofm for the folder's source and status, the dependent outputs, and a tested proposal (track a small derived file, no text). If the answer touches m179 (a)'s wording it goes to Stan.
- Gaps for the first build gate: step provenance for moved breaks; derive engine-made-no-row from layouts; v5 line-start mapping (118 oral / 65 silent keys are not engine-output line starts); a latent empty-S-types path at the aside site the closed-vocabulary check must fail on; a must-find if SEAM_W143 ships; ledger figures restated at 116a0d5; keep the base-repeat and planted outputs; run `publish_edition --dry-run` on the edited tree; record PYTHONHASHSEED in the build output; the seam-type vocabulary admits `M88+S-c`, a describing relative carrying m88's clause default (readers-bofm a1np8g: 87 oral / 78 silent records relabelled from S-a, layout unchanged), and a ledger test asserts that no describing relative carries S-a (FW-BAR-REL: this seam "is never S-a"; readers-bofm Open-Work e6eebee points here).

## Blocker resolution (same day)

- **What the folder is.** readers-bofm's own README calls it the 2020 LDS base text, a local unedited reference. It has been gitignored since 2026-03-25 as reference text, not for any Skousen reason. The four Skousen restorations live in a separate tracked file, and their words are already public in v5.
- **The probe.** Every verse text the engine reads from that folder (6,604 of 6,604, restorations included) rebuilds exactly from the tracked parse cache by placing token forms at their offsets. A planted one-character change was caught. With the folder removed and the cache rebuild as fallback, a seeded engine run gave 0 of 115 files differing.
- **Decision (atu-method's).** `read_v0` uses the folder when present and the cache rebuild when absent. A clean `git archive` then recomputes every break from tracked files, which is m179 (a) as worded, so nothing goes to Stan. The text-integrity validator keeps the folder as an independent word source when present, because checking the cache against output built from the cache is circular. The site build's direct reads of the folder are out of scope for the TF leak gate.
- **New finding for m185 and the wiki.** The register classifier (`register_spans.py`) counts sentences and finds a verse's first sentence by punctuation regexes, and its register feeds the D4 weight. That may give punctuation more than the weak weight {FW-PUNCT} allows. Sent to the wiki as a question.
- **Commit.** The TF 1.1 engine edit is committed at readers-bofm 5c3222c. The seeded identity re-run on 82f2a78 gave 0 of 115 differing, with keys on 5,611 oral and 3,845 silent taken breaks.

## Verdict

The engine edit is approved to commit on its own, after the w172/w171 baseline lands, provided the identity gate is re-run on the post-baseline HEAD and stays 0 differ. The first build gate, the reader and the leak gate are separate gates; no `data/tf` 1.1 write until then.
