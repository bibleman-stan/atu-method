"""The fixed test set for the BoFM parse (design: atu-nlp-wiki admin/parse-eval-design.md; labels: 2-evidence/parse-eval/convention-sheet.md).

  parse_eval.py draw --out DIR --rev REV     draw the sample from readers-bofm data/parses/v0-cache at REV; prints counts only. DIR is private
  parse_eval.py check DIR FILE...            are a reader's answers whole, on these words, in the sheet's form?
  parse_eval.py merge DIR A B                A and B are folders of answers. Reader agreement, and the cases for the third reader
  parse_eval.py key DIR A B ADJ              the key, from the two readers and the third reader's answers
  parse_eval.py score DIR KEY PARSE [--base PARSE]   PARSE: a revision of readers-bofm, or a JSON file {verse: [sentences]} in the cache's form

Custody: the sealed items, the key and anything item by item stay in DIR. This script prints totals and file names, never a sentence or a verse.
atu-method's main session, CodAM's and ClWiki's do not open DIR's files; a separate session marks, adjudicates and runs the scorer.
The seed stands here and is committed before the draw.
"""
import argparse
import importlib.util
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20261219
BASE, BASE_WORK, TOP, TOP_WORK, AUDIT, PUNCT = 250, 75, 40, 10, 40, 30
LABELS = ("root", "conj", "parataxis", "advcl", "acl", "acl:relcl", "ccomp", "xcomp", "csubj")
MAIN = ("advcl", "acl:relcl", "ccomp", "xcomp")   # the outcomes named before any scoring
FOLD = {"csubj:pass": "csubj", "csubj:outer": "csubj", "advcl:relcl": "advcl"}
NOUNS = ("power desire commandment command promise covenant oath hope faith knowledge cause reason sign means opportunity need permission authority "
         "manner way time day witness testimony assurance belief fear intent order plan decree law privilege right strength").split()
# Rare classes are found by words in the text, never by the parse's own label, which would hide what the parse misses.
TOPUP = {
    "csubj": re.compile(r"\bit (?:is|was|were|shall be|will be|should be|must needs be|must be|had been|hath been|became)(?: [\w']+){0,4} (?:that|to)\b", re.I),
    "acl": re.compile(r"\b(?:" + "|".join(n + "s?" for n in NOUNS) + r") (?:that|to)\b|\b(?:people|man|men|land|city|words?|things|plates|record) (?:called|spoken|written|given|sent|engraven|kept)\b", re.I)}


