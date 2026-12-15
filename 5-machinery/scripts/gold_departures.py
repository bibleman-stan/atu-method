"""Departure sorter: where Stan's frozen gold parts from the engine, is the parse under the gap suspect?

A DEPARTURE is a gap where Stan's firm mark (b or j) differs from the engine's (gold_patterns.collect: eng is None when
the verse is pinned or held, so those never count). Each departure is sorted, read-only, into one category:

  parse-suspect  a calibrated parse signal fires at the gap (listed);
  rule-pattern   no signal, and its construction is a TENDENCY in <gold>/backend/patterns-atu-method.json in the same
                 direction (Stan breaks where the engine joins, or joins where it breaks);
  residual       neither: not explained by parse or pattern (the wiki's review, 2026-12-15). It is what these two
                 explanations leave over, nothing more; it says nothing about the marks themselves.

The rule-pattern tendencies are mined from this same gold (gold_patterns.py), so a match describes Stan's habit; it is
not evidence for a rule.

MISS RATE. P1 is a detector, not a verdict: a parse error both parses share fires nothing and lands in rule-pattern or
residual. So a seeded random sample of SAMPLE_N unflagged departures (rule-pattern and residual, seed SAMPLE_SEED) is
adjudicated against UD the same way as the suspects, and the parse-error rate found there is printed beside the bins.

Signals (each calibrated below on invented token lists: a known-good it must find, a known-bad it must not):
  P1  the live parse (readers-bofm data/parses/v0-cache) and the independent LLM parse (data/parses/llm-direct/*.conllu)
      disagree on the head or relation of the word before the gap, the word after it, or a token whose arc crosses the
      gap in either parse. Relations are compared at the universal level, except acl:relcl, compound:prt and nmod:poss,
      which stay distinct; punctuation is never compared. A head counts only where both ends align.
  P2  v0-cache puts a sentence boundary at a gap Stan joins, or has none where llm-direct has one and Stan breaks.
  P3  UD sanity at the gap tokens (v0-cache): a dep or orphan relation; a token labelled nsubj that has its own subject
      (a clause as subject is csubj); a predicate with two subjects; an acl:relcl with no verb and no copula; a conj,
      appos, flat or fixed headed to its right (UD: these go left to right); a function word (case, mark, cc, aux,
      cop, det) with dependents other than fixed, goeswith, conj, cc, punct or advmod.

llm-direct has no verse keys (sent_id runs 0..n per book), so each verse is found in the book's letter stream in v0-cache
order: an exact match from a cursor, else a fuzzy match (difflib) in a window after it, accepted at 90% of the verse's
letters; otherwise the verse is unaligned for P1/P2 and counted. Every v0 token maps to the llm token holding its first
matched letter. Alignment counts are printed and written.

data/parses/audited-tokens.json (readers-bofm audited_tokens.py: the parse audit's settled arcs, folded into v0-cache)
is shown beside each gap token it covers, as a self-check on the UD verdicts.

UD verdicts (parse error / parse fine, with the UD page cited) are adjudicated per parse-suspect by a reader, never by
this script. They are passed in with --verdicts <json> ({"<ref>|<gap>": {ud_verdict, ud_source, fix, bears, note}};
bears: whether the error changes the construction label at the seam) and carried
forward on later runs from the previous output while the departure is unchanged. They never live in this repository.

Outputs (the gold folder only, never a repository: they quote Stan's marks and words):
  <gold>/departures-sorted.md, <gold>/backend/departures-atu-method.json.
Calibration runs first; the script refuses to write if it fails. Verses awaiting Stan's blind retest are dropped by
collect() and never printed or written here. Unscored test chapters are skipped by collect() (w304); this script
re-checks every chapter it reads (dev, or test with a complete score) and refuses otherwise.
"""
import argparse, difflib, hashlib, json, random, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gold_snapshot import local_config, retest_pending, withhold, scored  # noqa: E402
from gold_challenges import in_repo, engine_label  # noqa: E402
from gold_patterns import collect, align, letters, seam, label, PARSE_FILE  # noqa: E402

