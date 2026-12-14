"""gold_commentary.py - the verse-by-verse commentary on Stan's gold lines, private tier (m195 (a), Stan 2026-12-14).

For each readable frozen verse: Stan's lines, how he got there (the site's pre-filled lines against his committed marks),
his own reasons and notes, and every contested gap - one where anyone breaks: Stan, the engine as published before the
gold layer (v5-pregold), Skousen, Parry, or the site's lines he started from. Each contested gap names its construction
(from the live parse, the patterns tracker's label and ID), the witnesses (yes/no only, never their lines), the 1830
punctuation, any method challenge on it with Stan's answer and its class question, and the wiki's grounding for the
construction (work, printed page, side). The sources are quoted once per chapter at the end.

Not yet: which rule took or refused each break. That needs the per-gap rule trace (gold-study build plan (a)); until
then the rule line reads "rule trace pending" unless a challenge names the rule.

Never shown: a verse awaiting Stan's blind retest (w304 (2)(a)), and a test chapter before its one score (w304). The
output is private: it goes to <gold>/commentary/<chapter>.md and refuses inside any git repository. Theory and grounding
are the wiki's (w25); this script only assembles. Run with no arguments (locations from ~/.gold-study.json).
"""
import json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gold_snapshot import local_config, retest_pending, withhold  # noqa: E402
from gold_challenges import violation, lines_of, in_repo, engine_label, load_checks  # noqa: E402
from gold_patterns import collect, calibrate as patterns_calibrate  # noqa: E402

SAY = {"b": "break", "j": "join", "u": "unsure"}


def contested(stan, eng, sk, pa, prefill):
    """A gap is worth a comment when anyone breaks there, or Stan was unsure, or the site's lines he started from broke."""
    return stan in ("b", "u") or "b" in (eng, sk, pa) or prefill


def wit(v):
    return "no data" if v is None else ("breaks" if v == "b" else "joins")


def calibrate():
    ok = patterns_calibrate()
    ok &= contested("b", "j", "j", "j", False)            # must-find: Stan's own break
    ok &= contested("j", "j", "b", None, False)           # must-find: only Skousen breaks
    ok &= contested("j", "j", "j", None, True)            # must-find: Stan removed a break the site had
    ok &= not contested("j", "j", "j", "j", False)        # must-not: everyone joins
    ok &= not contested("j", None, None, None, False)     # must-not: no witness at all and Stan joins
    held = {"1 Ne 1:18", "1 Ne 1:1"}
    ok &= withhold("as at 1:18 the break", held).startswith("[withheld")       # must-find: short form
    ok &= withhold("see (1:1) here", held).startswith("[withheld")             # must-find: short form in brackets
    ok &= withhold("1 Ne 1:18 departs", held).startswith("[withheld")          # must-find: full form
    ok &= withhold("at 1:19 and 2:16", held) == "at 1:19 and 2:16"             # must-not: 1:19 is not 1:1
    ok &= withhold("at 11:18 and 21:1", held) == "at 11:18 and 21:1"           # must-not: other chapters' numbers
    print(f"gold_commentary calibration (contested gap must-find x3, must-not x2; withheld note must-find x3, must-not x2): {'pass' if ok else 'FAIL'}")
    return ok


