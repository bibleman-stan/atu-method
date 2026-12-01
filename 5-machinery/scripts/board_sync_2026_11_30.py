#!/usr/bin/env python3
"""m29 step 1 (Stan, 2026-11-30): the board holds work, Pending-Decisions holds
rulings, nothing else does. One-shot: close board items the 2026-11-30 work
finished, and move every live item from memories/operational/_deferred_queue.md,
readers-bofm/4-process/05-pending-tasks.md and the decided-but-not-built
rulings onto the board.

Idempotent by title: an item whose title is already on the board is skipped.

    python board_sync_2026_11_30.py --dry-run
    python board_sync_2026_11_30.py
"""
import argparse
import json
import subprocess
import sys
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from seed_board import GH, OWNER, PROJECT, PROJECT_ID, FIELDS, OPTIONS  # noqa: E402

DONE = {  # existing title -> why it is done (verified 2026-11-30)
    "Decide: rewrite git history to purge colometry-canon.md?": "m13: moot, no rewrite",
    "Framework §1 NOT-list ruling": "m9: overtaken by m14 (b) + m27",
    "Create 5-machinery/, move scripts+tests, repoint the SessionStart hook": "5-machinery/ exists; hook registered (m18)",
    "Fix GNT pre-commit hook: gates data/text-files/v4/ (gone since 2026-05-24) -> v1.5/": "readers-gnt 3d73a245",
    "Fix inject_standing_defaults.py: reads a section that moved to atu-method/CLAUDE.md, injects nothing": "m18",
    "Restore loop_health SessionStart hook (lost in 2026-08-16 reinstall) - Stan applies": "m18",
    "Rewrite tanakh/gnt/lxx/vulgate CLAUDE.md: remove dead orchestrator hand-off + atu-method/docs/ paths": "m17",
    "loop_health: hook-wiring check + widen pointer lint to reader CLAUDE.md/indexes (calibrated)": "check_hooks + reader pass, both calibrated",
    "Triage the 43 parked items in _deferred_queue.md": "m29: moved onto the board 2026-11-30",
}
ARCHIVE = {  # decisions belong in Pending-Decisions, not on the board
    "Decide: greenfield vs new core": "is atu-method m11 (deferred by Stan)",
}
RETITLE = {
    "Non-finite predication — §7.3 audit + yardstick":
        "m1: non-finite predication — §7.3 audit + gold-yardstick measurement (central to m14)",
}

