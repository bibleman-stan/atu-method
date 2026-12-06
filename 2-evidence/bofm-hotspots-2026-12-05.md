# BoFM hotspots: where the ATU decisions are measurably harder (2026-12-05)

Stan's question: *"are there book of mormon 'hotspots', meaning places/books where the ATU decisions are quantifiably harder/trickier than others"*. Measured by atu-method with `5-machinery/scripts/bofm_hotspots.py` (calibrated in-script: 1 Ne 4:17 must differ from Skousen, some verse must match exactly, 1 Ne 1:1 must carry parse corrections). Counts only; Skousen's lines stay local.

## Signals (per verse, then per book and chapter)

- **W, witness disagreement**: 1 − F1 between the published breaks and Skousen's, where the verse text is the same. Two careful lineators diverging is the most direct measure of a hard *ATU* call.
- **P, parse damage**: audited UD-correction tokens per verse (readers-bofm `data/parses/audited-tokens.json`). A measure of how hard the text is for the *parser*, not for the reader.
- **H, held share**: the UD fold changed the verse's build. Correlated with P (Spearman 0.58 across chapters) because the fold *is* the corrections, so it is not independent evidence.
- **G, gate difficulty**: Stage B 2026-12-05 outcome (reject or doubt) among held verses only. A biased sample (only verses the fold changed), shown as context.

## Findings

1. **Books are not hotspots; chapters are.** Book-level W runs 0.25–0.33 for every book with more than 200 verses; P 2.85–3.95 tokens per verse. Enos, Jarom, Omni and Words of Mormon are too small to read.
2. **Highest human disagreement (W, chapters with 10+ comparable verses; corpus mean 0.29, sd 0.07):** 3 Ne 5 (0.49), Alma 40 (0.49), Jacob 2 (0.46), 3 Ne 9 (0.45), Alma 59 (0.45), 2 Ne 17 (0.45), 3 Ne 10 (0.44), Alma 63 (0.44), Hel 16 (0.42), 2 Ne 18 (0.41), Hel 3 (0.41), 3 Ne 16 (0.41). Each rests on about 13–37 verses, so the ranking near the top is noisy; the band is what is real.
3. **Lowest:** Alma 11 (0.09), Mosiah 14 (0.09), 3 Ne 22 (0.12), 2 Ne 23 (0.13), Mosiah 16, 2 Ne 28 (0.16).
4. **High on both W and P** (two independent kinds of difficulty): Mosiah 3, Mosiah 5, Hel 15, 3 Ne 9, 3 Ne 16.
5. **The two difficulties barely overlap**: W vs P, Spearman 0.12 across chapters. What is hard for the parser is mostly not what is hard for a reader. Verse length does not explain W either (0.14).
6. **The Isaiah chapters split.** The ones Skousen and the published edition agree on most are the strongly parallel poems (Mosiah 14 = Isaiah 53; 3 Ne 22 = Isaiah 54; 2 Ne 23 = Isaiah 13); 2 Ne 17–18 (Isaiah 7–8, narrative with embedded oracles) are in the top band.

## What this is not

- **Not a criterion.** Genre is never an ATU criterion; the chapters are named to say where review effort pays, not to license any rule keyed to content.
- **Not a cause.** Why these chapters are hard is a hypothesis to test, not a finding: candidate structural drivers are relative-clause chains, embedded speech frames and vocatives, and fronted frames. The test is to regress W on per-verse structural counts from the parse.
