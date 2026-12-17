"""Patterns and extrapolations: what Stan tends to do in his frozen gold, as candidate rules for the wiki to ground.

Stan (2026-12-14, readers-bofm session, meant for atu-method): "I also want some sort of a patterns-and-extrapolations
file or tracker ... the meta-analysis on what I tend to do/prefer and then judgements as to whether we can ground it in
scholarship".

What it does, read-only:
  1. For every open chapter (dev, or test once scored; a sealed test chapter is never read, w304), every gap of every
     verse is labelled by the construction that STARTS at the word after it: the largest constituent of the live
     BoFM parse (readers-bofm data/parses/v0-cache) whose first word is that word, with its relation (conj, advcl,
     acl:relcl, obl, ccomp, xcomp ...), whether it is a clause with its own subject, a predicate, or a phrase, and the
     function word it opens with (and, that, which, because, to ...). Prepositions are pooled as "prep".
  2. Per construction: Stan's firm breaks, unsure marks and joins; the engine's breaks (the run in ~/.gold-study.json
     engine_run); Skousen's and Parry's break counts (counts only, never their lines); where on the line the gap falls.
  3. A construction where Stan departs from the engine in one direction at least 3 times and in at least 30% of its
     instances is a TENDENCY, stated as a candidate rule ("an extrapolation"). The rest are listed as agreements.
  4. Each construction keeps a permanent ID (p1, p2 ...) in patterns-ids.json. Grounding is the wiki's (w25, lanes):
     it writes backend/grounding-atu-wiki.json {id: {status: grounded|candidate|ungrounded|against, sources, note}};
     this script only shows it. Stan's own notes and reasons from the frozen records are quoted beside the patterns.

Outputs (the gold folder only, never a repository: they quote Stan's lines):
  <gold>/patterns-and-extrapolations.md, <gold>/patterns-ids.json, <gold>/backend/patterns-atu-method.json.
Calibration runs first; the script refuses to write if it fails. Verses whose text does not align with the parse are
counted and named in the output, never dropped silently.
"""
import json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gold_snapshot import scored, local_config, retest_pending, withhold, unwritten_freeze, frozen_payload  # noqa: E402
from gold_challenges import load_words, engine_gaps, engine_label, lines_of, in_repo, protected_refs  # noqa: E402

PARSE_FILE = {"1 Ne": "1nephi", "2 Ne": "2nephi", "3 Ne": "3nephi", "4 Ne": "4nephi", "Jacob": "jacob", "Enos": "enos",
              "Jarom": "jarom", "Omni": "omni", "Mosiah": "mosiah", "Alma": "alma", "Hel": "helaman", "Morm": "mormon",
              "Ether": "ether", "Moro": "moroni"}
OPENER_RELS = {"cc", "mark"}
FRONTED = {"advcl", "obl", "advmod", "ccomp", "xcomp", "parataxis", "discourse", "vocative", "dislocated", "obl:tmod"}
KEPT_PREPS = {"because", "according", "save", "except", "notwithstanding"}   # prepositions that open a reason or exception
MIN_N, MIN_DIFF, MAX_BACK = 4, 3, 1 / 3
SHORT, PROVISIONAL = 6, 10            # the length split (words already on the line) and the departures a tendency needs


def letters(s):
    return [c for c in s.lower() if c.isalnum() and c.isascii()]


def align(words, sents):
    """Map each page word index to the parse token (sentence index, token id) that holds its first letter.
    None when the two texts' letter streams differ."""
    page, owner = [], []
    for i, w in enumerate(words):
        for c in letters(w):
            page.append(c); owner.append(i)
    parse, towner = [], []
    for si, s in enumerate(sents):
        for t in s:
            for c in letters(t[5]):
                parse.append(c); towner.append((si, t[0]))
    if page != parse:
        return None
    first = {}
    for pos, i in enumerate(owner):
        first.setdefault(i, (towner[pos], pos == 0 or towner[pos - 1] != towner[pos]))
    return first                                  # word -> ((sent, tok id), starts at a token boundary)