Q = "verify still live before acting (carried from a list last touched {})"
# (title, corpus, phase, blast-or-None, status, body)
NEW = [
    # ---- decided, not built (Decision-Log) ----
    ("m2: per-violation validator set-diff before touching bofm's 4 regressions", "bofm", "implementation", "autonomous", "Todo",
     "Decision-Log m2: never --update-baseline. Waivers in health-waivers.json hold the counts until this exists."),
    ("m15 (b): regenerate BoFM once, out of place, under the surviving rules", "bofm", "deployment", None, "Todo",
     "Waits on the readers-bofm a1–a23 port and the m14 amendment. Use regen_to_dir.py; never in place (Stan's Mosiah hand edits)."),
    ("m19: plant known over-merges in every over-merge audit", "cross", "design", "autonomous", "Todo",
     "After m14. Seed set drawn from Stan's surviving rulings; Stan approves it once."),
    ("m22: every ruling becomes a replayable test case", "cross", "design", "autonomous", "Todo",
     "After m14. Case format = readers-bofm a13 pin format; each case stamped with the criterion it was ruled under."),
    ("m31 step 1: answer Stan's 8 vault notes on framework §1–§2", "cross", "requirements", None, "Todo",
     "Drafted answers in .archive/reviews-2026-11-30/R7-citation-sweep.md §2. Before any relocation, so the notes keep their place."),
    ("m31 commit 1: relocate Greek ὅτι/deixis tests + BoFM English patterns out of framework §2", "cross", "design", None, "Todo",
     "Meaning unchanged. Greek → 1-method/binding-rules-greek.md (new); English → readers-bofm/1-method/colometry-canon.md. Keep §2/§2.1/§2.2/§7 numbers and heading text exactly."),
    # ---- review fixes (2026-11-30) ----
    ("Review fixes R4 — 2-evidence: Isaiah counts, deployment-status, Joüon §155o, Quirk miscitations, R6/R7 vs a21", "cross", "implementation", None, "In Progress",
     "Licensor share done (f0879f5: 2.08%). Report: .archive/reviews-2026-11-30/R4-docs-2-evidence.md"),
    ("Review fixes R3 — 1-method / 3-implementation: dead paths, 'three readers', v2-mine/v4, glossary", "cross", "implementation", None, "Todo",
     "Report: .archive/reviews-2026-11-30/R3-docs-1-method-3-implementation.md"),
    ("binding-rules-hebrew: B11 lemma הכיר can never match (BHSA lexeme is נכר) + B3/B5/B10 doc-vs-code", "tanakh", "implementation", None, "Todo",
     "R3 H1–H4. B11 is a code fix → §7.3 audit. B5 'prefix' is a substring match on a bare ב."),
    ("binding-rules-lxx: wrong test data (Gen 22:5, 22:7, 22:1 Voct) + stale PARKED status", "lxx", "implementation", None, "Todo",
     "R3 L1–L14. Projection is live; this catalog is not wired."),
    ("cross-corpus-principles: J1–J5 and §1.3a figure defaults written as break-licensors", "cross", "design", None, "Todo",
     "R3 C1/C2: contradicts framework §2.2 and m27 (J4 classical commata is one of m27's strikes). Fold into the m14 amendment."),
    ("Framework findings R1/R2/R7 → m14 amendment draft", "cross", "design", None, "Todo",
     "e.g. ἀμὴν λέγω ὑμῖν listed as frame-stands AND binds; causal כִּי fails vs γάρ/'for' pass; petucha/setuma 'author-placed' (Tov: scribal); 'deictic' should be 'anaphoric'. Reports in .archive/reviews-2026-11-30/."),
    # ---- from _deferred_queue.md ----
    ("Fix Gate 10 bypass #7 — Read must precede Edit (ordering ambiguity)", "none", "implementation", "hook", "Todo", Q.format("2026-06-05")),
    ("Fix Gate 10 bypass #8 — commit-message citations dodge the draft scan", "none", "implementation", "hook", "Todo", Q.format("2026-06-05")),
    ("BHSA-canon-migration: Tanakh word forms TAHOT → BHSA (823 verses, 3.5%)", "tanakh", "implementation", None, "Todo",
     "Forms only; breaks already shipped. JSONL pointer in memories/operational/_named_arcs.md."),
    ("Binding-engine extraction into atu_method/bindings/", "cross", "design", None, "Todo",
     "R3 A1: atu_method/adapters is a 304-byte stub; no binding code in the package today."),
    ("BoFM cross-verse bare-that class (18 verses, e.g. Alma 34:3+4)", "bofm", "design", None, "Todo",
     "Enumeration in git history of memories/operational/_deferred_queue.md. " + Q.format("2026-06-05")),
    ("BoFM cross-verse AICTP-frame class (Enos 1:1+1:2) — enumerate corpus-wide", "bofm", "design", None, "Todo", Q.format("2026-06-06")),
    ("BoFM reader UI: hide the empty verse marker after a cross-verse merge", "bofm", "implementation", None, "Todo",
     "Stan's call 2026-06-06: hide it. " + Q.format("2026-06-06")),
    ("Substrate-enrichment audit pipeline: fix defects 1–3 before corpus-wide rollout", "bofm", "design", None, "Todo",
     "Two-piece forward-closure test; cross-sentence closure; AICTP frame. " + Q.format("2026-06-06")),
    ("GNT v2 residuals: ὡς, intra-quote binds, long-period tail, _ENTREATY, performative", "gnt", "implementation", None, "Todo", Q.format("2026-06")),
    ("BoFM named residuals (incl. 2 Ne 8 poetry parallel-cola over-merge)", "bofm", "implementation", None, "Todo",
     "Re-situate under m27 (cues activate, grammar licenses) before acting. " + Q.format("2026-06")),
    ("BoFM take-a-look: Alma 32:13 causal-for, Alma 32:19 relative mid-break", "bofm", "implementation", None, "Todo",
     "Re-situate 32:13 under a21–a23 (reason clauses join by default) — the old expectation may be reversed."),
    ("BoFM swap lexicon: 7 EME thou-verbs missing from modern mode", "bofm", "implementation", None, "Todo",
     "mayest/mightest/beholdest/beheldest/knewest/deniest/commandest; archaic_normalize.gaps(). Stan's call (display change)."),
    ("GNT ὅτι: re-source bind/stand from Macula (rule/role/person), not lemma lists", "gnt", "design", None, "Todo",
     "Validate against the 41-verse change set. Relates to m31 (Greek tests leave framework §2)."),
    ("GNT lit-mined rule candidates (8) + validation oracles (2 Cor 10–13 gold, te'amim agreement)", "gnt", "requirements", None, "Todo",
     "Korpel/Marschall/Scheppers, 2026-05-26. Check each against m27 before testing."),
    ("PARKED: GNT μέν…δέ correlative split — needs 3 substrate gaps", "gnt", "design", None, "Todo",
     "§7.3 needs-revision 2026-06-03; reopen only after the substrate gaps exist."),
    ("PARKED: Tanakh B7 wəqatal-pair extension — 4 blocking §7.3 findings", "tanakh", "design", None, "Todo",
     "Includes a conflict with the hendiadys firewall (m27 family)."),
    ("EME-English and Latin binding-rule catalogs", "cross", "design", None, "Todo",
     "Greek catalog is covered by m31 commit 1."),
    ("Dir-name normalization: Tanakh v2/heb, BoFM v2 → framework stage names", "cross", "implementation", None, "Todo", Q.format("2026-06")),
    ("PARKED: LXX / Vulgate v1-substitutes (own treebank)", "lxx", "design", None, "Todo", "Parked behind BoFM."),
    ("Tanakh Aramaic portions: port the 9 structural B-rules (start with B1 or B6)", "tanakh", "implementation", None, "Todo",
     "Dan 2:4–7:28, Ezra 4:8–6:18, 7:12–26 held today. Range guard: tanakh_overrides.is_aramaic_verse()."),
    ("FEF/AICTP paper (JBMS): one-page parallel-examples evidence sheet", "bofm", "requirements", None, "Todo", Q.format("2026-06")),
    ("Stale-memory housekeeping: project_bom_reader, project_readers_nt, user_stan", "none", "implementation", None, "Todo", ""),
    ("tanakh-morph: audit residue (colour semantics, inf/ptc splits, lexicon link, channel map, cosmetic)", "tanakh", "implementation", None, "Todo", Q.format("2026-06-12")),
    ("tanakh-morph: known-words / vocab tracker", "tanakh", "design", None, "Todo", Q.format("2026-06-12")),
    ("tanakh-morph ROOT layer leftovers: pattern-vowel colouring, noun roots, prs features", "tanakh", "implementation", None, "Todo", Q.format("2026-06-13")),
    ("Pages workflow: bump actions off Node 20 (checkout/configure/upload/deploy majors)", "cross", "deployment", None, "Todo",
     "GitHub force-runs them on Node 24 today."),
    # ---- from readers-bofm/4-process/05-pending-tasks.md (2026-03) ----
    ("SECURITY: restrict the Google API key in annotations.js:26 (GitHub secrets alert)", "bofm", "deployment", None, "Todo",
     "Restrict in Google Cloud Console (Stan). " + Q.format("2026-03")),
    ("BoFM audio: generate remaining books with Samuel (2 Ne 6–33 first)", "bofm", "deployment", None, "Todo",
     "Credit-gated (~100k chars/month). Interacts with the 1.5 GB Pages-size decision. " + Q.format("2026-03")),
    ("BoFM audio: line-highlight sync drift (pericope headers throw off lineIndex)", "bofm", "implementation", None, "Todo", Q.format("2026-03")),
    ("BoFM: 1 Ne 6:1 text fix + audio re-patch", "bofm", "implementation", None, "Todo", Q.format("2026-03")),
    ("BoFM: KJV diff layer destroys ATU line formatting", "bofm", "implementation", None, "Todo", Q.format("2026-03")),
    ("BoFM: build_kjv_diff.py hard-coded session paths", "bofm", "implementation", None, "Todo", Q.format("2026-03")),
    ("BoFM: light-mode CSS check for new UI; surface book introductions", "bofm", "implementation", None, "Todo", Q.format("2026-03")),
    ("BoFM: Parry alignment as an ATU diagnostic (209 split candidates in 2 Ne)", "bofm", "requirements", None, "Todo",
     "Parry is an outside witness under m14 (b). " + Q.format("2026-03")),
]


