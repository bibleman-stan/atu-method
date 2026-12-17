"""Gold-versus-rules challenges: where Stan's frozen gold lines break a rule that fixes a layout (w317 (a) condition 2,
w314 (2)). Stan asked for it in the wiki session, 2026-12-14: "a new file called "method-challenges.md" or sthg where i
can then go see where my instincts/judgment violates rules, so we can work thru them, and then i'll either change my
gold (or agree to your changes)". The design is the wiki's; this script is atu-method's build of it.

Writes two private files in the gold folder (never in a repository; they quote his lines and witness wording):
  method-challenges.md               the readable list, strongest case first, grouped by rule;
  backend/replies-atu-method.json    the same entries in the page's challenge format (atu-nlp-wiki 911dc87):
                                     {id, ref, from, asked, question: true, kind: "challenge", gaps, rule, scope, would,
                                      text, rec}; the page highlights the gaps and offers three answers.
and keeps its ID registry in method-challenges-ids.json (IDs mc1, mc2 ... are never reused; closed entries and their
outcomes are logged there).

Scope: frozen dev chapters, and test chapters only once their w304 score exists (gold_snapshot.scored). Recall is
partial: until the per-gap rule trace (build plan (a)) exists, the checks are the canon anchors in the private
method-challenge-checks.tsv, readers-bofm's ruled-cases.tsv rows and, once readers-bofm writes it,
backend/flags-w314-2.json.

His answer (S.answers[id] = {choice: a|b|c, text, t, ref}) is harvested from the state file, or, when he answered in a
session, from backend/answers-relayed.json (written by atu-method after verifying his words in that transcript):
  a  change my gold      the entry stays open until a later freeze no longer breaks the rule; until he refreezes, the
                         frozen line stays on the reader, with no hold (w333 (a), Stan 2026-12-15, atu-nlp-wiki cf40fe6);
  b  keep my gold        closed here; it becomes a class question to the wiki (a rule changes on several instances);
  c  withdrawn           closed: the rule does not apply (a misparse or misreading on our side).

Witnesses (the .md only, never the page entry): Skousen and Parry as yes/no at the gap, never their lines; 1830
punctuation; the engine's own break. They are a brief check after the fact and never a reason for either answer: Stan
does not decide by them (2026-12-14), so the recommendation rests on the rule, its ground and his own line (lean()).

No arguments: locations come from ~/.gold-study.json (gold, data, engine_run, readers_bofm). Calibration runs first and
the script refuses to write if it fails or if any check's words are not found in its verse.
"""
import hashlib, json, re, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gold_snapshot import scored, local_config, retest_pending, unwritten_freeze  # noqa: E402

BOOKS = {"1nephi": "1 Ne", "2nephi": "2 Ne", "3nephi": "3 Ne", "4nephi": "4 Ne", "jacob": "Jacob", "enos": "Enos",
         "jarom": "Jarom", "omni": "Omni", "mosiah": "Mosiah", "alma": "Alma", "helaman": "Hel", "mormon": "Morm",
         "ether": "Ether", "moroni": "Moro"}
ENGINE_FILE = {"1 Ne": "1_nephi", "2 Ne": "2_nephi", "3 Ne": "3_nephi", "4 Ne": "4_nephi", "Jacob": "jacob",
               "Enos": "enos", "Jarom": "jarom", "Omni": "omni", "Mosiah": "mosiah", "Alma": "alma", "Hel": "helaman",
               "Morm": "mormon", "Ether": "ether", "Moro": "moroni"}


class Refused(Exception):
    pass


def norm(w):
    return re.sub(r"[^\w]", "", w.lower())


def find(words, phrase):
    """Index span (first, last) of the phrase's normalized tokens, contiguous over the verse's non-empty tokens
    (a bare "--" token is skipped on both sides). None if absent; Refused if ambiguous."""
    seq = [(i, norm(w)) for i, w in enumerate(words) if norm(w)]
    want = [norm(w) for w in phrase.split() if norm(w)]
    hits = [j for j in range(len(seq) - len(want) + 1) if [t for _, t in seq[j:j + len(want)]] == want]
    if len(hits) > 1:
        raise Refused(f"ambiguous check words: {phrase!r}")
    if not hits:
        return None
    j = hits[0]
    return seq[j][0], seq[j + len(want) - 1][0]