def seam(sent, tid):
    """The largest constituent whose first token is tid: (relation, kind, opener)."""
    by = {t[0]: t for t in sent}
    kids = {}
    for t in sent:
        kids.setdefault(t[1], []).append(t[0])
    left = {}

    def lm(i):                                    # a constituent's first word; punctuation is never one
        if i not in left:
            left[i] = min([i] + [lm(k) for k in kids.get(i, []) if by[k][2] != "punct"])
        return left[i]
    if lm(tid) != tid:                            # the gap falls inside tid's own constituent, before its head word
        return f"inside {by[tid][2]}, before its head", "inside", ""
    node = tid
    while by[node][1] and lm(by[node][1]) == tid:
        node = by[node][1]
    t = by[node]
    rel = t[2]
    ch = [by[k] for k in kids.get(node, [])]
    if rel == "root" and tid == min(by):
        rel = "sentence"
    if any(c[2].startswith("nsubj") or c[2].startswith("csubj") or c[2] == "expl" for c in ch):
        kind = "clause+subj"
    elif t[3] in ("VERB", "AUX") or any(c[2] == "cop" for c in ch):
        kind = "predicate"
    else:
        kind = "phrase"
    if rel.startswith(("nsubj", "expl", "csubj")):       # a subject after something fronted in its own clause
        fronted = [k for k in kids.get(t[1], []) if k < node and by[k][2] in FRONTED]
        if fronted:
            kind += f", after a fronted {by[max(fronted)][2]}"
    o = by[tid]
    if o[2] in OPENER_RELS or (o[3] == "PRON" and o[4] in ("which", "who", "whom", "whose", "that")) \
            or (o[3] == "ADV" and o[4] in ("when", "where", "whither", "wherefore", "therefore", "behold")):
        opener = o[4]
    elif o[2] == "case":
        opener = o[4] if o[4] in KEPT_PREPS else "prep"
    elif o[3] == "PART" and o[4] == "to":
        opener = "to"
    else:
        opener = ""
    return rel, kind, opener


def label(rel, kind, opener):
    return f"{rel} · {kind}" + (f" · opens '{opener}'" if opener else "")


def calibrate():
    # "And he saw much ; and because of it he did quake ."
    s = [[1, 3, "cc", "CCONJ", "and", "And", 0, 3], [2, 3, "nsubj", "PRON", "he", "he", 4, 6],
         [3, 0, "root", "VERB", "see", "saw", 7, 10], [4, 3, "obj", "ADJ", "much", "much", 11, 15],
         [5, 3, "punct", "PUNCT", ";", ";", 15, 16], [6, 12, "cc", "CCONJ", "and", "and", 17, 20],
         [7, 9, "case", "ADP", "because", "because", 21, 28], [8, 7, "fixed", "ADP", "of", "of", 29, 31],
         [9, 12, "obl", "PRON", "it", "it", 32, 34], [10, 12, "nsubj", "PRON", "he", "he", 35, 37],
         [11, 12, "aux", "AUX", "do", "did", 38, 41], [12, 3, "conj", "VERB", "quake", "quake", 42, 47],
         [13, 3, "punct", "PUNCT", ".", ".", 47, 48]]
    words = ["And", "he", "saw", "much;", "and", "because", "of", "it", "he", "did", "quake."]
    a = align(words, [s])
    ok = a is not None and a[4][0] == (0, 6)
    ok &= seam(s, 6) == ("conj", "clause+subj", "and")            # must-find: a clause conjunct with its own subject
    ok &= seam(s, 4)[0] == "obj" and seam(s, 4)[1] == "phrase"    # must-not: an object is not a clause
    ok &= seam(s, 7) == ("obl", "phrase", "because")               # inside the conjunct: a reason phrase, kept apart
    ok &= seam(s, 10) == ("nsubj", "phrase, after a fronted obl", "")  # must-find: the subject after a fronted adverbial
    ok &= seam(s, 2) == ("nsubj", "phrase", "")                   # must-not: "And / he saw" has nothing fronted
    ok &= align(["And", "she", "saw"], [s]) is None               # must-not: texts that differ do not align
    ok &= seam(s, 3)[1] == "inside"                               # must-not: "he / saw" is inside the clause
    s2 = [list(t) for t in s]
    s2[4][1] = 6                                                   # the ";" hangs on the second "and" (as in 1 Ne 1:1)
    ok &= seam(s2, 6) == ("conj", "clause+subj", "and")           # must-find: punctuation does not stop the climb
    print(f"calibration (clause conjunct found, object not a clause, preposition pooled, misalignment refused): "
          f"{'pass' if ok else 'FAIL'}")
    return ok


