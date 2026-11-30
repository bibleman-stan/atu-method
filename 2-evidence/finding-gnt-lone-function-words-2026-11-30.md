# Finding — GNT lines that are a single function word (2026-11-30)

**Pinned:** `readers-gnt@e1ed5947`, live text `data/text-files/v1.5/grk/` (working tree clean).
**Scan:** `5-machinery/scripts/scan_gnt_lone_function_words.py` — calibrated in-script (must find Matt 4:4 L15 `Οὐκ`; must skip Matt 4:4 L14 `Γέγραπται·`, a one-word finite verb, which is a legitimate line). `--list` prints every hit.

## What it found

**75 deployed GNT lines consist of one closed-class word with no predicate:** οὐ 27 · οὐκ 19 · οὐχ 9 · μή 7 · ὡς 7 · καί 3 · αἵ 1 · οὐαί 1 · ἀμήν 1.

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

Board: "GNT: 75 lines that are a single function word (Matt 4:4 class)". Re-run the scan after the engine fix; it must report 0, or only `Ἀμήν`.