def gh(*args):
    r = subprocess.run([GH, *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(f"gh {' '.join(args[:3])} failed: {r.stderr.strip()}")
    return r.stdout


def set_field(item_id, field, value):
    gh("project", "item-edit", "--id", item_id, "--project-id", PROJECT_ID,
       "--field-id", FIELDS[field], "--single-select-option-id", OPTIONS[field][value])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    items = json.loads(gh("project", "item-list", PROJECT, "--owner", OWNER, "--limit", "300", "--format", "json"))["items"]
    by_title = {i["title"]: i for i in items}
    # calibration: the board must contain a title we know is there, and must not contain a phantom
    if "Measure claim #6 — how much work does the bidirectional test actually do?" not in by_title:
        raise SystemExit("MISCALIBRATED: a known board title was not found — item-list parsing is wrong")
    if "zz phantom title zz" in by_title:
        raise SystemExit("MISCALIBRATED: phantom title matched")
    # idempotent rerun: an archived item is gone; a retitled one carries its new title
    for t in list(ARCHIVE):
        if t not in by_title:
            del ARCHIVE[t]
    for t in list(RETITLE):
        if t not in by_title and RETITLE[t] in by_title:
            del RETITLE[t]
    missing = [t for t in list(DONE) + list(ARCHIVE) + list(RETITLE) if t not in by_title]
    if missing:
        raise SystemExit("ABORT — titles not on the board:\n  " + "\n  ".join(missing))
    new = [n for n in NEW if n[0] not in by_title]
    print(f"done {len(DONE)} · archive {len(ARCHIVE)} · retitle {len(RETITLE)} · new {len(new)} (skipped {len(NEW) - len(new)} already present)")
    if a.dry_run:
        return
    for t in DONE:
        set_field(by_title[t]["id"], "Status", "Done")
    for t in ARCHIVE:
        gh("project", "item-archive", PROJECT, "--owner", OWNER, "--id", by_title[t]["id"])
    for t, nt in RETITLE.items():
        # draft items are edited by their DRAFT id (DI_...), not the board-item id (PVTI_...)
        gh("project", "item-edit", "--id", by_title[t]["content"]["id"], "--title", nt)
    for title, corpus, phase, blast, status, body in new:
        it = json.loads(gh("project", "item-create", PROJECT, "--owner", OWNER, "--title", title,
                           "--body", body or " ", "--format", "json"))
        set_field(it["id"], "Corpus", corpus)
        set_field(it["id"], "Phase", phase)
        set_field(it["id"], "Status", status)
        if blast:
            set_field(it["id"], "Blast radius", blast)
        print("  +", title[:90], flush=True)
    print("board sync complete")


if __name__ == "__main__":
    main()