def collect(cfg):
    """Every gap of every readable frozen verse (dev chapters; test chapters only after their one score, w304), with its
    construction, Stan's mark, the engine's, the witnesses' (yes/no, never their lines) and the 1830 punctuation. Shared
    by this tracker and gold_commentary.py. Returns rows, skipped refs, notes, chapter labels and per-verse context."""
    gold, data, rb = Path(cfg["gold"]), Path(cfg["data"]), Path(cfg["readers_bofm"])
    S = json.loads((gold / "gold-study-state.json").read_text(encoding="utf-8"))
    split = S.get("split") or {}
    rows, skipped, notes, chapters, verses = [], [], [], [], {}
    pending, blinded = retest_pending(S), []
    prot = protected_refs(cfg.get("readers_bofm"))
    for ch, sec in sorted((S.get("sections") or {}).items()):
        if split.get(ch) == "test" and not scored(gold, ch):
            continue                                                    # w304: sealed until its one score
        raw, fname, src = frozen_payload(gold, ch, sec)
        if raw is None:
            unwritten_freeze(gold, ch, sec)
            notes.append((ch, "frozen file", "skipped: the page did not finish writing it; re-save the chapter on the page"))
            continue
        fr = json.loads(raw)
        slug = fname.split("-v")[0]
        words_by = load_words(data, slug)
        wit_p = gold / "backend" / "witness" / f"{slug}.json"
        wit = json.loads(wit_p.read_text(encoding="utf-8")) if wit_p.exists() else {}
        book = ch.rsplit(" ", 1)[0]
        parse = json.loads((rb / "data/parses/v0-cache" / f"{PARSE_FILE[book]}.json").read_text(encoding="utf-8"))
        chapters.append(f"{ch} v{sec.get('version')} ({split.get(ch, '?')})")
        for ref, marks in fr["gold"].items():
            if ref in pending:                                          # w304 (2)(a): never shown before its retest
                blinded.append(ref); continue
            words = words_by.get(ref)
            sents = parse.get(ref.rsplit(" ", 1)[1])
            a = align(words, sents) if words and sents else None
            if a is None:
                skipped.append(ref); continue
            eng = engine_gaps(cfg.get("engine_run"), ref, words, prot)
            w = wit.get(ref, {})
            sk, pa = w.get("sk"), w.get("parry")
            firm = {int(k) for k, v in marks.items() if v == "b"}
            rec = (fr.get("records") or {}).get(ref) or {}
            for fld in ("reason", "note"):
                if (rec.get(fld) or "").strip():
                    notes.append((ref, fld, rec[fld].strip()))
            verses[ref] = dict(ch=ch, file=fname, version=sec.get("version"), split=split.get(ch, "?"), rec=rec,
                               marks=marks, words=words, eng=eng, sk=sk, pa=pa, p1830=w.get("p1830") or {})
            since = 0
            for k in range(1, len(words)):
                since += 1
                nxt = next((j for j in range(k, len(words)) if j in a), None)   # a bare "--" takes the next word
                if nxt is None:
                    continue
                (si, tid), boundary = a[nxt]
                rel, kind, op = seam(sents[si], tid) if boundary else ("inside a token", "phrase", "")
                g = marks.get(str(k))
                rows.append(dict(ref=ref, gap=k, cls=label(rel, kind, op), stan={"b": "b", "u": "u"}.get(g, "j"),
                                 eng=None if eng is None else ("b" if k in eng else "j"),
                                 sk=None if sk is None else ("b" if k in sk else "j"),
                                 pa=None if pa is None else ("b" if k in pa else "j"), into=since,
                                 p1830=(w.get("p1830") or {}).get(str(k)), rel=rel,
                                 lines=lines_of(words, firm), words=words))
                if k in firm:
                    since = 0
    return dict(S=S, rows=rows, skipped=skipped, notes=notes, chapters=chapters, verses=verses, blinded=blinded)