def violation(words, marks, kind, text):
    """Gaps at which the gold breaks the check, [] if it keeps it, None if the words are not in the verse.
    marks: gap -> "b" (firm) or "u" (unsure: either is acceptable, so it never violates)."""
    firm = {int(k) for k, v in marks.items() if v == "b"}
    unsure = {int(k) for k, v in marks.items() if v == "u"}
    if kind == "join":
        span = find(words, text)
        if span is None:
            return None
        return sorted(g for g in range(span[0] + 1, span[1] + 1) if g in firm)
    a, b = [s.strip() for s in text.split(" / ")]
    span = find(words, f"{a} {b}")
    if span is None:
        return None
    gap = find(words[span[0]:], b)[0] + span[0]        # the break falls before b's first word
    return [] if gap in firm or gap in unsure else [gap]


def lines_of(words, firm):
    out, cur = [], []
    for i, w in enumerate(words):
        if i in firm and cur:
            out.append(" ".join(cur)); cur = []
        cur.append(w)
    return out + [" ".join(cur)]


def would(words, marks, kind, gaps, text):
    firm = {int(k) for k, v in marks.items() if v == "b"}
    if kind == "join":
        span = find(words, text)
        firm -= set(range(span[0] + 1, span[1] + 1))
    else:
        firm |= set(gaps)
    return lines_of(words, firm)


def load_words(datadir, slug):
    txt = (Path(datadir) / f"data-{slug}.js").read_text(encoding="utf-8")
    return {v["ref"]: v["words"] for v in json.loads(re.search(r"(?:=|\(\.\.\.)\s*(\[.*\])", txt, re.S).group(1))}


def engine_label(run):
    """The engine column's name: the folder it reads, and the readers-bofm commit when it is that repo's v5-pregold (the
    engine as published before the gold layer; a stale raw run once stood here, labelled by hand)."""
    if not run:
        return "engine (none)"
    p = Path(run).resolve()
    for up in p.parents:
        if (up / ".git").exists():
            sha = subprocess.run(["git", "rev-parse", "--short=7", "HEAD"], cwd=up, capture_output=True,
                                 text=True).stdout.strip()
            return f"engine ({p.name} @ {sha})"
    return f"engine ({p.parent.parent.name[:7] if p.name in ('oral', 'silent') else p.name})"


def protected_refs(rbofm):
    """Verses whose v5-pregold lines are readers-bofm's pins or stored holds, not the engine's (final-pins.json,
    held-lines.json). Their pre-gold lines say nothing about the engine, so the engine column reads none for them (the
    wiki's correction, atu-nlp-wiki 737b993: 1 Ne 1:19 breaks in v5-pregold only because it is held)."""
    out = set()
    if not rbofm:
        return out
    r = Path(rbofm)
    for f, key in ((r / "data/text-files/v4-editorial/final-pins.json", "pins"),
                   (r / "5-machinery/scripts/held-lines.json", "verses")):
        if f.exists():
            for k in json.loads(f.read_text(encoding="utf-8"))[key]:
                b, cv = k.rsplit(" ", 1)
                if b in BOOKS:
                    out.add(f"{BOOKS[b]} {cv}")
    return out


def engine_gaps(run, ref, words, protected=frozenset()):
    """The engine's breaks on the page's gaps, or None when the run is missing, does not align, or the verse is pinned
    or held (its pre-gold lines are then the protection's, not the engine's)."""
    if not run or ref in protected:
        return None
    book, cv = ref.rsplit(" ", 1)
    f = next(iter(Path(run).glob(f"*-{ENGINE_FILE.get(book, '?')}-2020-sb-v5.txt")), None)
    if f is None:
        return None
    lines, cur = [], False
    for ln in f.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if re.fullmatch(r"\d+:\d+", s):
            cur = s == cv
            continue
        if cur and s:
            lines.append(s)
    if not lines or "".join(re.sub(r"\s", "", l) for l in lines) != "".join(re.sub(r"\s", "", w) for w in words):
        return None
    bound, acc = {}, 0
    for k, w in enumerate(words):
        if k:
            bound[acc] = k
        acc += len(re.sub(r"\s", "", w))
    out, acc = set(), 0
    for l in lines[:-1]:
        acc += len(re.sub(r"\s", "", l))
        if acc not in bound:
            return None
        out.add(bound[acc])
    return out