KEEP_SUB = {"acl:relcl", "compound:prt", "nmod:poss"}
LEFT_HEADED = {"conj", "appos", "flat", "fixed"}
FUNCTION = {"case", "mark", "cc", "aux", "cop", "det"}
FUNC_OK_KIDS = {"fixed", "goeswith", "conj", "cc", "punct", "advmod"}
SUBJ = ("nsubj", "csubj")
FUZZY_MIN, WINDOW_PAD, FAR = 0.9, 300, 2000
SAMPLE_N, SAMPLE_SEED = 15, 20261215
RESIDUAL = "residual"
RESIDUAL_LABEL = "residual (not explained by parse or pattern)"
CATS = ("parse-suspect", "rule-pattern", RESIDUAL)
DIRECTION = {("b", "j"): "break where the engine joins", ("j", "b"): "join where the engine breaks"}


LLM_RENAME = {"relcl": "acl:relcl", "voc": "vocative", "nsubjpass": "nsubj:pass", "auxpass": "aux:pass"}
LLM_OPAQUE = {"_", "pobj", "pred", "apodosis"}   # not UD relations: an llm token carrying one is not compared


def rel_key(r):
    r = LLM_RENAME.get(r, r)
    return r if r in KEEP_SUB else r.split(":")[0]


def read_conllu(path):
    """Sentences as lists of tokens [id, head, deprel, upos, lemma, form] (multiword and empty nodes skipped)."""
    sents, cur = [], []
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            if cur:
                sents.append(cur); cur = []
            continue
        if ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) < 8 or "-" in f[0] or "." in f[0]:
            continue
        cur.append([int(f[0]), int(f[6]) if f[6].isdigit() else 0, f[7], f[3], f[2], f[1]])
    if cur:
        sents.append(cur)
    return sents


def stream_of(sents):
    s, own = [], []
    for si, sent in enumerate(sents):
        for t in sent:
            for c in letters(t[5]):
                s.append(c); own.append((si, t[0]))
    return "".join(s), own