def main():
    if not calibrate():
        sys.exit("refusing: calibration failed")
    cfg = local_config()
    gold = Path(cfg["gold"])
    if in_repo(gold):
        sys.exit(f"refusing: {gold} is inside a git repository; patterns quote Stan's lines")
    got = collect(cfg)
    rows, skipped, notes, chapters = got["rows"], got["skipped"], got["notes"], got["chapters"]
    by = {}
    for r in rows:
        by.setdefault(r["cls"], []).append(r)
    reg_p = gold / "patterns-ids.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8")) if reg_p.exists() else {"next": 1, "ids": {}}
    gr_p = gold / "backend" / "grounding-atu-wiki.json"
    grounding = (json.loads(gr_p.read_text(encoding="utf-8")).get("data") or {}) if gr_p.exists() else {}
    pats = []
    for cls, rs in by.items():
        n = len(rs)
        if n < MIN_N:
            continue
        if cls not in reg["ids"]:
            reg["ids"][cls] = f"p{reg['next']}"; reg["next"] += 1
        c = lambda f, v: sum(1 for r in rs if r[f] == v)                       # noqa: E731
        both = [r for r in rs if r["eng"] is not None and r["stan"] != "u"]
        more = [r for r in both if r["stan"] == "b" and r["eng"] == "j"]   # Stan breaks, engine joins
        fewer = [r for r in both if r["stan"] == "j" and r["eng"] == "b"]  # Stan joins, engine breaks
        side, back = max(((more, "break where the engine joins"), fewer), ((fewer, "join where the engine breaks"), more),
                         key=lambda x: len(x[0][0]))
        tend = len(side[0]) >= MIN_DIFF and len(back) <= MAX_BACK * len(side[0])
        wit = lambda f: (c(f, "b"), sum(1 for r in rs if r[f] is not None))   # noqa: E731
        brk = [r["into"] for r in rs if r["stan"] == "b"]
        jn = [r["into"] for r in rs if r["stan"] == "j"]
        dep = side[0]
        short = [r for r in dep if r["into"] <= SHORT]
        per_ch = {}
        for r in dep:
            ch_ = r["ref"].rsplit(":", 1)[0]
            per_ch[ch_] = per_ch.get(ch_, 0) + 1
        rate = lambda sel: (sum(1 for r in sel if r["stan"] == "b"), len(sel))       # noqa: E731
        pats.append(dict(id=reg["ids"][cls], cls=cls, n=n, stan_b=c("stan", "b"), stan_u=c("stan", "u"),
                         stan_j=c("stan", "j"), eng_b=c("eng", "b"), eng_n=sum(1 for r in rs if r["eng"] is not None),
                         sk=wit("sk"), pa=wit("pa"), tendency=tend, direction=side[1] if tend else "",
                         diff=len(side[0]), back=len(back), compared=len(both),
                         mean_into_break=round(sum(brk) / len(brk), 1) if brk else None,
                         mean_into_join=round(sum(jn) / len(jn), 1) if jn else None,
                         examples=[(r["ref"], r["gap"], r["words"][r["gap"] - 1], r["words"][r["gap"]]) for r in side[0][:4]],
                         grounding=grounding.get(reg["ids"][cls]), dep_short=len(short), dep_long=len(dep) - len(short),
                         per_chapter=per_ch, provisional=len(dep) < PROVISIONAL,
                         you_short=rate([r for r in rs if r["into"] <= SHORT]),
                         you_long=rate([r for r in rs if r["into"] > SHORT]),
                         shape=("length-shaped: every departure falls past " + str(SHORT) + " words on the line, so it "
                                "is a candidate weight (length weighs but never licenses a cut), not a rule"
                                if dep and not short else
                                "departs on short lines too: a candidate construction rule")))
    pats.sort(key=lambda p: (not p["tendency"], -p["diff"], -p["n"]))
    pct = lambda a, b: f"{a}/{b}" + (f" ({round(100 * a / b)}%)" if b else "")  # noqa: E731
    when = time.strftime("%Y-%m-%dT%H:%M:%S")
    md = ["# Patterns and extrapolations (private)", "",
          f"*Built {when} by atu-method `gold_patterns.py` from your frozen gold: {', '.join(chapters)}. Sealed test "
          "chapters are never read. Each pattern is a construction (the relation, clause or phrase, and the word it "
          f"opens with, from the live parse), with how often you break before it, beside the "
          f"{engine_label(cfg.get('engine_run'))} and the two "
          "outside witnesses (counts only; a light comparison after the fact, never a reason: you do not decide by them). A **tendency** is where you part from the engine in one direction at "
          f"least {MIN_DIFF} times and the other way at most a third as often; its candidate rule "
          "is an extrapolation, not a ruling. Grounding is the wiki's to judge and shows here when it writes it. "
          "Parry breaks far less often than you or Skousen on most constructions; the reason is not established, so his "
          "low rates are not read as evidence against a break (the wiki, 2026-12-14).*", "",
          f"Gaps read: {len(rows)} in {len({r['ref'] for r in rows})} verses. Constructions with at least {MIN_N} "
          f"gaps: {len(pats)}; tendencies: {sum(p['tendency'] for p in pats)}. Verses not aligned with the parse "
          f"(left out): {len(skipped)}" + (f" ({', '.join(skipped)})" if skipped else "") + ". Verses awaiting your blind "
          f"retest (left out until it is done, w304 (2)(a)): {len(got['blinded'])}.", ""]
    md += ["## Tendencies (candidate rules)", ""]
    for p in [p for p in pats if p["tendency"]]:
        g = p["grounding"] or {}
        md += [f"### {p['id']} · {p['cls']}", "",
               f"**Extrapolation:** before *{p['cls']}*, you {p['direction']}: {p['diff']} times, the other way "
               f"{p['back']}, of {p['compared']} gaps where both have a line.", "",
               f"- You: break {pct(p['stan_b'], p['n'])}, unsure {p['stan_u']}, join {p['stan_j']}. "
               f"Engine: break {pct(p['eng_b'], p['eng_n'])}. Skousen: break {pct(*p['sk'])}. Parry: break {pct(*p['pa'])}.",
               f"- Words already on the line: {p['mean_into_break']} where you break, {p['mean_into_join']} where you join. "
               f"Your break rate here with {SHORT} words or fewer on the line: {pct(*p['you_short'])}; past {SHORT}: "
               f"{pct(*p['you_long'])}. Departures from the engine at {SHORT} or fewer: {p['dep_short']}; past: "
               f"{p['dep_long']}.",
               f"- **Shape:** {p['shape']}." + (f" **Provisional** (fewer than {PROVISIONAL} departures, "
               "one narrator and register so far)." if p["provisional"] else ""),
               "- Departures by chapter: " + ", ".join(f"{k} {v}" for k, v in sorted(p["per_chapter"].items())) + ".",
               "- Where you part from the engine: " + "; ".join(f"{r} before *{b}* (after *{a}*)" for r, _, a, b in p["examples"]),
               f"- **Grounding:** {g.get('status', 'awaits the wiki')}"
               + (f": {withhold(g.get('note', ''), retest_pending(got['S']))}" if g.get("note") else "")
               + (" Sources: " + "; ".join(
                   s if isinstance(s, str) else
                   f"{s.get('work', '?')} p.{s.get('printed_page', '?')} ({s.get('side', '?')}): \"{s.get('quote', '')}\""
                   for s in g["sources"]) + "." if g.get("sources") else ""), ""]
    md += ["## Agreements and mixed (no tendency yet)", "",
           "| ID | Construction | n | You break | Engine | Skousen | Parry |", "|---|---|---|---|---|---|---|"]
    for p in [p for p in pats if not p["tendency"]]:
        md.append(f"| {p['id']} | {p['cls']} | {p['n']} | {pct(p['stan_b'], p['n'])} | {pct(p['eng_b'], p['eng_n'])} "
                  f"| {pct(*p['sk'])} | {pct(*p['pa'])} |")
    md += ["", "## Your notes and reasons in the frozen records", ""]
    md += [f"- {ref} ({fld}): {txt}" for ref, fld, txt in notes] or ["- none recorded"]
    (gold / "patterns-and-extrapolations.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    reg_p.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
    out = {"writer": "atu-method gold_patterns.py", "written": when, "chapters": chapters,
           "data": [{k: v for k, v in p.items() if k != "examples"} for p in pats]}
    (gold / "backend" / "patterns-atu-method.json").write_text(json.dumps(out, indent=1, ensure_ascii=False),
                                                                encoding="utf-8")
    print(f"wrote {gold / 'patterns-and-extrapolations.md'}: {len(rows)} gaps, {len(pats)} constructions, "
          f"{sum(p['tendency'] for p in pats)} tendencies, {len(skipped)} verses not aligned")


if __name__ == "__main__":
    main()