def witnesses(wit, eng, gaps):
    """Per challenged gap: Skousen / Parry yes|no|no data (never their lines), 1830 punctuation, the engine."""
    out = []
    for g in gaps:
        sk = wit.get("sk")
        pa = wit.get("parry")
        p30 = (wit.get("p1830") or {}).get(str(g))
        out.append({"gap": g,
                    "skousen": "no data" if sk is None else ("breaks" if g in sk else "joins"),
                    "parry": "no data" if pa is None else ("breaks" if g in pa else "joins"),
                    "p1830": repr(p30) if p30 else "none",
                    "engine": "n/a (pinned, held or no run)" if eng is None else ("breaks" if g in eng else "joins")})
    return out


def lean(kind, force, wits=None):
    """What decides the challenge: the rule, its ground and Stan's own line - never the outside witnesses. Stan does not
    refer to Skousen or Parry to make his decisions and compares only lightly afterward (Stan, typed in the atu-nlp-wiki
    session 2026-12-14, transcript line 196712: "the other choices don't decide how i'm trying to implement my method
    consistently"). The witness table stays on the page as a brief check and is never a reason for either answer; wits is
    accepted and ignored. strength orders the page: a rule Stan ruled himself first, a bar before a weight."""
    stan_ruled = "ruled by Stan" in force
    bar = "bar" in force
    want = "a break" if kind == "break" else "a join"
    if stan_ruled:
        s = (f"This rule is your own ruling, and it wants {want} here; your line departs from it. Either the line or the "
             "ruling's scope gives way: (a) revise your gold to keep the ruling, or (b) keep your line, and the ruling's "
             "scope becomes a class question for the wiki. It turns on which one states your method as you apply it.")
    else:
        s = (f"This rule wants {want} here, but you did not rule it yourself ({force}); your line is first-hand evidence "
             "on its scope. (a) revise your gold if the rule states your method here, or (b) keep your line, and the "
             "rule's scope becomes a class question for the wiki.")
    strength = (2 if stan_ruled else 0) + (1 if bar else 0) + 1
    return s, strength


def load_checks(gold, rbofm):
    rows = []
    p = Path(gold) / "method-challenge-checks.tsv"
    if p.exists():
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip() and not ln.startswith("#"):
                ref, kind, words, rule, where, scope, force = ln.split("\t")
                rows.append(dict(ref=ref, kind=kind, words=words, rule=rule, where=where, scope=scope, force=force,
                                 source="canon anchor"))
    t = Path(rbofm or "") / "5-machinery/scripts/ruled-cases.tsv"
    if t.exists():
        for ln in t.read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith("#"):
                continue
            key, kind, words, ruling, state = ln.split("\t")
            book, cv = key.split(" ", 1)
            if book in BOOKS:
                rows.append(dict(ref=f"{BOOKS[book]} {cv}", kind=kind, words=words, rule=ruling,
                                 where="readers-bofm ruled-cases.tsv", scope=f"ruled case ({state}): {kind} '{words}'",
                                 force=f"a ruled case readers-bofm {'enforces' if state == 'enforce' else 'holds pending'}",
                                 source="ruled case"))
    f = Path(gold) / "backend" / "flags-w314-2.json"
    if f.exists():
        data = json.loads(f.read_text(encoding="utf-8")).get("data") or {}
        # readers-bofm gold_publish.py writes {chapter: {flags: [...], frozen_sha256}} (publication design r4, S1); its
        # rows are ruled-cases.tsv's enforce rows, read above already, so a flag adds a check only if it names a verse,
        # a kind and the words; any other flag is counted and skipped, never guessed at.
        flags = [e for ch in (data.values() if isinstance(data, dict) else [{"flags": data}])
                 for e in ((ch or {}).get("flags") or [])]
        good = [e for e in flags if isinstance(e, dict) and {"ref", "kind", "words"} <= set(e)]
        if len(good) < len(flags):
            print(f"note: {len(flags) - len(good)} w314 (2) flags without ref/kind/words skipped")
        for e in good:
            rows.append(dict(ref=e["ref"], kind=e["kind"], words=e["words"], rule=e.get("rule", "ruled case"),
                             where="readers-bofm flags-w314-2.json", scope=e.get("scope", ""),
                             force=e.get("force", "a ruled case"), source="w314 (2) flag"))
    return rows


def in_repo(path):
    p = Path(path).resolve()
    while p != p.parent:
        if (p / ".git").exists():
            return p
        p = p.parent
    return None