def _load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def get(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def put(p, obj):
    Path(p).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def rows(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


# ---------- words ----------
def bare(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def to_words(sent: list) -> tuple:
    """The sentence's words, and which word each token belongs to. Tokens are [id, head, deprel, upos, lemma, form, start, end]. A piece that
    follows with no space (father + 's) is part of the word before it; a hyphen joins too."""
    words, of, end, glue = [], {}, None, False
    for t in sent:
        if t[3] == "PUNCT" or not bare(t[5]):
            glue = t[5] in ("-", "'", "\u2019") and t[6] == end
            end = t[7]
            continue
        if words and (t[6] == end and (glue or re.match(r"['\u2019]|n't$", t[5]))):
            words[-1] += t[5]
        else:
            words.append(t[5])
        of[t[0]] = len(words)
        end, glue = t[7], False
    return words, of


def clauses(sent: list, of: dict) -> dict:
    """word number of a clause head -> (label, word it attaches to), as this parse has it. A joined noun or adjective is a clause only with
    a subject, a helping verb or *be* of its own (the sheet, section 3)."""
    kids = defaultdict(set)
    for t in sent:
        kids[t[1]].add(t[2].split(":")[0])
    out = {}
    for t in sent:
        if t[0] not in of:
            continue
        lab = FOLD.get(t[2], t[2] if t[2] in LABELS else t[2].split(":")[0])
        if lab not in LABELS or lab == "conj" and t[3] not in ("VERB", "AUX") and not kids[t[0]] & {"nsubj", "csubj", "cop", "aux", "expl"}:
            continue
        out.setdefault(of[t[0]], (lab, 0 if lab == "root" else of.get(t[1], -1)))
    return out


# ---------- the draw ----------
def draw(verses: dict, shut, propn, rev: str, seed=SEED, sizes=(BASE, BASE_WORK, TOP, TOP_WORK, AUDIT, PUNCT)) -> list:
    """verses: "alma 1:1" -> sentences. Returns the items, in the order the readers see them."""
    base, work, top, top_work, audit, punct = sizes
    pool = []
    for ref in sorted(verses):
        if shut(ref):
            continue
        at = 0
        for i, sent in enumerate(verses[ref]):
            words, _ = to_words(sent)
            if words:
                pool.append({"ref": ref, "sent": i, "from": at, "words": words})
            at += len(words)
    rng = random.Random(seed)
    first = rng.sample(range(len(pool)), base)
    items = [dict(pool[i], pool="base", part="working" if n < work else "sealed") for n, i in enumerate(first)]
    used = set(first)
    for name, pat in TOPUP.items():
        left = [i for i, x in enumerate(pool) if i not in used and pat.search(" ".join(x["words"])) and not re.search(r"\bcame to pass\b", " ".join(x["words"]), re.I)]
        assert len(left) >= top, f"too few sentences for {name}"
        more = rng.sample(left, top)
        items += [dict(pool[i], pool="top-" + name, part="working" if n < top_work else "sealed") for n, i in enumerate(more)]
        used |= set(more)
    rng.shuffle(items)
    again, marked = set(rng.sample(range(len(items)), audit)), set(rng.sample(range(len(items)), punct))
    for n, x in enumerate(items):
        x.update(id=f"S{n + 1:03d}", rev=rev, audit=n in again, punct=n in marked)
        keep = propn(x["ref"])
        x["shown"] = [w if w in ("I", "O") or re.match(r"[A-Za-z]*", w).group(0) in keep else w[0].lower() + w[1:] for w in x["words"]]
    return items


def render(items: list, text=None) -> str:
    """What a reader sees: an id and numbered words. No verse, no mark, nothing of the parse."""
    out = []
    for x in items:
        if text:
            out.append(f"{x['id']}  text: {text[x['id']]}")
        out.append(f"{x['id']}  " + " ".join(f"{n}.{w}" for n, w in enumerate(x["shown"], 1)) + "\n")
    return "\n".join(out)


# ---------- answers ----------
def norm(c: dict) -> list:
    """One clause's accepted answers, best first: [(label, to), ...]."""
    more = c.get("or") or []
    return [(x["label"], x["to"]) for x in [c] + (more if isinstance(more, list) else [more])]


def wrong(items: dict, ans: list, need: set) -> list:
    """What is wrong with a reader's answers. It names the id only."""
    bad, seen = [], Counter(a.get("id") for a in ans)
    bad += [f"{i}: {n} answers" for i, n in seen.items() if n > 1] + [f"{i}: no answer" for i in sorted(need - set(seen))] + [f"{i}: not in this set" for i in sorted(map(str, set(seen) - need))]
    for a in ans:
        x = items.get(a.get("id"))
        if not x:
            continue
        n, cl = len(x["words"]), a.get("clauses")
        if not isinstance(cl, list) or not cl:
            bad.append(f"{a['id']}: no clauses")
            continue
        for c in cl:
            try:
                if not (type(c["head"]) is int and 1 <= c["head"] <= n):
                    bad.append(f"{a['id']}: a head that is no word")
                for lab, to in norm(c):
                    if lab not in LABELS or type(to) is not int or not 0 <= to <= n or to == c["head"] or (to == 0) != (lab == "root"):
                        bad.append(f"{a['id']}: word {c['head']}: {lab} to {to}")
            except (KeyError, TypeError):
                bad.append(f"{a['id']}: a clause not in the sheet's form")
        if not bad:
            if len({c["head"] for c in cl}) < len(cl):
                bad.append(f"{a['id']}: one head given twice")
            if sum(norm(c)[0][0] == "root" for c in cl) != 1:
                bad.append(f"{a['id']}: not exactly one root")
    return bad


def merge(A: dict, B: dict) -> tuple:
    """Two readers' answers, id -> clauses. Returns the settled clauses and the cases for the third reader."""
    done, open_ = defaultdict(dict), []
    for i in sorted(A):
        a, b = ({c["head"]: norm(c) for c in X[i] if not c.get("unclear")} for X in (A, B))
        vague = {c["head"] for X in (A, B) for c in X[i] if c.get("unclear")}
        for h in sorted(set(a) | set(b) | vague):
            if h in a and h in b and h not in vague and set(a[h]) == set(b[h]):
                done[i][h] = {"accept": a[h], "status": "agreed"}
            else:
                open_.append({"id": i, "head": h, "a": a.get(h, []), "b": b.get(h, [])})
    return done, open_


def agreement(A: dict, B: dict) -> dict:
    """Positive agreement, 2 x both / (A's + B's), at each level, then per label. First answers decide whose a case is; a match may use a second answer."""
    n, both = Counter(), Counter()
    for i in A:
        a, b = ({c["head"]: norm(c) for c in X[i]} for X in (A, B))
        for X in (a, b):
            for v in X.values():
                for k in ("found", "label", "attachment", "strict", v[0][0]):
                    n[k] += 1
        for h in set(a) & set(b):
            both["found"] += 1
            labs, tos = {x[0] for x in a[h]} & {x[0] for x in b[h]}, {x[1] for x in a[h]} & {x[1] for x in b[h]}
            both["label"] += bool(labs)
            both["attachment"] += bool(tos)
            both["strict"] += bool(set(a[h]) & set(b[h]))
            if labs:   # a match on the second answer counts half for each reader's own label
                both[a[h][0][0]] += .5
                both[b[h][0][0]] += .5
    return {k: {"agreement": round(2 * both[k] / n[k], 3), "marked by the two": n[k]} for k in ("found", "label", "attachment", "strict") + LABELS if n[k]}


def key(done: dict, open_: list, adj: list) -> tuple:
    """adj rows: {"case": "S001:7", "accept": [{"label", "to"}, ...]}, {"case", "none": true} (no clause there) or {"case", "unresolved": true}."""
    out, rows_, bad = {i: dict(v) for i, v in done.items()}, {r.get("case"): r for r in adj}, []
    want = {f"{c['id']}:{c['head']}" for c in open_}
    if set(rows_) != want or len(adj) != len(want):
        return {}, [f"the third reader's answers do not match the cases ({len(want)} cases, {len(adj)} answers)"]
    for k, r in rows_.items():
        i, h = k.rsplit(":", 1)
        acc = [(x["label"], x["to"]) for x in r.get("accept") or []]
        if bool(acc) + bool(r.get("none")) + bool(r.get("unresolved")) != 1 or any(lab not in LABELS for lab, _ in acc):
            bad.append(f"{k}: needs exactly one of accept, none, unresolved")
            continue
        out.setdefault(i, {})[int(h)] = {"accept": acc, "status": "unresolved" if r.get("unresolved") else "none" if r.get("none") else "several" if len(acc) > 1 else "adjudicated"}
    return out, bad


# ---------- scoring ----------
def locate(x: dict, verses: dict):
    """The item's clauses in this parse, or None if its words are not where they were."""
    words, got, at = [], {}, 0
    for sent in verses.get(x["ref"], []):
        ws, of = to_words(sent)
        for h, (lab, to) in clauses(sent, of).items():
            got[at + h] = (lab, at + to if to > 0 else to)
        words += ws
        at += len(ws)
    a, n = x["from"], len(x["words"])
    if [bare(w) for w in words[a:a + n]] != [bare(w) for w in x["words"]]:
        return None
    return {h - a: (lab, to if to <= 0 else to - a if a < to <= a + n else -1) for h, (lab, to) in got.items() if a < h <= a + n}


def tally(got: dict, gold: dict) -> Counter:
    """One sentence. gold: head -> {"accept", "status"}; an unresolved word counts neither way."""
    c = Counter()
    skip = {h for h, g in gold.items() if g["status"] == "unresolved"}
    true = {h: g["accept"] for h, g in gold.items() if g["status"] not in ("unresolved", "none")}
    for h, (lab, to) in got.items():
        if h in skip:
            continue
        acc = true.get(h, [])
        ok = {"found": bool(acc), "label": lab in {x[0] for x in acc}, "attachment": to in {x[1] for x in acc}, "strict": (lab, to) in acc}
        for k, v in ok.items():
            c[k, "tp" if v else "fp"] += 1
        c[lab, "tp" if ok["label"] else "fp"] += 1
    for h, acc in true.items():
        lab, to = got.get(h, (None, None))
        ok = {"found": h in got, "label": lab in {x[0] for x in acc}, "attachment": to in {x[1] for x in acc}, "strict": (lab, to) in acc}
        for k, v in ok.items():
            c[k, "fn"] += not v
        c[acc[0][0], "fn"] += not ok["label"]
    return c


def prf(c: Counter, k: str) -> dict:
    tp, fp, fn = c[k, "tp"], c[k, "fp"], c[k, "fn"]
    return {"precision": round(tp / (tp + fp), 3) if tp + fp else None, "recall": round(tp / (tp + fn), 3) if tp + fn else None,
            "f1": round(2 * tp / (2 * tp + fp + fn), 3) if tp + fp + fn else None, "right": tp, "extra": fp, "missed": fn}


def score(items: list, gold: dict, verses: dict) -> tuple:
    """(totals per pool and part, counts per sentence)."""
    per, cover = {}, defaultdict(Counter)
    for x in items:
        g, got, k = gold.get(x["id"], {}), locate(x, verses), f"{x['pool']} {x['part']}"
        cover[k].update(eligible=1, aligned=got is not None, clauses_in_key=sum(v["status"] != "none" for v in g.values()), unresolved=sum(v["status"] == "unresolved" for v in g.values()))
        if got is not None:
            per[x["id"]] = tally(got, g)
            cover[k]["scored"] += 1
    out = {}
    for k in cover:
        tot = sum((per[x["id"]] for x in items if x["id"] in per and f"{x['pool']} {x['part']}" == k), Counter())
        out[k] = {"coverage": dict(cover[k]), **{m: prf(tot, m) for m in ("found", "label", "attachment", "strict")}, "labels": {m: prf(tot, m) for m in LABELS}}
    return out, per


def compare(ids: list, old: dict, new: dict, labels=MAIN, n=2000, seed=SEED) -> dict:
    """New minus old F1 on the same sentences, with a 95% interval resampled by sentence."""
    ids = [i for i in ids if i in old and i in new]
    f = lambda src, pick, lab: prf(sum((src[i] for i in pick), Counter()), lab)["f1"] or 0.0
    rng, out = random.Random(seed), {}
    picks = [[rng.choice(ids) for _ in ids] for _ in range(n)]
    for lab in labels:
        d = sorted(f(new, p, lab) - f(old, p, lab) for p in picks)
        lo, hi = d[int(.025 * n)], d[int(.975 * n) - 1]
        out[lab] = {"difference": round(f(new, ids, lab) - f(old, ids, lab), 3), "interval": [round(lo, 3), round(hi, 3)], "improved": lo > 0, "worse": hi < 0}
    return out


# ---------- calibration ----------
def calibrate() -> None:
    """Invented text. Every figure below was worked out by hand."""
    def sent(*ts):   # (head, deprel, upos, form); one space between words, none before 's
        out, at = [], 0
        for n, (h, d, u, f) in enumerate(ts, 1):
            at += not (f.startswith("'") or u == "PUNCT" or n == 1)
            out.append([n, h, d, u, f, f, at, at + len(f)])
            at += len(f)
        return out
    #        1 he   2 said  3 ,  4 Nephi 5 's  6 son  7 came  8 and 9 spake 10 , 11 being 12 wroth
    s = sent((2, "nsubj", "PRON", "He"), (0, "root", "VERB", "said"), (2, "punct", "PUNCT", ","), (6, "nmod:poss", "PROPN", "Nephi"), (4, "case", "PART", "'s"), (7, "nsubj", "NOUN", "son"),
             (2, "ccomp", "VERB", "came"), (9, "cc", "CCONJ", "and"), (7, "conj", "VERB", "spake"), (9, "punct", "PUNCT", ","), (12, "cop", "AUX", "being"), (9, "advcl", "ADJ", "wroth"))
    words, of = to_words(s)
    assert words == ["He", "said", "Nephi's", "son", "came", "and", "spake", "being", "wroth"], words
    assert clauses(s, of) == {2: ("root", 0), 5: ("ccomp", 2), 7: ("conj", 5), 9: ("advcl", 7)}, clauses(s, of)
    pair = sent((0, "root", "VERB", "saw"), (1, "obj", "NOUN", "men"), (4, "cc", "CCONJ", "and"), (2, "conj", "NOUN", "women"))
    assert clauses(pair, to_words(pair)[1]) == {1: ("root", 0)}, "must-not: joined nouns are no clause"
    assert clauses([*pair[:3], [4, 2, "conj", "NOUN", "x", "women", 12, 17], [5, 4, "cop", "AUX", "be", "were", 18, 22]], {1: 1, 2: 2, 3: 3, 4: 4, 5: 5})[4] == ("conj", 2), "must-find: a joined clause whose head is a noun"
    V = {"alma 1:1": [s, pair], "alma 1:2": [pair], "ether 1:1": [s]}
    got = draw(V, lambda r: r == "ether 1:1", lambda r: {"Nephi"}, "a" * 40, sizes=(3, 1, 0, 0, 1, 1))
    assert len(got) == 3 and sorted((x["ref"], x["from"]) for x in got) == [("alma 1:1", 0), ("alma 1:1", 9), ("alma 1:2", 0)] and Counter(x["part"] for x in got) == {"working": 1, "sealed": 2}, got
    assert got == draw(V, lambda r: r == "ether 1:1", lambda r: {"Nephi"}, "a" * 40, sizes=(3, 1, 0, 0, 1, 1)), "the same seed draws the same sample"
    page = render(got)
    assert "1.he 2.said 3.Nephi's" in page and not re.search(r"alma|ether|ccomp|,|sealed|working", page), "the reader sees words only"
    assert TOPUP["csubj"].search("it is expedient that ye go") and TOPUP["acl"].search("he had power to speak") and not TOPUP["acl"].search("he went to speak") and not TOPUP["csubj"].search("he is he that came")
    x = next(i for i in got if i["from"] == 0 and i["ref"] == "alma 1:1")
    items = {x["id"]: x}
    C = lambda h, lab, to, *o: {"head": h, "label": lab, "to": to, **({"or": [{"label": a, "to": b} for a, b in o]} if o else {})}
    good = [C(2, "root", 0), C(5, "ccomp", 2), C(7, "conj", 5), C(9, "advcl", 7)]
    ans = lambda c: [{"id": x["id"], "clauses": c}]
    assert wrong(items, ans(good), {x["id"]}) == [], "must-not: a whole answer"
    for why, a in (("no answer", []), ("two answers", ans(good) * 2), ("a label not on the sheet", ans(good[:3] + [C(9, "obl", 7)])), ("a word that is not there", ans(good[:3] + [C(12, "advcl", 7)])), ("no root", ans(good[1:])),
                   ("two roots", ans([C(2, "root", 0), C(5, "root", 0)])), ("a head twice", ans(good + [C(9, "acl", 7)])), ("a clause on itself", ans(good[:3] + [C(9, "advcl", 9)])), ("a bad second answer", ans(good[:3] + [C(9, "advcl", 7, ("advcl", 0))]))):
        assert wrong(items, a, {x["id"]}), f"must-find: {why}"
    # readers: A and B agree on the root and the ccomp; differ on 7's attachment; only A marks 9; B also marks 4
    A, B = {x["id"]: good}, {x["id"]: [C(2, "root", 0), C(5, "ccomp", 2), C(7, "conj", 2), C(4, "acl", 5)]}
    done, open_ = merge(A, B)
    assert sorted(done[x["id"]]) == [2, 5] and [c["head"] for c in open_] == [4, 7, 9], (done, open_)
    g = agreement(A, B)   # 8 marks: found on 2, 5, 7 -> 6/8; same label 6/8; same word 4/8; both 4/8; conj 2/2; advcl 0/1
    assert [g[k]["agreement"] for k in ("found", "label", "attachment", "strict", "conj", "advcl")] == [.75, .75, .5, .5, 1.0, 0.0], g
    assert agreement(A, {x["id"]: good[:3] + [C(9, "acl", 4, ("advcl", 7))]})["strict"]["agreement"] == 1.0, "a second answer may match"
    assert merge(A, {x["id"]: good[:3] + [C(9, "advcl", 7, ("acl", 4))]})[1], "a second answer only one reader gives goes to the third"
    row = lambda h, **k: {"case": f"{x['id']}:{h}", **k}
    adj = [row(4, none=True), row(7, accept=[{"label": "conj", "to": 5}]), row(9, accept=[{"label": "advcl", "to": 7}, {"label": "acl", "to": 4}])]
    K, bad = key(done, open_, adj)
    assert bad == [] and [K[x["id"]][h]["status"] for h in (2, 4, 5, 7, 9)] == ["agreed", "none", "agreed", "adjudicated", "several"], (K, bad)
    assert key(done, open_, adj[1:])[1] and key(done, open_, adj[:2] + [row(9)])[1] and key(done, open_, adj[:2] + [row(9, none=True, unresolved=True)])[1], "must-find: a case missing, empty or answered twice"
    V1 = {"alma 1:1": [s, pair]}
    full = tally(locate(x, V1), K[x["id"]])
    assert all(prf(full, k)["f1"] == 1.0 for k in ("found", "label", "attachment", "strict", "advcl")), full
    # planted parse errors: 5 relabeled parataxis (label wrong, word right); 9 hung on 5 (label right, word wrong); 7 lost; a false acl on 4
    p = [list(t) for t in s]
    p[6][2], p[11][1], p[8][2], p[5][2] = "parataxis", 7, "obl", "acl"
    c = tally(locate(x, {"alma 1:1": [p, pair]}), K[x["id"]])
    want = {"found": (3, 1, 1), "label": (2, 2, 2), "attachment": (2, 2, 2), "strict": (1, 3, 3), "ccomp": (0, 0, 1), "parataxis": (0, 1, 0), "conj": (0, 0, 1), "acl": (0, 1, 0), "advcl": (1, 0, 0)}
    assert {k: (prf(c, k)["right"], prf(c, k)["extra"], prf(c, k)["missed"]) for k in want} == want, c
    K2 = {**K[x["id"]], 4: {"accept": [], "status": "unresolved"}}
    assert prf(tally(locate(x, {"alma 1:1": [p]}), K2), "found")["extra"] == 0, "an unresolved word counts neither way"
    moved = {"alma 1:1": [pair, s]}
    assert locate(x, moved) is None and score([x], K, moved)[0]["base " + x["part"]]["coverage"]["aligned"] == 0, "must-find: words that moved are unscorable, and counted"
    ids = [str(n) for n in range(40)]
    r = compare(ids, {i: c for i in ids}, {i: full for i in ids}, n=200)
    assert r["ccomp"]["improved"] and not r["xcomp"]["improved"] and not compare(ids, {i: full for i in ids}, {i: full for i in ids}, n=200)["ccomp"]["improved"], r


def parse_at(where: str) -> dict:
    if where.endswith(".json"):
        return get(where)
    op, out = _load("owed_probes"), {}
    for f in op._git(op.BOFM, "ls-tree", "--name-only", where, "data/parses/v0-cache/").split():
        if f.endswith(".json"):
            b = f.rsplit("/", 1)[1][:-5]
            out.update({f"{b} {cv}": ss for cv, ss in json.loads(op._git(op.BOFM, "show", f"{where}:{f}")).items()})
    assert len(out) > 6000, f"INPUT INCOMPLETE: {len(out)} verses"
    return out


def answers(items: dict, folder: str) -> tuple:
    ans = [a for f in sorted(Path(folder).glob("*.jsonl")) for a in rows(f)]
    return {a["id"]: a["clauses"] for a in ans if "clauses" in a}, wrong(items, ans, set(items))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    calibrate()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("draw", "check", "merge", "key", "score", "calibrate"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--out")
    ap.add_argument("--rev")
    ap.add_argument("--base")
    a = ap.parse_args()
    if a.do == "calibrate":
        print("parse_eval: calibration passes")
        return 0
    if a.do == "draw":
        lp, out = _load("lens_packet"), Path(a.out)
        if out.exists() and any(out.iterdir()):
            sys.exit("the folder is not empty: a sample is drawn once")
        out.mkdir(parents=True, exist_ok=True)
        rev = lp.op._git(lp.op.BOFM, "rev-parse", a.rev).strip()
        verses = parse_at(rev)
        items = draw(verses, lp.sealed, lp.names, rev)
        text = {x["id"]: "".join((" " if i and t[6] > s[i - 1][7] else "") + t[5] for i, t in enumerate(s)) for x in items for s in [verses[x["ref"]][x["sent"]]]}
        (out / "sample.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in items), encoding="utf-8", newline="\n")
        size = 55
        for n in range(0, len(items), size):
            (out / f"packet-{n // size + 1}.txt").write_text(render(items[n:n + size]), encoding="utf-8", newline="\n")
        (out / "packet-audit.txt").write_text(render([x for x in items if x["audit"]]), encoding="utf-8", newline="\n")
        (out / "packet-punctuated.txt").write_text(render([x for x in items if x["punct"]], text), encoding="utf-8", newline="\n")
        n = sum(len(ss) for r, ss in verses.items() if not lp.sealed(r))
        print(f"drawn from {n} sentences at {rev[:7]}, seed {SEED}: {dict(Counter(x['pool'] + ' ' + x['part'] for x in items))}; {sum(len(x['words']) for x in items)} words; audit {AUDIT}, punctuated {PUNCT}")
        print("sample.jsonl sha256", lp.digest((out / "sample.jsonl").read_bytes()))
        return 0
    d = Path(a.args[0])
    items = {x["id"]: x for x in rows(d / "sample.jsonl")}
    if a.do == "check":
        bad = 0
        for f in a.args[1:]:
            ans = rows(f)
            m = re.search(r"(audit|punctuated|\d+)\.jsonl$", f)
            need = set(re.findall(r"(?m)^(S\d+)  1\.", (d / f"packet-{m.group(1)}.txt").read_text(encoding="utf-8")))
            w = wrong(items, ans, need)
            bad += len(w)
            print(f"{f}: {len(ans)} sentences, {sum(len(x.get('clauses') or []) for x in ans)} clauses, {len(w)} faults", *w[:20], sep="\n  ")
        return int(bool(bad))
    if a.do in ("merge", "key"):
        (A, wa), (B, wb) = answers(items, a.args[1]), answers(items, a.args[2])
        if wa or wb:
            sys.exit(f"answers are not whole: {len(wa)} and {len(wb)} faults; run check")
        done, open_ = merge(A, B)
        if a.do == "merge":
            rng, page = random.Random(SEED), []
            for c in open_:
                two = [c["a"], c["b"]]
                rng.shuffle(two)
                say = lambda v: "no clause with this head" if not v else " or ".join(f"{lab} to {to}" + (f" ({items[c['id']]['shown'][to - 1]})" if to else "") for lab, to in v)
                page.append(f"## {c['id']}:{c['head']}\n{' '.join(f'{n}.{w}' for n, w in enumerate(items[c['id']]['shown'], 1))}\nWord {c['head']} ({items[c['id']]['shown'][c['head'] - 1]}).\n  one reader: {say(two[0])}\n  the other: {say(two[1])}\n")
            (d / "packet-third.txt").write_text("\n".join(page), encoding="utf-8", newline="\n")
            put(d / "agreement.json", agreement(A, B))
            print(json.dumps({"settled": sum(len(v) for v in done.values()), "for the third reader": len(open_), "agreement": agreement(A, B)}, indent=1))
            return 0
        K, bad = key(done, open_, [r for f in sorted(Path(a.args[3]).glob("*.jsonl")) for r in rows(f)])
        if bad:
            sys.exit("\n".join(bad[:20]))
        put(d / "reference.json", K)
        print(dict(Counter(v["status"] for s in K.values() for v in s.values())), "sha256", _load("lens_packet").digest((d / "reference.json").read_bytes()))
        return 0
    K = {i: {int(h): {**v, "accept": [tuple(x) for x in v["accept"]]} for h, v in s.items()} for i, s in get(a.args[1]).items()}
    out, per = score(list(items.values()), K, parse_at(a.args[2]))
    res = {"parse": a.args[2], "results": out}
    if a.base:
        old = score(list(items.values()), K, parse_at(a.base))[1]
        res["against"] = {"parse": a.base, **{p: compare([i for i, x in items.items() if x["pool"] == "base" and x["part"] == p], old, per) for p in ("working", "sealed")}}
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