def main():
    if not calibrate():
        sys.exit("refusing: calibration failed")
    cfg = local_config()
    gold = Path(cfg["gold"])
    if in_repo(gold):
        sys.exit(f"refusing: {gold} is inside a git repository; the commentary quotes Stan's lines")
    got = collect(cfg)
    S, rows, verses = got["S"], got["rows"], got["verses"]
    pending = retest_pending(S)
    assert not pending & set(verses), "a verse awaiting its retest reached the commentary"
    pids = json.loads((gold / "patterns-ids.json").read_text(encoding="utf-8"))["ids"] \
        if (gold / "patterns-ids.json").exists() else {}
    gr_p = gold / "backend" / "grounding-atu-wiki.json"
    grounding = (json.loads(gr_p.read_text(encoding="utf-8")).get("data") or {}) if gr_p.exists() else {}
    reg_p = gold / "method-challenges-ids.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8")) if reg_p.exists() else {"ids": {}, "closed": []}
    rel_p = gold / "backend" / "answers-relayed.json"
    answers = (json.loads(rel_p.read_text(encoding="utf-8")) if rel_p.exists() else {}) | (S.get("answers") or {})
    checks = {f"{c['ref']}|{c['kind']}|{c['words']}|{c['rule']}": c for c in load_checks(gold, cfg.get("readers_bofm"))}
    # challenges by (ref, gap): the gaps where the frozen lines depart from the check
    chal = {}
    for key, mid in reg["ids"].items():
        ref, kind, text, rule = key.split("|")
        v = verses.get(ref)
        if not v:
            continue
        for g in violation(v["words"], v["marks"], kind, text) or []:
            chal.setdefault((ref, g), []).append(dict(id=mid, rule=rule, kind=kind, text=text, check=checks.get(key),
                                                      answer=answers.get(mid) or {}))
    unsure = {}
    for p in (gold / "backend").glob("gold-unsure-*.json"):
        unsure.update((json.loads(p.read_text(encoding="utf-8")).get("data") or {}).get("unsure") or {})
    by_verse = {}
    for r in rows:
        by_verse.setdefault(r["ref"], []).append(r)
    eng_name = engine_label(cfg.get("engine_run"))
    out_dir = gold / "commentary"
    out_dir.mkdir(exist_ok=True)
    when = time.strftime("%Y-%m-%dT%H:%M:%S")
    written = []
    for ch in sorted({v["ch"] for v in verses.values()}):
        refs = sorted((r for r, v in verses.items() if v["ch"] == ch), key=lambda r: int(r.rsplit(":", 1)[1]))
        held = sorted((r for r in pending if r.rsplit(":", 1)[0] == ch), key=lambda r: int(r.rsplit(":", 1)[1]))
        cited = {}
        v0 = verses[refs[0]]
        md = [f"# Commentary on your gold lines · {ch} (private)", "",
              f"*Built {when} by atu-method `gold_commentary.py` (m195 (a)) from your frozen {v0['file']} "
              f"({v0['split']}). For each verse: your lines, how you got there from the site's lines, your own reasons, and "
              f"every contested gap (one where you, the {eng_name}, Skousen, Parry or the site's starting lines break), "
              "with its construction from the live parse, the witnesses as yes/no (a light check after the fact, never a "
              "reason), the 1830 punctuation, any challenge and your answer, and the wiki's grounding for that construction. Which rule took or refused each break is "
              "not yet known: that needs the per-gap rule trace (gold-study build plan (a)). The grounding is the wiki's; "
              "this file only assembles it.*", ""]
        if held:
            md += [f"*Not shown until your blind retest of each (w304 (2)(a)): {len(held)} verse(s).*", ""]
        for ref in refs:
            v, rec = verses[ref], verses[ref]["rec"]
            words, marks = v["words"], v["marks"]
            firm = {int(k) for k, x in marks.items() if x == "b"}
            start = {int(k) for k, x in (rec.get("start") or {}).items() if x == "b"}
            committed = {int(k) for k, x in (rec.get("blind") or {}).items() if x == "b"}
            md += [f"## {ref}", "", *[f"> {ln}" for ln in lines_of(words, firm)], ""]
            how = []
            if rec.get("mode") == "correct":
                added, removed = sorted(firm - start), sorted(start - firm)
                how.append("Started from the site's lines as they stood then" + (
                    "; you kept them as they were." if not (added or removed) else
                    f"; you added {len(added)} break(s) and removed {len(removed)}."))
            else:
                how.append("Lined blind, with no lines shown to start from.")
            if committed != firm and rec.get("revised"):
                how.append("You revised your committed marks after the review.")
            if rec.get("conf") is not None:
                how.append(f"Confidence {rec['conf']}.")
            md += ["*" + " ".join(how) + "*", ""]
            for fld, name in (("reason", "Your reason"), ("note", "Your note")):
                if (rec.get(fld) or "").strip():
                    md += [f"**{name}:** {rec[fld].strip()}", ""]
            for g, note in sorted((rec.get("gapNotes") or {}).items(), key=lambda x: int(x[0])):
                if str(note).strip():
                    md += [f"**Your note at gap {g}** ({words[int(g) - 1]} / {words[int(g)]}): {str(note).strip()}", ""]
            items = []
            for r in by_verse.get(ref, []):
                k = r["gap"]
                if not contested(r["stan"], r["eng"], r["sk"], r["pa"], k in start):
                    continue
                pid = pids.get(r["cls"])
                you = SAY[r["stan"]]
                site = (" (the lines you started from broke here; you joined)" if k in start and r["stan"] == "j" else
                        " (the lines you started from joined here; you broke)" if k not in start and r["stan"] == "b"
                        and rec.get("mode") == "correct" else "")
                line = [f"- **gap {k}** · *{words[k - 1]} / {words[k]}* · you **{you}**{site}",
                        f"  - Construction: {r['cls']}" + (f" ({pid})" if pid else "") + ".",
                        f"  - Engine: {wit(r['eng'])} · Skousen: {wit(r['sk'])} · Parry: {wit(r['pa'])} · 1830: "
                        + (repr(r["p1830"]) if r.get("p1830") else "none") + "."]
                u = (unsure.get(ref) or {}).get(str(k))
                if r["stan"] == "u" and u:
                    line.append(f"  - You marked it unsure; the site took the {u}.")
                for c in chal.get((ref, k), []):
                    a, chk = c["answer"], c["check"] or {}
                    want = "a break" if c["kind"] == "break" else "a join"
                    s = f"  - Challenge {c['id']}: {c['rule']} wants {want} here"
                    if chk.get("where"):
                        s += f" ({chk['where']})"
                    s += "."
                    if a.get("choice"):
                        s += f" Your answer ({a['choice']}): \"{a.get('text', '')}\"."
                    if a.get("class"):
                        s += f" Class question: {a['class']}."
                    line.append(s)
                gd = grounding.get(pid) if pid else None
                if gd:
                    cited[pid] = (r["cls"], gd)
                    srcs = "; ".join(f"{x.get('work')} p.{x.get('printed_page')} ({x.get('side')})"
                                     for x in gd.get("sources") or [])
                    line.append(f"  - Grounding ({pid}, {gd.get('status')}): {srcs or 'no sources yet'}.")
                else:
                    line.append("  - Grounding: not yet written by the wiki for this construction.")
                line.append("  - Rule: " + ("named by the challenge above." if (ref, k) in chal else
                                            "rule trace pending (build plan (a))."))
                items += line
            md += (["**Contested gaps:**", "", *items, ""] if items else ["*No contested gap: everyone joins wherever "
                                                                           "you join, and nobody else breaks.*", ""])
        if cited:
            md += ["## Sources cited in this chapter (the wiki's grounding)", ""]
            for pid, (cls, gd) in sorted(cited.items(), key=lambda x: int(x[0][1:])):
                md += [f"### {pid} · {cls} · {gd.get('status')}", ""]
                if gd.get("note"):
                    md += [f"*The wiki:* {withhold(gd['note'], pending)}", ""]
                for x in gd.get("sources") or []:
                    md += [f"- **{x.get('work')}**, p.{x.get('printed_page')} ({x.get('side')}): \"{x.get('quote')}\""]
                md += [""]
        slug = v0["file"].split("-v")[0]
        p = out_dir / f"{slug}.md"
        text = "\n".join(md) + "\n"
        for ref in pending:                           # belt and braces: no withheld verse is named in the file
            assert not re.search(rf"(?m)^## {re.escape(ref)}$", text), f"withheld verse {ref} reached {p.name}"
        p.write_text(text, encoding="utf-8")
        written.append(f"{p.name} ({len(refs)} verses, {len(held)} withheld)")
    print("wrote", gold / "commentary", ":", ", ".join(written))


if __name__ == "__main__":
    main()