def calibrate():
    w = ["And", "he", "saw", "much;", "and", "because", "of", "it", "--", "he", "did", "quake."]
    ok = violation(w, {"4": "b"}, "join", "saw much; and because") == [4]          # must-find: a break inside a join
    ok &= violation(w, {}, "join", "saw much; and because") == []                   # must-not
    ok &= violation(w, {}, "break", "much; / and because") == [4]                   # must-find: a missing break
    ok &= violation(w, {"4": "u"}, "break", "much; / and because") == []            # unsure is acceptable
    ok &= violation(w, {"4": "b"}, "break", "much; / and because") == []            # must-not
    ok &= violation(w, {}, "break", "it / he did") == [9]                           # a bare "--" token is skipped
    ok &= violation(w, {}, "join", "not in this verse") is None
    ok &= would(w, {"4": "b"}, "join", [4], "saw much; and because") == [" ".join(w)]
    ok &= would(w, {}, "break", [4], "much; / and because") == ["And he saw much;", "and because of it -- he did quake."]
    wit = {"sk": [4], "parry": None, "p1830": {"4": ";"}}
    ws = witnesses(wit, {4}, [4])
    ok &= ws[0]["skousen"] == "breaks" and ws[0]["parry"] == "no data" and ws[0]["engine"] == "breaks"
    # the recommendation rests on the rule and Stan's line, never on the witnesses (Stan, 2026-12-14): must-find his own
    # ruling named; must-not any witness named, and the same text whatever the witnesses say
    r1 = lean("break", "ruled by Stan (m105 (a)); a bar", ws)[0]
    ok &= "your own ruling" in r1 and not any(w in r1.lower() for w in ("witness", "skousen", "parry", "1830"))
    ok &= r1 == lean("break", "ruled by Stan (m105 (a)); a bar", witnesses({"sk": [], "parry": [4]}, None, [4]))[0]
    r2 = lean("join", "decided by Claude under Stan's delegation (m106); a join condition", ws)[0]
    ok &= "did not rule it yourself" in r2 and "witness" not in r2.lower()
    ok &= lean("break", "ruled by Stan; a bar")[1] > lean("join", "decided by Claude; a join condition")[1]
    # w304 (2)(a): a verse awaiting its retest is withheld (must-find); a done retest or an undrawn verse is not (must-not)
    ok &= retest_pending({"retest": [{"ref": "A", "done": False}, {"ref": "B", "done": True}]}) == {"A"}
    ok &= retest_pending({}) == set()
    print(f"calibration (join/break/unsure must-find and must-not, dash token, rule-led recommendation, retest withheld): "
          f"{'pass' if ok else 'FAIL'}")
    return ok