def map_book(v0, llm):
    """{ref: ({v0 (si,tid): llm (si,tid)}, how)} for every verse of the book, how in exact|fuzzy|unaligned."""
    S, own = stream_of(llm)
    out, cur = {}, 0
    for ref, sents in v0.items():
        v, vown = stream_of(sents)
        if not v:
            out[ref] = ({}, "unaligned"); continue
        pairs, how = None, None
        i = S.find(v, cur)
        if 0 <= i and i - cur <= FAR:
            pairs, how, end = [(k, i + k) for k in range(len(v))], "exact", i + len(v)
        else:
            win = S[cur:cur + len(v) + max(WINDOW_PAD, len(v) // 2)]
            sm = difflib.SequenceMatcher(None, v, win, autojunk=False)
            blocks = [b for b in sm.get_matching_blocks() if b.size]
            if sum(b.size for b in blocks) >= FUZZY_MIN * len(v):
                pairs = [(b.a + k, cur + b.b + k) for b in blocks for k in range(b.size)]
                how, end = "fuzzy", cur + blocks[-1].b + blocks[-1].size
        if pairs is None:
            out[ref] = ({}, "unaligned"); continue
        m = {}
        for a, b in pairs:
            m.setdefault(vown[a], own[b])
        out[ref] = (m, how)
        cur = end
    return out


def flat(sents):
    return [(si, t[0]) for si, s in enumerate(sents) for t in s]


def tok(sents, key):
    si, tid = key
    return next(t for t in sents[si] if t[0] == tid)


def gap_tokens(sents, after):
    """(before, after) token keys around a gap whose next word starts at token `after`: before is the nearest earlier
    token that is not punctuation (across a sentence boundary)."""
    fl = flat(sents)
    i = fl.index(after)
    for j in range(i - 1, -1, -1):
        if tok(sents, fl[j])[2] != "punct":
            return fl[j], after
    return None, after


def crossing(sents, before, after):
    """Non-punctuation tokens of one sentence whose arc crosses the gap between before and after (same sentence only)."""
    if before is None or before[0] != after[0]:
        return []
    si = after[0]
    out = []
    for t in sents[si]:
        if t[2] == "punct" or not t[1]:
            continue
        lo, hi = min(t[0], t[1]), max(t[0], t[1])
        if lo <= before[1] and hi >= after[1]:
            out.append((si, t[0]))
    return out


def p1(v0s, llms, m, before, after):
    """Disagreements between the two parses on the gap tokens. Returns [(v0 key, what)]."""
    inv = {}
    for a, b in m.items():
        inv.setdefault(b, a)
    keys = [k for k in (before, after) if k] + crossing(v0s, before, after)
    lb, la = m.get(before) if before else None, m.get(after)
    if lb and la:
        keys += [inv[k] for k in crossing(llms, lb, la) if k in inv]
    out, seen = [], set()
    for k in keys:
        if k in seen:
            continue
        seen.add(k)
        t = tok(v0s, k)
        if t[2] == "punct" or k not in m:
            continue
        u = tok(llms, m[k])
        if u[2] == "punct" or u[2] in LLM_OPAQUE:
            continue
        why = []
        if rel_key(t[2]) != rel_key(u[2]):
            why.append(f"rel {t[2]} vs {u[2]}")
        if (t[1] == 0) != (u[1] == 0):
            why.append("root in one only")
        elif t[1]:
            hk = (k[0], t[1])
            if hk in m and m[hk] != (m[k][0], u[1]):
                why.append(f"head v0 {tok(v0s, hk)[5]}#{t[1]} vs llm {tok(llms, (m[k][0], u[1]))[5]}#{u[1]}")
        if why:
            out.append((k, "; ".join(why)))
    return out


def p2(v0s, llms, m, before, after, stan):
    if before is None:
        return None
    v0_bound = before[0] != after[0]
    lb, la = m.get(before), m.get(after)
    llm_bound = None if not (lb and la) else lb[0] != la[0]
    if stan == "j" and v0_bound:
        return "v0-cache starts a new sentence at a gap Stan joins"
    if stan == "b" and not v0_bound and llm_bound:
        return "llm-direct starts a new sentence here, v0-cache does not, and Stan breaks"
    return None


def p3(sents, keys):
    """UD sanity failures on the given token keys (and on the heads they hang from, for the two-subject check)."""
    out = []
    for k in keys:
        if k is None:
            continue
        si, tid = k
        s = sents[si]
        t = tok(sents, k)
        kids = [c for c in s if c[1] == tid]
        if t[2] in ("dep", "orphan"):
            out.append((k, f"relation {t[2]}"))
        if t[2].startswith("nsubj") and any(c[2].startswith(SUBJ) or c[2] == "expl" for c in kids):
            out.append((k, "nsubj with its own subject (a clausal subject is csubj)"))
        if len([c for c in kids if c[2].startswith(SUBJ)]) > 1:
            out.append((k, "two subjects on one predicate"))
        if t[2] == "acl:relcl" and t[3] not in ("VERB", "AUX") and not any(c[2] == "cop" for c in kids):
            out.append((k, "acl:relcl with no verb and no copula"))
        if t[2].split(":")[0] in LEFT_HEADED and t[1] > tid:
            out.append((k, f"{t[2]} headed to its right"))
        if t[2].split(":")[0] in FUNCTION and any(c[2].split(":")[0] not in FUNC_OK_KIDS for c in kids):
            out.append((k, f"{t[2]} with dependents ({', '.join(sorted({c[2] for c in kids}))})"))
    return out


def gap_signals(v0s, llm, m, how, words, k, stan):
    """All signals at gap k (between words[k-1] and words[k]): (sorted signal names, details, gap token keys)."""
    a = align(words, v0s)
    nxt = next(j for j in range(k, len(words)) if j in a)
    after, boundary = a[nxt]
    before, after = gap_tokens(v0s, after)
    sig, detail = [], []
    if not boundary:
        sig.append("P3"); detail.append("P3 the gap falls inside one v0-cache token")
    if how != "unaligned":
        f1 = p1(v0s, llm, m, before, after)
        if f1:
            sig.append("P1")
            detail += [f"P1 {tok(v0s, kk)[5]}#{kk[1]}: {w}" for kk, w in f1]
        w2 = p2(v0s, llm, m, before, after, stan)
        if w2:
            sig.append("P2"); detail.append(f"P2 {w2}")
    elif stan == "j" and before and before[0] != after[0]:
        sig.append("P2"); detail.append("P2 v0-cache starts a new sentence at a gap Stan joins")
    keys = list(dict.fromkeys(x for x in [before, after] + crossing(v0s, before, after) if x))
    f3 = p3(v0s, keys)
    if f3:
        sig.append("P3")
        detail += [f"P3 {tok(v0s, kk)[5]}#{kk[1]}: {w}" for kk, w in f3]
    return sorted(set(sig)), detail, keys


def arc(sents, k):
    t = tok(sents, k)
    h = "ROOT" if not t[1] else next((f"{u[5]}#{u[0]}" for u in sents[k[0]] if u[0] == t[1]), f"?#{t[1]}")
    return f"{t[5]}#{t[0]} -{t[2]}-> {h}"


def wilson(k, n, z=1.96):
    """Wilson 95% score interval for k of n, as [low, high] rounded to 3 places; None when n is 0."""
    if not n:
        return None
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def rate_txt(k, n):
    """k/n with its Wilson 95% interval. A zero is never 'none': it reads as under the interval's upper bound."""
    if not n:
        return "not yet read"
    lo, hi = wilson(k, n)
    if k == 0:
        return f"0/{n}, i.e. under about {round(100 * hi)}% (Wilson 95% interval 0-{round(100 * hi)}%)"
    return f"{k}/{n} ({round(100 * k / n)}%, Wilson 95% interval {round(100 * lo)}-{round(100 * hi)}%)"


def calibrate():
    """Known-good each signal must find, known-bad it must not, on invented token lists."""
    T = lambda i, h, r, p, f: [i, h, r, p, f.lower(), f]          # noqa: E731
    # "he saw much and he did quake": v0 joins the conjunct to "saw"
    a = [[T(1, 2, "nsubj", "PRON", "he"), T(2, 0, "root", "VERB", "saw"), T(3, 2, "obj", "ADJ", "much"),
          T(4, 7, "cc", "CCONJ", "and"), T(5, 7, "nsubj", "PRON", "he"), T(6, 7, "aux", "AUX", "did"),
          T(7, 2, "conj", "VERB", "quake")]]
    same = [[list(t) for t in a[0]]]
    other = [[list(t) for t in a[0]]]
    other[0][6][2], other[0][6][1] = "parataxis", 2            # the llm calls the second clause parataxis
    m = {(0, i): (0, i) for i in range(1, 8)}
    ok = bool(p1(a, other, m, (0, 3), (0, 4)))                 # must-find: crossing token relabelled
    ok &= not p1(a, same, m, (0, 3), (0, 4))                   # must-not: identical parses
    far = [[list(t) for t in a[0]]]
    far[0][0][2] = "expl"                                      # a change away from the gap (he#1 -> saw#2)
    ok &= not p1(a, far, m, (0, 3), (0, 4))
    rel = [[list(t) for t in a[0]]]; rel[0][6][2] = "_"                  # an unlabelled llm token is not compared
    ok &= not p1(a, rel, m, (0, 3), (0, 4))
    rc_v0 = [[T(1, 0, "root", "NOUN", "plates"), T(2, 3, "nsubj", "PRON", "which"), T(3, 1, "acl:relcl", "VERB", "were")]]
    rc_ll = [[list(t) for t in rc_v0[0]]]; rc_ll[0][2][2] = "relcl"     # the llm's bare relcl is acl:relcl
    ok &= not p1(rc_v0, rc_ll, {(0, i): (0, i) for i in (1, 2, 3)}, (0, 1), (0, 2))
    # P2: two sentences in v0, Stan joins
    two = [a[0][:3], [T(1, 4, "cc", "CCONJ", "and"), T(2, 4, "nsubj", "PRON", "he"), T(3, 4, "aux", "AUX", "did"),
                      T(4, 0, "root", "VERB", "quake")]]
    ok &= p2(two, two, {}, (0, 3), (1, 1), "j") is not None     # must-find
    ok &= p2(a, a, m, (0, 3), (0, 4), "j") is None             # must-not: one sentence, Stan joins
    m2 = {(0, i): ((0, i) if i < 4 else (1, i - 3)) for i in range(1, 8)}
    ok &= p2(a, two, m2, (0, 3), (0, 4), "b") is not None      # must-find: llm splits, v0 does not, Stan breaks
    ok &= p2(a, two, m2, (0, 3), (0, 4), "j") is None          # must-not: Stan joins there
    # P3
    ok &= not p3(a, [(0, i) for i in range(1, 8)])             # must-not: a clean parse
    bad = [[list(t) for t in a[0]]]
    bad[0][4][1] = 2                                           # "he" (5) now a second subject of "saw"
    ok &= any("two subjects" in w for _, w in p3(bad, [(0, 2)]))
    dep = [[list(t) for t in a[0]]]; dep[0][2][2] = "dep"
    ok &= any("relation dep" in w for _, w in p3(dep, [(0, 3)]))
    sc = [[T(1, 2, "nsubj", "PRON", "he"), T(2, 4, "nsubj", "VERB", "came"), T(3, 4, "cop", "AUX", "was"),
           T(4, 0, "root", "ADJ", "good")]]
    ok &= any("own subject" in w for _, w in p3(sc, [(0, 2)]))  # must-find: a clause labelled nsubj
    ok &= not any("own subject" in w for _, w in p3(sc, [(0, 1)]))
    rc = [[T(1, 0, "root", "NOUN", "things"), T(2, 3, "nsubj", "PRON", "which"), T(3, 1, "acl:relcl", "NOUN", "words")]]
    ok &= any("no verb" in w for _, w in p3(rc, [(0, 3)]))      # must-find
    rc2 = [[T(1, 0, "root", "NOUN", "man"), T(2, 4, "nsubj", "PRON", "who"), T(3, 4, "cop", "AUX", "was"),
            T(4, 1, "acl:relcl", "ADJ", "good")]]
    ok &= not any("no verb" in w for _, w in p3(rc2, [(0, 4)]))  # must-not: copular relative clause
    rh = [[list(t) for t in a[0]]]; rh[0][1][1], rh[0][1][2] = 7, "conj"; rh[0][6][1], rh[0][6][2] = 0, "root"
    ok &= any("headed to its right" in w for _, w in p3(rh, [(0, 2)]))   # must-find: conj pointing right
    ok &= not any("headed to its right" in w for _, w in p3(a, [(0, 7)]))
    fw = [[list(t) for t in a[0]]]; fw[0][4][1] = 4                     # "he" hangs on "and"
    ok &= any("with dependents" in w for _, w in p3(fw, [(0, 4)]))      # must-find
    # alignment: exact, fuzzy (a changed letter), unaligned (different text)
    v0 = {"1:1": a, "1:2": [[T(1, 0, "root", "PROPN", "Nephihahites")]], "1:3": [[T(1, 0, "root", "NOUN", "zarahemla")]]}
    llm = [a[0], [T(1, 0, "root", "PROPN", "Nephihahitez")], [T(1, 0, "root", "NOUN", "elsewhere")]]
    bm = map_book(v0, llm)
    ok &= bm["1:1"][1] == "exact" and bm["1:1"][0][(0, 7)] == (0, 7)
    ok &= bm["1:2"][1] == "fuzzy" and bm["1:2"][0][(0, 1)] == (1, 1)
    ok &= bm["1:3"][1] == "unaligned"
    ok &= crossing(a, (0, 3), (0, 4)) == [(0, 7)]              # only "quake" spans the gap (much / and)
    words = ["he", "saw", "much", "and", "he", "did", "quake"]
    ok &= gap_signals(a, other, m, "exact", words, 3, "b")[0] == ["P1"]      # end to end: the relabel is P1
    ok &= gap_signals(a, same, m, "exact", words, 3, "b")[0] == []           # and silent on identical parses
    ok &= gap_signals(a, same, m, "unaligned", words, 3, "b")[0] == []
    glued = [[T(1, 0, "root", "VERB", "cannot")]]
    ok &= "P3" in gap_signals(glued, glued, {(0, 1): (0, 1)}, "exact", ["can", "not"], 1, "j")[0]  # gap inside a token
    ok &= wilson(0, 15) == [0.0, 0.204] and wilson(5, 10) == [0.237, 0.763]   # known values of the Wilson interval
    ok &= "under about 20%" in rate_txt(0, 15) and "none" not in rate_txt(0, 15)
    print(f"calibration (Wilson 0/15 upper 20.4%, 5/10 23.7-76.3%; P1 relabel found, identical parses silent; P2 sentence split found both ways, one sentence "
          f"silent; P3 dep, double subject, clausal nsubj, verbless relcl, rightward conj, function word with "
          f"dependents found, clean parse silent; llm-direct exact / fuzzy / unaligned): {'pass' if ok else 'FAIL'}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verdicts", help="JSON of UD verdicts keyed '<ref>|<gap>' to merge into the output")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if not calibrate():
        sys.exit("refusing: calibration failed")
    cfg = local_config()
    gold, rb = Path(cfg["gold"]), Path(cfg["readers_bofm"])
    if in_repo(gold):
        sys.exit(f"refusing: {gold} is inside a git repository; departures quote Stan's marks")
    got = collect(cfg)
    pending = retest_pending(got["S"])
    split = got["S"].get("split") or {}
    read_ch = sorted({r["ref"].rsplit(":", 1)[0] for r in got["rows"]})
    bad = [c for c in read_ch if split.get(c) == "test" and not scored(gold, c)]
    if bad:
        sys.exit(f"refusing: unscored test chapter(s) read: {bad} (w304)")
    tests = {c: ("scored, read" if scored(gold, c) and c in read_ch else "scored" if scored(gold, c)
                 else "unscored, not read") for c, v in sorted(split.items()) if v == "test"}
    print("w304: test chapters " + "; ".join(f"{c} {v}" for c, v in tests.items())
          + f"; chapters read: {', '.join(read_ch)}")
    pats = json.loads((gold / "backend" / "patterns-atu-method.json").read_text(encoding="utf-8"))
    tend = {p["cls"]: p for p in pats["data"] if p.get("tendency")}
    audited = json.loads((rb / "data/parses/audited-tokens.json").read_text(encoding="utf-8"))
    out_p = gold / "backend" / "departures-atu-method.json"
    prev = {}
    if out_p.exists():
        for d in json.loads(out_p.read_text(encoding="utf-8")).get("data", []):
            if d.get("ud_verdict"):
                prev[f"{d['ref']}|{d['gap']}"] = d
    new_v = json.loads(Path(args.verdicts).read_text(encoding="utf-8")) if args.verdicts else {}

    deps = [r for r in got["rows"] if r["stan"] in ("b", "j") and r["eng"] is not None and r["stan"] != r["eng"]]
    books, parses, align_n = {}, {}, {"exact": 0, "fuzzy": 0, "unaligned": 0}
    for ref in {r["ref"] for r in deps}:
        assert ref not in pending
    for ref in sorted(got["verses"]):
        bk = PARSE_FILE[ref.rsplit(" ", 1)[0]]
        if bk not in books:
            parses[bk] = json.loads((rb / "data/parses/v0-cache" / f"{bk}.json").read_text(encoding="utf-8"))
            books[bk] = (read_conllu(rb / "data/parses/llm-direct" / f"{bk}.conllu"), None)
            books[bk] = (books[bk][0], map_book(parses[bk], books[bk][0]))
        align_n[books[bk][1][ref.rsplit(" ", 1)[1]][1]] += 1
    res, counts = [], {c: 0 for c in CATS}
    for r in sorted(deps, key=lambda r: (r["ref"].rsplit(":", 1)[0], int(r["ref"].rsplit(":", 1)[1]), r["gap"])):
        ref, k, words = r["ref"], r["gap"], r["words"]
        bk, cv = PARSE_FILE[ref.rsplit(" ", 1)[0]], ref.rsplit(" ", 1)[1]
        v0s = parses[bk][cv]
        llm, bmap = books[bk]
        m, how = bmap[cv]
        sig, detail, keys = gap_signals(v0s, llm, m, how, words, k, r["stan"])
        d = DIRECTION[(r["stan"], r["eng"])]
        tp = tend.get(r["cls"])
        pat = tp["id"] if tp and tp.get("direction") == d else None
        cat = "parse-suspect" if sig else "rule-pattern" if pat else RESIDUAL
        counts[cat] += 1
        aud = {(e[0], e[1]): e for e in audited.get(bk, {}).get(cv, [])}
        arcs = []
        for kk in keys:
            u = m.get(kk)
            e = aud.get(kk)
            arcs.append(dict(token=tok(v0s, kk)[5], v0=arc(v0s, kk), llm=arc(llm, u) if u else None,
                             audited=(f"{e[2]} -{e[4]}-> #{e[3]}" if e else None)))
        key = f"{ref}|{k}"
        v = new_v.get(key) or {}
        old = prev.get(key) or {}
        if not v and old and old.get("stan") == r["stan"] and old.get("eng") == r["eng"] and old.get("cls") == r["cls"]:
            v = {f: old.get(f) for f in ("ud_verdict", "ud_source", "fix", "bears", "note")}
        res.append(dict(ref=ref, gap=k, stan=r["stan"], eng=r["eng"], direction=d, cls=r["cls"], category=cat,
                        sampled=False,
                        rule_pattern=pat, signals=sig, detail=detail, llm_alignment=how,
                        before=" ".join(words[max(0, k - 4):k]), after=" ".join(words[k:k + 4]), arcs=arcs,
                        ud_verdict=v.get("ud_verdict"), ud_source=v.get("ud_source"), fix=v.get("fix"),
                        bears=v.get("bears"),
                        note=withhold(v.get("note") or "", pending) or None))
    reach = {"gaps": 0, "P1": 0, "P2": 0, "P3": 0}           # every readable gap, departure or not: a zero among the
    for r in got["rows"]:                                    # departures is then not a blind detector
        if r["stan"] not in ("b", "j"):
            continue
        bk, cv = PARSE_FILE[r["ref"].rsplit(" ", 1)[0]], r["ref"].rsplit(" ", 1)[1]
        m, how = books[bk][1][cv]
        reach["gaps"] += 1
        for s in gap_signals(parses[bk][cv], books[bk][0], m, how, r["words"], r["gap"], r["stan"])[0]:
            reach[s] += 1
    unflagged = sorted((x for x in res if x["category"] != "parse-suspect"), key=lambda x: (x["ref"], x["gap"]))
    for x in random.Random(SAMPLE_SEED).sample(unflagged, min(SAMPLE_N, len(unflagged))):
        x["sampled"] = True
    samp = [x for x in res if x["sampled"]]
    s_read = [x for x in samp if x["ud_verdict"]]
    s_err = [x for x in s_read if x["ud_verdict"] == "parse error"]
    s_bear = [x for x in s_err if x["bears"]]
    miss = dict(seed=SAMPLE_SEED, sampled=len(samp), of_unflagged=len(unflagged), adjudicated=len(s_read),
                parse_error=len(s_err), bears_on_seam=len(s_bear),
                rate=round(len(s_err) / len(s_read), 3) if s_read else None,
                wilson95=wilson(len(s_err), len(s_read)),
                rate_bearing=round(len(s_bear) / len(s_read), 3) if s_read else None,
                wilson95_bearing=wilson(len(s_bear), len(s_read)))
    miss_txt = (f"miss rate (seeded sample {len(samp)} of {len(unflagged)} unflagged, seed {SAMPLE_SEED}): parse error "
                f"{rate_txt(len(s_err), len(s_read))}; bearing on the seam {rate_txt(len(s_bear), len(s_read))}")
    sus = [x for x in res if x["category"] == "parse-suspect"]
    errs =[x for x in sus if x["ud_verdict"] == "parse error"]
    fine = [x for x in sus if x["ud_verdict"] == "parse fine"]
    when = time.strftime("%Y-%m-%dT%H:%M:%S")
    sigc = {s: sum(1 for x in res if s in x["signals"]) for s in ("P1", "P2", "P3")}
    md = ["# Departures sorted (private)", "",
          f"*Built {when} by atu-method `gold_departures.py` from your frozen gold ({', '.join(got['chapters'])}), "
          f"against the {engine_label(cfg.get('engine_run'))}. A departure is a gap where your firm mark (break or join) "
          "differs from the engine's; pinned or held verses, sealed test chapters and verses awaiting your blind retest "
          "are left out. Each is sorted: **parse-suspect** (a parse signal fires at the gap), **rule-pattern** (its "
          "construction is a tendency in patterns-and-extrapolations, same direction), **residual** (not explained by parse "
          "or pattern: what these two leave over, and nothing more). Parse "
          "signals: P1 the live parse (v0-cache) and the independent LLM parse (llm-direct) disagree at the gap; P2 a "
          "sentence boundary disagrees with your mark; P3 a UD sanity failure at the gap. A parse-suspect's UD verdict "
          "is a reader's, against the UD English guidelines; 'parse fine' sends it back to rule-pattern or residual. P1 is a "
          "detector, not a verdict: an error both parses share fires nothing, so a seeded random sample of the unflagged "
          "departures is read against UD the same way, and its parse-error rate is the estimated miss rate.*", "",
          f"Departures: {len(res)} (you break where the engine joins: {sum(x['stan'] == 'b' for x in res)}; you join "
          f"where it breaks: {sum(x['stan'] == 'j' for x in res)}). Parse-suspect {counts['parse-suspect']}, "
          f"rule-pattern {counts['rule-pattern']}, residual {counts[RESIDUAL]}; {miss_txt}. Signals: P1 {sigc['P1']}, "
          f"P2 {sigc['P2']}, P3 {sigc['P3']}. UD verdicts: parse error {len(errs)}, parse fine {len(fine)}, "
          f"not yet read {len(sus) - len(errs) - len(fine)}. llm-direct alignment over the {sum(align_n.values())} "
          f"readable verses: exact {align_n['exact']}, fuzzy {align_n['fuzzy']}, unaligned {align_n['unaligned']}. "
          f"The same signals over all {reach['gaps']} firm gaps (departures or not): P1 {reach['P1']}, P2 {reach['P2']}, "
          f"P3 {reach['P3']}.", ""]
    heads = {"parse-suspect": "parse-suspect", "rule-pattern": "rule-pattern", RESIDUAL: RESIDUAL_LABEL}
    for cat in CATS:
        md += [f"## {heads[cat]} ({counts[cat]})", ""]
        if cat == "rule-pattern":
            md += ["*The tendencies are mined from this same gold (gold_patterns.py), so a match describes your habit; "
                   "it is not evidence for a rule.*", ""]
        if cat != "parse-suspect":
            ns = [x for x in samp if x["category"] == cat]
            ne = [x for x in ns if x["ud_verdict"] == "parse error"]
            md += [f"*Miss-rate sample in this bin: {len(ns)} read against UD, parse error {len(ne)}.*", ""]
        for x in [x for x in res if x["category"] == cat]:
            md += [f"### {x['ref']} gap {x['gap']}: …{x['before']} / {x['after']}…"
                   + (" (miss-rate sample)" if x["sampled"] else ""), "",
                   f"- You **{'break' if x['stan'] == 'b' else 'join'}**, the engine "
                   f"{'breaks' if x['eng'] == 'b' else 'joins'}. Construction: *{x['cls']}*"
                   + (f" (tendency {x['rule_pattern']}, same direction)" if x["rule_pattern"] else "") + "."]
            if x["signals"]:
                md.append(f"- Signals {', '.join(x['signals'])}: " + "; ".join(x["detail"]) + ".")
            md.append(f"- llm-direct alignment: {x['llm_alignment']}.")
            md.append("- Arcs at the gap (v0-cache | llm-direct | audited):")
            md += [f"  - `{a_['v0']}` | `{a_['llm'] or 'not aligned'}` | {a_['audited'] or '-'}" for a_ in x["arcs"]]
            if x["ud_verdict"]:
                md.append(f"- **UD verdict: {x['ud_verdict']}.**" + (f" Fix: {x['fix']}." if x["fix"] else "")
                          + (" It bears on the seam." if x["bears"] is True else " It does not bear on the seam."
                             if x["bears"] is False else "")
                          + (f" {x['note']}" if x["note"] else "") + f" Source: {x['ud_source']}")
            md.append("")
    md += ["## Parse errors found (UD)", ""]
    md += [f"- {x['ref']} gap {x['gap']}: {x['fix']}" + (" (bears on the seam)" if x["bears"] else " (does not bear on the seam)")
           + f" ({x['ud_source']})" for x in errs] or ["- none yet"]
    md += ["", "## Parse errors found in the miss-rate sample (UD)", "", f"*{miss_txt}.*", ""]
    md += [f"- {x['ref']} gap {x['gap']} ({x['category']}): {x['fix']}"
           + (" (bears on the seam)" if x["bears"] else " (does not bear on the seam)") + f" ({x['ud_source']})"
           for x in s_err] or ["- none"]
    (gold / "departures-sorted.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    payload = {"summary": dict(departures=len(res), **counts, signals=sigc, parse_error=len(errs),
                               parse_fine=len(fine), miss_rate=miss, llm_alignment=align_n,
                               all_gaps=reach), "departures": res}
    out = {"writer": "atu-method gold_departures.py", "written": when,
           "version": hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:12],
           "chapters": got["chapters"], "summary": payload["summary"], "data": res}
    out_p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {gold / 'departures-sorted.md'}: {len(res)} departures: parse-suspect {counts['parse-suspect']}, "
          f"rule-pattern {counts['rule-pattern']}, residual {counts[RESIDUAL]}; {miss_txt}; signals P1 {sigc['P1']}, "
          f"P2 {sigc['P2']}, P3 {sigc['P3']}; UD parse error {len(errs)}, parse fine {len(fine)}; llm-direct "
          f"exact {align_n['exact']}, fuzzy {align_n['fuzzy']}, unaligned {align_n['unaligned']}; all "
          f"{reach['gaps']} firm gaps: P1 {reach['P1']}, P2 {reach['P2']}, P3 {reach['P3']}")


if __name__ == "__main__":
    main()
