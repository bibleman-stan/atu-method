# DISRPT 2025: discourse-unit data in 16 languages, and the trained segmenters

**What it is.** The DISRPT 2025 shared task's data: 39 datasets in 16 languages, each with discourse-unit segmentation (where each unit starts, or connective spans for PDTB-style sets) and relations. Every set comes as plain tokens (`.tok`) and UD-parsed (`.conllu`). The overview reports mean segmentation F1 of 91.57 on parsed input and 87.38 on plain text. Repository: https://github.com/disrpt/sharedtask2025.

**Why it is here.** Stan, 2026-12-18, relayed by atu-nlp-wiki: *"me asking for GUM doesn't mean i didn't want DISRPT - definitely we want all the datasets and materials needed to make the readers project successful"*. It feeds the w109 falsifier and a possible Test E for w347 (a public EDU segmenter scored against Stan's gold beside the engine). The English sets serve the BoFM first. The Greek-, Hebrew- and other-language sets serve the later readers. GUM itself is in [[2-evidence/external-gum.md|external-gum.md]].

**Where it lives.** `../biblical-corpora/disrpt-2025/`, a plain clone pinned at `502127398142` (2026-03-18, fetched 2026-12-18), 872 MB. Fetch or check it with `py -3 -I 5-machinery/scripts/fetch_disrpt.py` (`--verify` checks only; `--restore-gum` refills the Reddit text). It is never committed to a public repository.

**What is usable (measured at the pin):**
- **No text: 4 sets, LDC-licensed.** `eng.pdtb.pdtb`, `eng.rst.rstdt`, `tur.pdtb.tdb`, `zho.pdtb.cdtb`. Their words are underscores, and restoring them needs Linguistic Data Consortium source files we do not hold. Their structure (segment boundaries, relations, parse shapes) is present.
- **The two GUM-based sets** (`eng.erst.gum`, `eng.pdtb.gum`): Reddit text restored 2026-12-18 with DISRPT's own `utils/process_underscore_2025.py`, after Stan accepted Reddit's non-commercial terms. 1 blank word left of 250,290 in each, a literal underscore.
- **All other 33 sets have their text.** The English ones are GENTLE (erst, pdtb), SciDTB, COVID-DTB, STS, OLL, UMUC, STAC, MSDC and TED-MDB.

**Trained segmenters: not yet fetched; sources unconfirmed.** The wiki asked for at least the two best Task 1 systems named in the 2025 overview: DiscUT (MELODI; first on parsed input) and SeCoRel (AU-KBC; first on plain text). What is actually on Hugging Face, checked 2026-12-18:
- The `multilingual-discourse-hub` organization has one dataset (`disrpt`, Apache-2.0: the same data in parquet) and one model, `xlm-roberta-large-discret25`. That model is a text classifier (relations, not segmentation), and its repository holds no weights file.
- `poyum/test_discut`: a token classifier with weights and DISRPT 2025 evaluation scripts. Its card is the empty template, with no author, license or paper, so it is not confirmed as MELODI's DiscUT.
- `poyum/discut_connective`: a README only (CC BY-NC 4.0), with no weights.
- SeCoRel: no public model found under that name.

The wiki holds the overview papers and was asked for the exact links. No model is downloaded until its source and license are confirmed.

**Constraints on use.** As for GUM: any scoring against Stan's gold keeps w304 and w323, and uses frozen dev chapters only until w347 is decided.
