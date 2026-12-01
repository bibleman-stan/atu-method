# Finding — GNT lines that are a single function word (2026-11-30)

**Pinned:** `readers-gnt@e1ed5947`, live text `data/text-files/v1.5/grk/` (working tree clean).
**Scan:** `5-machinery/scripts/scan_gnt_lone_function_words.py` — calibrated in-script (must find Matt 4:4 L15 `Οὐκ`; must skip Matt 4:4 L14 `Γέγραπται·`, a one-word finite verb, which is a legitimate line). `--list` prints every hit.

## What it found

**82 deployed GNT lines consist of one closed-class word with no predicate:** οὐ 27 · οὐκ 19 · οὐχ 9 · μή 7 · ὡς 7 · οὐχί 5 · καί 3 · αἵ 1 · οὐαί 1 · οὐκέτι 1 · μηκέτι 1 · ἀμήν 1. *(First count 75 — the scan's word list lacked οὐχί, οὐκέτι, μηκέτι; corrected the same day when the engine test surfaced them.)*

Each fails framework §2.1 forward closure: a line with no predication is not a line. Matt 4:4 `Οὐκ`, already on the board as an m14-audit defect, is one instance of this class, not a one-off.

## Shape (12 sampled in context, not all 75 read)

- **A negator split from a "not X but Y" contrast** — the dominant shape. Matt 5:17 `οὐκ` / `ἦλθον καταλῦσαι` / `ἀλλὰ πληρῶσαι·`; John 1:8 `οὐκ` / `ἦν ἐκεῖνος τὸ φῶς,` / `ἀλλʼ ἵνα μαρτυρήσῃ…`; Matt 9:12 `Οὐ` / `χρείαν ἔχουσιν…` / `ἀλλὰ…`; 1 Cor 12:15 `οὐ` / `παρὰ τοῦτο οὐκ ἔστιν…`. The negator scopes over the whole contrast, and the engine cuts it off the front.
- **A prohibitive split from its verb:** John 19:21 `Μὴ` / `γράφε·`.
- **A subordinator or conjunction stranded:** Rom 1:9 `ὡς` / `ἀδιαλείπτως…`; Rev 2:28 `ὡς` / `κἀγὼ εἴληφα…`; Gal 1:9 `καὶ` / `ἄρτι πάλιν λέγω`; Matt 23:32 `καὶ` / `ὑμεῖς πληρώσατε…`.
- **A relative pronoun stranded:** Mark 15:41 `αἳ` / `ὅτε ἦν ἐν τῇ Γαλιλαίᾳ ἠκολούθουν αὐτῷ`.
- **An interjection alone:** Luke 6:25 `οὐαί,` — against framework §2 step 1 (an interjection never stands as a line by itself).
- **Judgment case:** Rom 16:24 `Ἀμήν.` — a liturgical close (in a bracketed variant); a whole response, not obviously a defect.

## Cascade mode

**(a) deterministic rule.** One rule decides every instance: a line consisting only of a closed-class word fails §2.1, so it joins the line after it. A negator, subordinator, conjunction or relative belongs with the clause it heads; an interjection joins its frame. The fix belongs in the GNT engine — likely the break emitted before a correlative `ἀλλά` or a following clause — not in 75 hand-pins. The Rom 16:24 `Ἀμήν` case is the single judgment call.

Board: "GNT: 75 lines (82 after the scan fix) that are a single function word (Matt 4:4 class)". Re-run the scan after the engine fix; it must report 0, or only `Ἀμήν`.

## Diagnosis (same day) — the cause is one guard in the generator

`readers-gnt/5-machinery/scripts/sblgnt_generate.py:648–660`, `merge_line_end_leaders` → `is_stranded_neg` (rule R4: a line ending on a negator merges forward into the clause it negates). Line 652 reads `if not is_neg or len(ws) == 1: return False` — **a negator that is the whole line is exempted from the rule written to catch it.** The exemption protects nothing: a one-word answer such as `Οὔ.` is already skipped by Filter A (sentence-terminal), two lines below.

**Test (no repo file written):** the generator was run over all 260 chapters twice, as is and with `or len(ws) == 1` removed (`scratchpad/gnt_r4_test.py`).
- Current generator reproduces live exactly in 248 chapters; 12 differ (john-04, john-09, acts-14/17/20/21/28, rom-09, gal-02, heb-03, jas-02, 1john-05).
- The fix changes **58 chapters**, every change the same shape: a lone negator joins the clause it negates — Matt 4:4 `Οὐκ ἐπʼ ἄρτῳ μόνῳ ζήσεται ὁ ἄνθρωπος,`; Matt 5:17 `οὐκ ἦλθον καταλῦσαι`; John 1:8 `οὐκ ἦν ἐκεῖνος τὸ φῶς,`; John 19:21 `Μὴ γράφε·`; Luke 1:60 `Οὐχί, ἀλλὰ κληθήσεται Ἰωάννης.` All 58 diffs read by Claude; no other change.
- **All 69 lone-negator lines are cleared.** The 13 left are the other shapes: ὡς ×7, καί ×3, αἵ, οὐαί, ἀμήν — a second rule (or per-instance), not this fix.

**To ship (needs Stan's go — a push to readers-gnt publishes the site):** apply the one-line fix; regenerate the 57 patched chapters that reproduce exactly; hand-join the one line in John 9 (live differs from the generator by 194 lines there, so it must not be regenerated); regenerate the KJV English for the affected books (`regenerate_english.py --book …`, which aligns English line-for-line to the Greek) and confirm only the changed chapters move; run readers-gnt's gates and `build_books.py`; push; verify the live site.

## Shipped (2026-12-01)

**Live on gnt-reader.com** (`readers-gnt@49d050ad`; Stan: *"ship it"*, then *"refresh the GNT baseline"*). All 69 lone-negator lines joined. The KJV English was kept in step by a verse-level splice: regenerated English only for the 69 verses whose Greek changed, each with English lines equal to Greek lines and the same English words; 46 of them regain the KJV word order the old lone "not" line had broken (Matt 4:4 "Man shall not live by bread alone,").

The validator baseline was first refreshed at HEAD as its own commit (`readers-gnt@05a914fd`; drift from the months the gate was blind). Against it the fix moved exactly one count: M4-GNT-1 +1, a review flag on Gal 3:16 — a pre-existing frame + verbless-citation bind that the joined negator made visible (on the board, not hand-patched). Pages verified: 30/30 guest-list files byte-match the commit, 11/11 non-site files return 404, Matt 4:4 live in Greek and English.

**Still open:** the 13 non-negator lone lines (ὡς ×7, καί ×3, αἵ, οὐαί, ἀμήν) — a second rule (board).
