# GUM: an English reference for UD parses and discourse units

**What it is.** The Georgetown University Multilayer corpus (GUM): English, with Universal Dependencies parses and RST discourse units (EDUs) on the same documents. Cite Zeldes 2017, *Language Resources and Evaluation* 51(3): 581–612. Repository: https://github.com/amir-zeldes/gum.

**Why it is here.** Stan, 2026-12-18, relayed by atu-nlp-wiki: *"tell method to bring in the gum data in the appropriate place"*. The wiki wants it as the reference for how UD parses map onto EDU boundaries. That serves the falsifier "is the ATU just an EDU" (w109) and a possible Test E for w347 (a public EDU segmenter scored against Stan's gold beside the engine). Stan has not yet ruled on those tests; this note only places the data.

**Where it lives.** `../biblical-corpora/gum/`, a plain clone beside BHSA, Macula Hebrew and the Greek New Testament. It is pinned at commit `1d999e5a0327` (2026-11-10, fetched 2026-12-18), about 1 GB. Fetch or check it with `py -3 -I 5-machinery/scripts/fetch_gum.py` (`--verify` checks only). The script checks the pin and the counts below, and calibrates on a known EDU mark and on a Reddit placeholder.

**What is in it (measured at the pin):**
- `dep/`: 301 UD documents in CoNLL-U, 275 GUM and 26 GENTLE.
- `rst/rstweb/`: 301 RST trees (`.rs4`), one per document.
- `rst/disrpt/`: the DISRPT shared-task files, with EDU starts marked on the UD tokens themselves (`Seg=B-seg` / `Seg=O` in MISC). There are 275 documents in train/dev/test (211/32/32), about 273,000 tokens and about 35,000 EDU starts. **This is the folder the UD-to-EDU question needs:** a segment boundary and a dependency tree on the same token.

**Licensing, and why none of it is committed.** The annotations are CC BY 4.0. The texts follow their sources: academic, court and Wikinews texts are CC BY; Wikipedia and Wikivoyage are CC BY-SA 3.0; fiction, wikiHow, letters, essays and podcasts are non-commercial share-alike. Every one allows redistribution with attribution, but the public repositories carry only this note and the fetch script, never the data. **Reddit:** the 18 `GUM_reddit_*` documents have underscores in place of their words. Their text needs Reddit's API (`get_text.py`) and is non-commercial only. It is not fetched, and any analysis must skip those documents or say it includes placeholders.

**Constraints on use.** Anything that later scores an EDU segmenter against Stan's gold keeps w304 (no agent reads an unscored test chapter's marks) and w323 (no pending retest's lines), and uses frozen dev chapters only until w347 is decided (gold-study skill). The wiki also names the DISRPT 2025 data and trained segmenters (huggingface.co/multilingual-discourse-hub). Stan asked for GUM only, so those are not fetched.