def main():
    if not calibrate():
        sys.exit("refusing: calibration failed")
    cfg = local_config()
    gold, data = Path(cfg["gold"]), Path(cfg["data"])
    if in_repo(gold):
        sys.exit(f"refusing: {gold} is inside a git repository; challenges quote Stan's lines")
    S = json.loads((gold / "gold-study-state.json").read_text(encoding="utf-8"))
    split = S.get("split") or {}
    checks = load_checks(gold, cfg.get("readers_bofm"))
    # A class held for one question to Stan is never raised verse by verse: method-challenge-holds.tsv (private) holds
    # rows "<rule token> <tab> <reason>"; a check whose rule names a held token is counted, not raised.
    hp = gold / "method-challenge-holds.tsv"
    holds = [ln.split("\t", 1) for ln in (hp.read_text(encoding="utf-8").splitlines() if hp.exists() else [])
             if ln.strip() and not ln.startswith("#")]
    held = [c for c in checks if any(tok in c["rule"] for tok, _ in holds)]
    checks = [c for c in checks if c not in held]
    reg_p = gold / "method-challenges-ids.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8")) if reg_p.exists() else {"next": 1, "ids": {}, "asked": {},
                                                                                  "closed": []}
    closed_keys = {c["key"] for c in reg["closed"]}
    # Stan may answer a challenge in a session instead of on the page; atu-method records that answer, verified in the
    # session's transcript, in backend/answers-relayed.json ({id: {choice, text, t, source}}). The page's answer wins.
    rel_p = gold / "backend" / "answers-relayed.json"
    answers = (json.loads(rel_p.read_text(encoding="utf-8")) if rel_p.exists() else {}) | (S.get("answers") or {})
    open_, seen, words_by = [], set(), {}
    pending, blinded = retest_pending(S), set()
    prot = protected_refs(cfg.get("readers_bofm"))
    # calibration on the live lists: each list's own first key must map in (must-find); a made-up verse must not
    assert "1 Ne 99:99" not in prot, "calibration: protected_refs must-not"
    if cfg.get("readers_bofm"):
        r_ = Path(cfg["readers_bofm"])
        for f_, k_ in ((r_ / "data/text-files/v4-editorial/final-pins.json", "pins"), (r_ / "5-machinery/scripts/held-lines.json", "verses")):
            first = next(iter(json.loads(f_.read_text(encoding="utf-8"))[k_]))
            b_, cv_ = first.rsplit(" ", 1)
            assert f"{BOOKS[b_]} {cv_}" in prot, f"calibration: protected_refs must-find {f_.name}"
    for ch, sec in sorted((S.get("sections") or {}).items()):
        if split.get(ch) == "test" and not scored(gold, ch):
            continue                                                    # w304: sealed until its one score
        if unwritten_freeze(gold, ch, sec):
            continue                                                    # the page's frozen-file write failed: named, skipped
        fp = gold / "frozen" / sec["file"]
        raw = fp.read_bytes()
        if not sec.get("sha256") or hashlib.sha256(raw).hexdigest() != sec["sha256"]:
            raise Refused(f"{ch}: the frozen file's SHA-256 does not match the state")
        fr = json.loads(raw)
        slug = sec["file"].split("-v")[0]
        words_by.update(load_words(data, slug))
        wit_p = gold / "backend" / "witness" / f"{slug}.json"
        wit_all = json.loads(wit_p.read_text(encoding="utf-8")) if wit_p.exists() else {}
        for c in checks:
            if c["ref"].rsplit(":", 1)[0] != ch:
                continue
            if c["ref"] in pending:                                     # w304 (2)(a): never shown before its retest
                blinded.add(c["ref"])
                continue
            words = words_by[c["ref"]]
            gaps = violation(words, fr["gold"].get(c["ref"], {}), c["kind"], c["words"])
            if gaps is None:
                raise Refused(f"a check's words are not in its verse: {c['ref']} {c['kind']} {c['words']!r}")
            key = f"{c['ref']}|{c['kind']}|{c['words']}|{c['rule']}"
            seen.add(key)
            if not gaps or key in closed_keys:
                continue
            if key not in reg["ids"]:
                reg["ids"][key] = f"mc{reg['next']}"; reg["next"] += 1
                reg["asked"][key] = time.strftime("%Y-%m-%dT%H:%M:%S")
            mid = reg["ids"][key]
            ans = answers.get(mid) or {}
            if ans.get("choice") in ("b", "c"):
                reg["closed"].append({"key": key, "id": mid, "ref": c["ref"], "rule": c["rule"],
                                      "outcome": {"b": "b: keep gold; a class question for the wiki",
                                                  "c": "c: withdrawn (the rule does not apply)"}[ans["choice"]],
                                      "text": ans.get("text", ""), "t": ans.get("t")})
                continue
            eng = engine_gaps(cfg.get("engine_run"), c["ref"], words, prot)
            ws = witnesses(wit_all.get(c["ref"], {}), eng, gaps)
            rec, strength = lean(c["kind"], c["force"], ws)
            marks = fr["gold"].get(c["ref"], {})
            open_.append(dict(c, id=mid, key=key, gaps=gaps, wits=ws, rec=rec, strength=strength,
                              gold_lines=lines_of(words, {int(k) for k, v in marks.items() if v == "b"}),
                              would=would(words, marks, c["kind"], gaps, c["words"]), answer=ans,
                              frozen=f"{sec['file']}"))
    for key, mid in reg["ids"].items():                                 # open before, no longer broken: closed (a)
        if key not in closed_keys and key not in {o["key"] for o in open_} and key in seen \
                and (answers.get(mid) or {}).get("choice") not in ("b", "c"):
            reg["closed"].append({"key": key, "id": mid, "ref": key.split("|")[0], "rule": key.split("|")[3],
                                  "outcome": "a: the gold as frozen now keeps the rule", "t": time.strftime("%Y-%m-%dT%H:%M:%S")})
    # strongest case first, grouped by rule
    best = {}
    for o in open_:
        best[o["rule"]] = max(best.get(o["rule"], 0), o["strength"])
    open_.sort(key=lambda o: (-best[o["rule"]], o["rule"], -o["strength"], o["ref"]))
    page = [{"id": o["id"], "ref": o["ref"], "from": "atu-method", "asked": reg["asked"][o["key"]], "question": True,
             "kind": "challenge", "gaps": o["gaps"], "rule": o["rule"], "scope": o["scope"], "would": o["would"],
             "text": (f"Your frozen lines {'break inside' if o['kind'] == 'join' else 'have no break at'} a place "
                      f"{o['rule']} {'keeps together' if o['kind'] == 'join' else 'breaks'} ({o['force']})."),
             "rec": o["rec"]} for o in open_]
    out = {"writer": "atu-method gold_challenges.py", "written": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "version": hashlib.sha256(json.dumps(page, sort_keys=True).encode()).hexdigest()[:12], "data": page}
    (gold / "backend" / "replies-atu-method.json").write_text(json.dumps(out, indent=1, ensure_ascii=False),
                                                              encoding="utf-8")
    md = ["# Method challenges", "",
          "Where your frozen gold breaks a rule that fixes a layout (w317 (a) condition 2). Answer on the verse in the "
          "gold-study page: **(a)** change my gold (revise and freeze again), **(b)** keep my gold, the rule is wrong "
          "here (a class question to the wiki), **(c)** withdrawn, the rule does not apply. Your gold stays on the "
          "reader while a challenge is open.", "",
          f"*Written {out['written']} by atu-method's gold_challenges.py. Recall is partial: until the per-gap rule "
          "trace exists, the checks are canon anchors, readers-bofm's ruled cases and its w314 (2) flags, so a rule "
          "your lines break elsewhere may not show here yet. Scope: frozen dev chapters, and test chapters after their "
          "one score.*", "", f"Open: {len(open_)}. Closed so far: {len(reg['closed'])}." + (
              f" Not shown until your blind retest of the verse: {len(blinded)} verse(s) with a check." if blinded else ""), ""]
    cur = None
    for o in open_:
        if o["rule"] != cur:
            cur = o["rule"]; md += [f"## {cur}", ""]
        md += [f"### {o['id']} · {o['ref']}", "",
               f"**Rule:** {o['rule']} — {o['where']}; {o['force']}.", f"**Ruled scope:** {o['scope']}", "",
               "**Your frozen lines** (" + o["frozen"] + "):", "", *[f"> {l}" for l in o["gold_lines"]], "",
               "**What the rule would make them:**", "", *[f"> {l}" for l in o["would"]], "",
               "*A brief check after the fact, never a reason for either answer:*", "",
               f"| gap | Skousen | Parry | 1830 punctuation | {engine_label(cfg.get('engine_run'))} |", "|---|---|---|---|---|",
               *[f"| {w['gap']} | {w['skousen']} | {w['parry']} | {w['p1830']} | {w['engine']} |" for w in o["wits"]],
               "", f"**What decides it:** {o['rec']}", ""]
        if o["answer"]:
            md += [f"**Your answer so far:** ({o['answer'].get('choice')}) {o['answer'].get('text', '')}", ""]
    if reg["closed"]:
        md += ["## Closed", ""] + [f"- {c['id']} · {c['ref']} · " + ("awaiting your blind retest; shown after it"
                                   if c["ref"] in pending else f"{c['rule']}: {c['outcome']}") for c in reg["closed"]]
    # Suspected departures that were checked and found licensed: method-challenge-cleared.tsv (private), rows
    # "ref <tab> where <tab> why it is not a departure <tab> who read it". Listed so they are not raised again.
    cp = gold / "method-challenge-cleared.tsv"
    cleared = [ln.split("\t") for ln in (cp.read_text(encoding="utf-8").splitlines() if cp.exists() else [])
               if ln.strip() and not ln.startswith("#")]
    if cleared:
        md += ["", "## Checked and cleared (your line stands; not a departure)", ""] + [
            f"- {r[0]} · {r[1]}: {r[2]} ({r[3]})" for r in cleared if len(r) >= 4]
    (gold / "method-challenges.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    reg_p.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {gold / 'method-challenges.md'} and backend/replies-atu-method.json: {len(open_)} open, "
          f"{len(reg['closed'])} closed; {len(checks)} checks read, {len(seen)} in closed chapters; "
          f"{len(held)} held for a class question")


if __name__ == "__main__":
    try:
        main()
    except Refused as e:
        sys.exit(f"refusing: {e}")
