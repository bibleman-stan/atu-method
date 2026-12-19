"""The fixed test set for the BoFM parse (design: atu-nlp-wiki admin/parse-eval-design.md; labels: 2-evidence/parse-eval/convention-sheet.md).

  parse_eval.py draw --out DIR --rev REV     draw the sample from readers-bofm data/parses/v0-cache at REV; prints counts only. DIR is private
  parse_eval.py sheet --out FILE             the convention sheet as the readers see it: no grounds and no counts of what the parse does
  parse_eval.py check DIR FILE...            are a reader's answers whole, on these words, in the sheet's form?
  parse_eval.py agree DIR F F                how far two files or folders of answers agree on the sentences both hold
  parse_eval.py merge DIR A B [--audit F F]  A and B are folders of answers. Reader agreement, and the cases for the third reader; a clause that
                                             only an audit reader marked is a case too
  parse_eval.py key DIR A B ADJ [--audit F F]   the key, from the two readers and the third reader's answers; the same audit files as merge
                 [--revise FILE]             rows in the third reader's form that replace or add to what the key has, after a new version of the sheet
  parse_eval.py again DIR KEY --out FILE     the sentences whose words may hold a construction both main readers could have missed (AGAIN), with the key's marks
  parse_eval.py score DIR KEY PARSE [--base PARSE]   PARSE: a revision of readers-bofm, or a JSON file {verse: [sentences]} in the cache's form

Limit: where either of two words may be the root, a later parse that splits the sentence there has both right; the strict score does not see the
split (CodAM, 2026-12-18).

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
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20261219
SHEET = Path(__file__).resolve().parents[2] / "2-evidence" / "parse-eval" / "convention-sheet.md"
BASE, BASE_WORK, TOP, TOP_WORK, AUDIT, PUNCT = 250, 75, 40, 10, 40, 30
LABELS = ("root", "conj", "parataxis", "advcl", "acl", "acl:relcl", "ccomp", "xcomp", "csubj")
MAIN = ("advcl", "acl:relcl", "ccomp", "xcomp")   # the outcomes named before any scoring
ENTRIES, ADDED, APART = 57, 28, 39   # the sheet's entries; the first one only the third reader had; the one the treebanks label another way
# Where both main readers may have agreed against an entry of sheet 1.2. Found from the words, never from a parse (atu-nlp-wiki 7d50b5c).
BE = r"(?:am|art|is|are|was|wast|were|wert|be|been|being)"
STATES = ("naked alive dead weary faint sick lame blind deaf dumb drunk drunken asleep awake hungry thirsty angry wroth sorrowful glad joyful merry sad mournful silent "
          "dumb unpunished unclean clean pure spotless blameless guiltless innocent guilty holy righteous unrighteous wicked firm steadfast immovable faithful diligent fearless "
          "afraid fearful ashamed empty full rich poor desolate solitary alone free captive bound whole sound strong weak mighty humble lowly proud haughty penitent contrite "
          "miserable wretched happy cold hot dry wet pale speechless prostrate helpless childless barren white filthy bare barefoot safe secure unspotted unharmed unhurt").split()
AGAIN = {
    45: re.compile(r"\bnay\b", re.I),
    46: re.compile(r"\b" + BE + r"(?: [\w']+){0,3} (?:here|there) (?:in|at|on|upon|among|amongst|by|before|with|within|under|beneath|above|beyond|unto|near|round)\b|\b(?:so|thus) " + BE + r"\b|\b" + BE + r"(?: [\w']+){0,2} (?:so|thus)\b(?! [\w']+(?:ly|ed)\b)"
                   + r"|\b(?:that|who|whom|what|which|this|these|those|i|he|him|she|her|we|us|they|them|thou|ye) (?:it|this|that) " + BE + r"\b|\b(?:it|i|he|she|we|they|this|that|thou|ye)(?: not)? " + BE + r"(?: not)? (?:i|me|he|him|she|her|we|us|they|them|thou|thee|ye|this|that|these|those)\b", re.I),
    49: re.compile(r"\band(?: also)? that\b", re.I),
    52: re.compile(r"\b(?:" + "|".join(STATES) + r")\b", re.I),
    54: re.compile(r"\b(?:cause|reason)s? (?:that|why|wherefore)\b", re.I)}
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


def once(pairs: list) -> dict:
    """json keeps the last of two equal names and says nothing; here that is an error."""
    if len(dict(pairs)) < len(pairs):
        raise ValueError(f"a name given twice: {[k for k, n in Counter(k for k, _ in pairs).items() if n > 1][:3]}")
    return dict(pairs)


def get(p):
    return json.loads(Path(p).read_text(encoding="utf-8"), object_pairs_hook=once)


def fresh(p, text: str) -> None:
    """Write a file that is not there yet. Opening it is itself the test, so nothing that appears in between is written over."""
    try:
        with open(p, "x", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except FileExistsError:
        sys.exit(f"{Path(p).name} exists already; a key or a page is never written over. To check a revision only, leave --out off")


def put(p, obj):
    Path(p).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def rows(p):
    return [json.loads(x, object_pairs_hook=once) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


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
        out.setdefault(of[t[0]], (lab, 0 if t[1] == 0 else of.get(t[1], -1)))   # as the parse has it: a root hung on a word stays wrong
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


# ---------- the sheet ----------
def for_readers(t: str) -> str:
    """The sheet without its grounds. "Parse: 188 of 195" would tell a blind marker what the parse does (atu-nlp-wiki, 2026-12-18)."""
    t = "# How to mark the clauses\n\n" + t[t.index("## 1. "):]
    t = re.sub(r"\s*\*Ground: [^*]*\*", "", t)
    t = re.sub(r"(?m)^(\|[^|\n]*\|[^|\n]*\|)[^|\n]*\|$", r"\1", t.split("## 3. ")[0]) + "## 3. " + t.split("## 3. ", 1)[1]
    return re.sub(r" The report counts the cases[^\n]*", "", t)


def leaks(t: str) -> list:
    return re.findall(r"\b[Pp]arse\b(?! or a line layout)|Ground|\d[\d,]* of [\d,]*\d|\d+ on the", t)


def parse_grounded(t: str) -> set:
    """The numbered entries whose ground is, in whole or part, what the live parse does."""
    return {int(m.group(1)) for m in re.finditer(r"(?ms)^(\d+)\. (.*?)(?=^\d+\. |^#|\Z)", t[t.index("## 4. "):t.index("## 5. ")]) if re.search(r"\*Ground: [^*]*\bParse\b", m.group(2))}


# ---------- answers ----------
def norm(c: dict) -> list:
    """One clause's accepted answers, best first: [(label, to), ...]."""
    more = c.get("or") or []
    return [(x["label"], x["to"]) for x in [c] + (more if isinstance(more, list) else [more])]


def firsts(acc: list, *said) -> dict:
    """For a mark with more than one accepted answer: the answer each reader put first. Two when the two main readers agree on the set but not on its first."""
    return {"first": sorted({x[0] for x in said}, key=str)} if len(acc) > 1 else {}


def misfit(lab, to, head, n: int) -> bool:
    """The one test of an answer, for the readers, the third reader and the key: is this no label, no word, or a word hung on itself?"""
    return lab not in LABELS or type(to) is not int or not 0 <= to <= n or to == head or (to == 0) != (lab == "root")


def broken(acc: dict) -> list:
    """What is wrong with a whole sentence, head -> its accepted answers: not one root, or clauses that hang on each other in a ring."""
    sure, any_ = [h for h, v in acc.items() if {o[0] for o in v} == {"root"}], [h for h, v in acc.items() if any(o[0] == "root" for o in v)]
    bad = ["no root"] if not any_ else ["more than one root"] if len(sure) > 1 or sure and len(any_) > 1 else []
    ring = set(acc)
    while out := {h for h in ring if any(o[1] not in ring for o in acc[h])}:   # a head with one way out of what is left is in no ring
        ring -= out
    return bad + ["clauses that hang on each other"] * bool(ring)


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
                if not (c.get("rule") is None or type(c["rule"]) is int and 1 <= c["rule"] <= ENTRIES):
                    bad.append(f"{a['id']}: word {c['head']}: no such entry")
                for lab, to in norm(c):
                    if misfit(lab, to, c["head"], n):
                        bad.append(f"{a['id']}: word {c['head']}: {lab} to {to}")
            except (KeyError, TypeError):
                bad.append(f"{a['id']}: a clause not in the sheet's form")
        if not bad:
            if len({c["head"] for c in cl}) < len(cl):
                bad.append(f"{a['id']}: one head given twice")
            bad += [f"{a['id']}: {w}" for w in broken({c["head"]: norm(c)[:1] for c in cl})]
    return bad


def merge(A: dict, B: dict, audits: list = ()) -> tuple:
    """Two readers' answers, id -> clauses. Returns the settled clauses and the cases for the third reader, who also sees what an unsure
    reader proposed. The order of a reader's answers, and which reader is A, change nothing.
    audits: the audit readers' answers, for some of the sentences. A clause that one of them marks and neither main reader does is a case, shown
    to the third reader like any other."""
    done, open_ = defaultdict(dict), []
    for i in sorted(A):
        a, b = ({c["head"]: c for c in X[i]} for X in (A, B))
        for h in sorted(set(a) | set(b)):
            two = [x[h] for x in (a, b) if h in x]
            rules = sorted({c["rule"] for c in two if c.get("rule")})
            say = [sorted(set(norm(x[h]))) if h in x else [] for x in (a, b)]
            if len(two) == 2 and say[0] == say[1] and not any(c.get("unclear") for c in two):
                done[i][h] = {"accept": say[0], **firsts(say[0], *map(norm, two)), "status": "agreed", "rules": rules}
            else:
                open_.append({"id": i, "head": h, "a": say[0], "b": say[1], "unsure": [bool(x.get(h, {}).get("unclear")) for x in (a, b)], "rules": rules})
        extra = [{c["head"]: c for c in X.get(i, ())} for X in audits]
        for h in sorted({h for x in extra for h in x} - set(a) - set(b)):
            two = ([x[h] for x in extra if h in x] + [{}])[:2]
            open_.append({"id": i, "head": h, "a": sorted(set(norm(two[0]))), "b": sorted(set(norm(two[1]))) if two[1] else [],
                          "unsure": [bool(c.get("unclear")) for c in two], "rules": sorted({c["rule"] for c in two if c.get("rule")}), "audit": True})
    return done, open_


def shares(acc: list) -> dict:
    """A clause with several accepted labels counts as an equal part of each, so the order of the answers decides nothing."""
    labs = {x[0] for x in acc}
    return {k: 1 / len(labs) for k in labs}


def agreement(A: dict, B: dict) -> dict:
    """Positive agreement, 2 x both / (A's + B's), at each level, then per label."""
    n, both = Counter(), Counter()
    for i in set(A) & set(B):
        a, b = ({c["head"]: norm(c) for c in X[i]} for X in (A, B))
        for X in (a, b):
            for v in X.values():
                n.update({k: 1 for k in ("found", "label", "attachment", "strict")})
                n.update(shares(v))
        for h in set(a) & set(b):
            both["found"] += 1
            for k, j in (("label", 0), ("attachment", 1)):
                both[k] += bool({x[j] for x in a[h]} & {x[j] for x in b[h]})
            both["strict"] += bool(set(a[h]) & set(b[h]))
            x, y = shares(a[h]), shares(b[h])
            both.update({k: min(x[k], y[k]) for k in set(x) & set(y)})
    return {k: {"agreement": round(2 * both[k] / n[k], 3), "marked by the two": round(n[k], 1)} for k in ("found", "label", "attachment", "strict") + LABELS if n[k]}


def key(items: dict, done: dict, open_: list, adj: list) -> tuple:
    """adj rows: {"case": "S001:7", "accept": [{"label", "to"}, ...]}, {"case", "none": true} (no clause there) or {"case", "unresolved": true}.
    "rule" names the entry of the sheet that decided it, if one did."""
    out, rows_, bad = {i: dict(v) for i, v in done.items()}, {r.get("case"): r for r in adj}, []
    rules = {f"{c['id']}:{c['head']}": c["rules"] for c in open_}
    late = {f"{c['id']}:{c['head']}" for c in open_ if c.get("audit")}
    if set(rows_) != set(rules) or len(adj) != len(rules):
        return {}, [f"the third reader's answers do not match the cases ({len(rules)} cases, {len(adj)} answers)"]
    for k, r in rows_.items():
        i, h = k.rsplit(":", 1)
        acc = sorted({(x.get("label"), x.get("to")) for x in r.get("accept") or []}, key=str)
        if bool(acc) + bool(r.get("none")) + bool(r.get("unresolved")) != 1 or not (r.get("rule") is None or type(r["rule"]) is int and 1 <= r["rule"] <= ENTRIES):
            bad.append(f"{k}: needs exactly one of accept, none, unresolved, and a rule that is on the sheet or none")
            continue
        out.setdefault(i, {})[int(h)] = {"accept": acc, **firsts(acc, [(x["label"], x["to"]) for x in r.get("accept") or []]), "status": "unresolved" if r.get("unresolved") else "none" if r.get("none") else "several" if len(acc) > 1 else "adjudicated", "rules": sorted({*rules[k], *([r["rule"]] if r.get("rule") else [])}), "decided_by": r.get("rule"), **({"audit_only": True} if k in late else {})}
    return out, bad or unfit(list(items.values()), out)


def revise(items: dict, gold: dict, rows_: list) -> tuple:
    """The key after a new version of the sheet: each row replaces the mark on one word, or adds one, and names the entry that calls for it.
    What stood there before is kept beside it, so that a change of rule never looks like a reader's answer."""
    out, bad, seen, kept, anew = {i: dict(v) for i, v in gold.items()}, [], set(), set(), set()
    for r in rows_:
        k = str(r.get("case"))
        m, acc = re.fullmatch(r"([A-Za-z0-9]+):([1-9][0-9]*)", k), sorted({(x.get("label"), x.get("to")) for x in r.get("accept") or []}, key=str)
        does = [f for f in ("accept", "none", "keep") if f in r]
        if (not m or m.group(1) not in gold or k in seen or len(does) != 1 or set(r) != {"case", "rule", *does} or not (acc if does == ["accept"] else r[does[0]] is True)
                or type(r["rule"]) is not int or not 1 <= r["rule"] <= ENTRIES):
            bad.append(f"{k}: needs a sentence of the sample, one row, exactly one of accept, none and keep, and the entry that calls for it")
            continue
        seen.add(k)
        i, h = m.group(1), int(m.group(2))
        was = out[i].get(h)
        if does == ["keep"]:
            kept.add((i, h))
            continue
        new = {"accept": acc, **firsts(acc, [(x["label"], x["to"]) for x in r.get("accept") or []]), "status": "none" if r.get("none") else "several" if len(acc) > 1 else "adjudicated"}
        if was and set(map(tuple, was["accept"])) == set(acc) and (was["status"] == "none") == (new["status"] == "none") and was.get("first") == new.get("first"):
            bad.append(f"{k}: changes nothing")
            continue
        if not was and not acc:
            bad.append(f"{k}: there is no mark to take away")
            continue
        anew.add((i, h))
        out[i][h] = {**new, "rules": sorted({*(was or {}).get("rules", []), r["rule"]}), "decided_by": r["rule"], "revised_from": {"accept": was["accept"], "status": was["status"]} if was else None,
                     **({"audit_only": True} if (was or {}).get("audit_only") else {})}
    moot, off = {(i, h) for i, h in kept}, lambda i, to: out[i].get(to, {}).get("status") == "none" and out[i][to].get("revised_from")
    for i, v in out.items():
        for h, c in v.items():
            on = [to for _, to in c["accept"] if off(i, to)]
            moot -= {(i, h)} if on else set()
            if on and (i, h) not in kept | anew:
                bad.append(f'{i}:{h}: hangs on word {on[0]}, which no longer heads a clause. Give it a new row, or, if it belongs on that word all the same, {{"case": "{i}:{h}", "keep": true, "rule": n}}')
    bad += [f"{i}:{h}: keep is only for a clause that hangs on a head this revision took away" for i, h in sorted(moot)]
    return out, bad or unfit(list(items.values()), out)


def again(items: dict, gold: dict) -> tuple:
    """(page, how many sentences per entry). The page shows the whole sentence with the key's marks, since a new head moves what hangs on it."""
    page, n = [], Counter()
    for i, x in sorted(items.items()):
        why = [e for e, rx in AGAIN.items() if rx.search(" ".join(x["words"]))]
        if not why:
            continue
        n.update(why)
        w = x["shown"]
        marks = [f"  {h} ({w[h - 1]}): " + ("not settled" if v["status"] == "unresolved" else "no clause" if not v["accept"] else " or ".join(f"{a} to {b}" + (f" ({w[b - 1]})" if b else "") for a, b in v["accept"])) for h, v in sorted(gold[i].items())]
        page.append(f"## {i}   look for: {', '.join(f'entry {e}' for e in why)}\n" + " ".join(f"{k}.{y}" for k, y in enumerate(w, 1)) + "\n" + "\n".join(marks) + "\n")
    return "\n".join(page), {**{e: n[e] for e in AGAIN}, "sentences": len(page)}


def unfit(items: list, gold: dict) -> list:
    """The sample and the key belong together: each sentence once, each with its answers, each answer possible on its words."""
    bad, seen = [], Counter(x["id"] for x in items)
    bad += [f"{i}: {n} times in the sample" for i, n in seen.items() if n > 1] + [f"{i}: not in both the sample and the key" for i in sorted(set(seen) ^ set(gold))]
    if bad or not items:
        return bad or ["the sample is empty"]
    for x in items:
        n, g = len(x["words"]), gold[x["id"]]
        for h, v in g.items():
            if not (type(h) is int and 1 <= h <= n) or v["status"] not in ("agreed", "adjudicated", "several", "none", "unresolved") or bool(v["accept"]) != (v["status"] not in ("none", "unresolved")) or any(misfit(*o, h, n) for o in v["accept"]):
                bad.append(f"{x['id']}: word {h}: not a possible answer")
            f = v.get("first")
            if (len(v["accept"]) > 1) != (f is not None) or f is not None and not (1 <= len(f) <= 2 and len(set(f)) == len(f) and set(f) <= set(v["accept"])):
                bad.append(f"{x['id']}: word {h}: a mark with several answers names its first one or two, from among them; any other mark names none")
        loose = any(v["status"] == "unresolved" for v in g.values())
        bad += [f"{x['id']}: {w}" for w in broken({h: v["accept"] for h, v in g.items() if v["accept"]}) if not (loose and w == "no root")]
    return bad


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


def lead(gold: dict) -> dict:
    """One sentence's key with only the first accepted answer of each mark (atu-nlp-wiki, 2026-12-19), to bound what the second answers are worth."""
    return {h: {**g, "accept": g["first"] if len(g["accept"]) > 1 else g["accept"]} for h, g in gold.items()}


def bare_key(gold: dict) -> dict:
    """A reduced sentence in the form unfit() tests: what is left of each mark is all there is."""
    return {h: {**{k: v for k, v in g.items() if k != "first"}, **({"first": g["accept"]} if len(g["accept"]) > 1 else {})} for h, g in gold.items()}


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
        if ok["label"]:   # whichever accepted label the parse has, each earns the part it would lose on a miss
            c.update({(k, "tp"): v for k, v in shares(acc).items()})
        else:
            c[lab, "fp"] += 1
    for h, acc in true.items():
        lab, to = got.get(h, (None, None))
        ok = {"found": h in got, "label": lab in {x[0] for x in acc}, "attachment": to in {x[1] for x in acc}, "strict": (lab, to) in acc}
        for k, v in ok.items():
            c[k, "fn"] += not v
        if not ok["label"]:
            c.update({(k, "fn"): v for k, v in shares(acc).items()})
    return c


def prf(c: Counter, k: str) -> dict:
    tp, fp, fn = c[k, "tp"], c[k, "fp"], c[k, "fn"]
    return {"precision": round(tp / (tp + fp), 3) if tp + fp else None, "recall": round(tp / (tp + fn), 3) if tp + fn else None,
            "f1": round(2 * tp / (2 * tp + fp + fn), 3) if tp + fp + fn else None, "right": round(tp, 2), "extra": fp, "missed": round(fn, 2)}


def score(items: list, gold: dict, verses: dict, lean=frozenset()) -> tuple:
    """(totals per pool and part, what the parse has for each scored sentence). lean: the entries grounded in the live parse; cases resting on them favor it."""
    bad = unfit(items, gold)
    assert not bad, f"the sample and the key do not fit: {bad[:5]}"
    per, cover = {}, defaultdict(Counter)
    for x in items:
        g, got, k = gold[x["id"]], locate(x, verses), f"{x['pool']} {x['part']}"
        cover[k].update(eligible=1, aligned=got is not None, clauses_in_key=sum(v["status"] != "none" for v in g.values()), unresolved=sum(v["status"] == "unresolved" for v in g.values()))
        if got is not None:
            per[x["id"]] = got
            cover[k]["scored"] += 1
            live = [v for v in g.values() if v["status"] not in ("none", "unresolved")]
            cover[k].update(clauses_scored=len(live), on_entries_grounded_in_the_parse=sum(bool(lean & set(v.get("rules", ()))) for v in live),
                            decided_by_entries_added_for_the_third_reader=sum((v.get("decided_by") or 0) >= ADDED for v in live),
                            on_entry_39=sum(APART in v.get("rules", ()) for v in live), on_entry_39_missed=sum(APART in v.get("rules", ()) and h not in got for h, v in g.items() if v in live))
    out = {}
    for k in cover:
        tot = sum((tally(per[x["id"]], gold[x["id"]]) for x in items if x["id"] in per and f"{x['pool']} {x['part']}" == k), Counter())
        mine = [tally(per[x["id"]], gold[x["id"]]) for x in items if x["id"] in per and f"{x['pool']} {x['part']}" == k]
        here = [x for x in items if x["id"] in per and f"{x['pool']} {x['part']}" == k]
        cut = {x["id"]: lead(gold[x["id"]]) for x in here}
        tree = [x for x in here if not unfit([x], {x["id"]: bare_key(cut[x["id"]])})]   # first answers of different readers need not make one tree
        one = sum((tally(per[x["id"]], cut[x["id"]]) for x in tree), Counter())
        twos = [v for x in tree for v in gold[x["id"]].values() if len(v["accept"]) > 1]
        out[k] = {"first_answer_only": {"sentences": len(tree), "sentences_left_out_because_the_first_answers_make_no_tree": len(here) - len(tree), "marks_with_two_or_more_answers": len(twos), "of_them_the_readers_differ_on_the_first": sum(len(v["first"]) > 1 for v in twos),
                                        **{m: prf(one, m)["f1"] for m in ("found", "label", "attachment", "strict") + MAIN}},
                  "f1_interval_95": spread(mine), "coverage": dict(cover[k]), **{m: prf(tot, m) for m in ("found", "label", "attachment", "strict")}, "labels": {m: prf(tot, m) for m in LABELS}}
    return out, per


def spread(T: list, n=2000, seed=SEED) -> dict:
    """A 95% interval for each F1, resampled by sentence (design, item 13). T: one tally per sentence. Too few cases gives none."""
    rng, out = random.Random(seed), {}
    picks = [sum((rng.choice(T) for _ in T), Counter()) for _ in range(n)]
    for k in ("found", "label", "attachment", "strict") + MAIN:
        f = sorted(y for y in (prf(p, k)["f1"] for p in picks) if y is not None)
        out[k] = [f[int(.025 * len(f))], f[int(.975 * len(f)) - 1]] if len(f) >= .9 * n else None
    return out


def compare(ids: list, gold: dict, old: dict, new: dict, labels=MAIN, n=2000, seed=SEED) -> dict:
    """New minus old F1 on the same sentences, with a 95% interval resampled by sentence. A case is a word that the key, or either parse,
    gives this label: fixed when only the new parse has it right, broken when only the old one had."""
    both = [i for i in ids if i in old and i in new]
    out = {"sentences paired": len(both), "left out, not aligned in both": len(ids) - len(both)}
    if not both:
        return {**out, **{lab: "unavailable: no sentence is scored in both" for lab in labels}}
    T = {i: (tally(old[i], gold[i]), tally(new[i], gold[i])) for i in both}
    f = lambda j, pick, lab: prf(sum((T[i][j] for i in pick), Counter()), lab)["f1"]
    rng = random.Random(seed)
    picks = [[rng.choice(both) for _ in both] for _ in range(n)]
    for lab in labels:
        moves = Counter()
        for i in both:
            g = {h: {x[0] for x in v["accept"]} for h, v in gold[i].items() if v["status"] != "unresolved"}
            shut = {h for h, v in gold[i].items() if v["status"] == "unresolved"}
            for h in (set(g) | set(old[i]) | set(new[i])) - shut:
                a, b = (s[i].get(h, (None,))[0] for s in (old, new))
                if lab in g.get(h, set()) | {a, b}:
                    was, is_ = (x in g[h] if g.get(h) else x is None for x in (a, b))
                    moves["fixed" if is_ and not was else "broken" if was and not is_ else "still right" if is_ else "still wrong"] += 1
        d = sorted(y - x for p in picks for x, y in [(f(0, p, lab), f(1, p, lab))] if x is not None and y is not None)
        a, b = f(0, both, lab), f(1, both, lab)
        if a is None or b is None or len(d) < .9 * n:
            out[lab] = {"unavailable": "too few cases", **moves}
            continue
        lo, hi = d[int(.025 * len(d))], d[int(.975 * len(d)) - 1]
        out[lab] = {"difference": round(b - a, 3), "interval": [round(lo, 3), round(hi, 3)], "improved": lo > 0, "worse": hi < 0, **moves}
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
    K, bad = key(items, done, open_, adj)
    assert bad == [] and [K[x["id"]][h]["status"] for h in (2, 4, 5, 7, 9)] == ["agreed", "none", "agreed", "adjudicated", "several"], (K, bad)
    assert K[x["id"]][9]["accept"] == [("acl", 4), ("advcl", 7)] and K[x["id"]][9]["first"] == [("advcl", 7)] and "first" not in K[x["id"]][7], "the third reader's first answer is kept apart from the sorted set"
    assert lead(K[x["id"]])[9]["accept"] == [("advcl", 7)] and lead(K[x["id"]])[7] == K[x["id"]][7]
    assert (tally({9: ("acl", 4)}, K[x["id"]])["strict", "tp"], tally({9: ("acl", 4)}, lead(K[x["id"]]))["strict", "tp"], tally({9: ("advcl", 7)}, lead(K[x["id"]]))["strict", "tp"]) == (1, 0, 1), "a second answer earns nothing when only first answers count"
    both = [merge({x["id"]: good[:3] + [C(9, *u)]}, {x["id"]: good[:3] + [C(9, *v)]})[0][x["id"]][9]["first"] for u, v in (((("advcl", 7, ("acl", 4)),) * 2)[0:2], (("advcl", 7, ("acl", 4)), ("acl", 4, ("advcl", 7))))]
    assert both == [[("advcl", 7)], [("acl", 4), ("advcl", 7)]], both
    nine = lambda **k: {x["id"]: {**K[x["id"]], 9: {**K[x["id"]][9], **k}}}
    assert unfit([x], K) == [] and all(unfit([x], nine(first=f)) for f in (None, [], [("conj", 5)], [("acl", 4)] * 2, [("acl", 4), ("advcl", 7), ("conj", 5)])), "must-find: no first answer, or one that is not accepted"
    assert unfit([x], {x["id"]: {**K[x["id"]], 7: {**K[x["id"]][7], "first": [("conj", 5)]}}}), "must-find: a first answer where there is only one"
    assert not revise(items, K, [row(9, accept=[{"label": "acl", "to": 4}, {"label": "advcl", "to": 7}], rule=49)])[1], "must-not: the same answers, another one first"
    assert "changes nothing" in revise(items, K, [row(9, accept=[{"label": "advcl", "to": 7}, {"label": "acl", "to": 4}], rule=49)])[1][0]
    # 5 and 7 each stand on the root or on each other; with first answers only they hang on each other
    ring = {x["id"]: {2: K[x["id"]][2], 5: {"accept": [("advcl", 7), ("ccomp", 2)], "first": [("advcl", 7)], "status": "several", "rules": []}, 7: {"accept": [("conj", 2), ("conj", 5)], "first": [("conj", 5)], "status": "several", "rules": []}}}
    got3 = score([x], ring, {"alma 1:1": [s, pair]})[0]["base " + x["part"]]["first_answer_only"]
    assert (got3["sentences"], got3["sentences_left_out_because_the_first_answers_make_no_tree"], got3["strict"]) == (0, 1, None), got3
    got4 = score([x], K, {"alma 1:1": [s, pair]})[0]["base " + x["part"]]["first_answer_only"]
    assert (got4["sentences"], got4["marks_with_two_or_more_answers"], got4["of_them_the_readers_differ_on_the_first"]) == (1, 1, 0), got4
    assert key(items, done, open_, adj[1:])[1] and key(items, done, open_, adj[:2] + [row(9)])[1] and key(items, done, open_, adj[:2] + [row(9, none=True, unresolved=True)])[1], "must-find: a case missing, empty or answered twice"
    ruled = {x["id"]: [{**c, "rule": 8} if c["head"] in (5, 9) else c for c in good]}
    d2, o2 = merge(ruled, B)
    assert d2[x["id"]][5]["rules"] == [8] and d2[x["id"]][2]["rules"] == [] and key(items, d2, o2, adj)[0][x["id"]][9]["rules"] == [8] and wrong(items, ans([{**good[0], "rule": 99}, *good[1:]]), {x["id"]})
    got2 = score([x], key(items, d2, o2, adj)[0], {"alma 1:1": [s, pair]}, {8})[0]["base " + x["part"]]["coverage"]
    assert (got2["clauses_scored"], got2["on_entries_grounded_in_the_parse"]) == (4, 2), got2
    lost = {x["id"]: good[:3]}   # neither main reader marks the fourth clause
    d3, o4 = merge(lost, lost, [{x["id"]: good}, {}])
    assert [(c["head"], c["audit"], c["b"]) for c in o4] == [(good[3]["head"], True, [])] and not merge(lost, lost)[1], "must-find: a clause only an audit reader marked"
    assert not merge({x["id"]: good}, lost, [{x["id"]: good}])[1][0].get("audit") and not merge(lost, lost, [lost])[1], "a clause a main reader marked is no audit case"
    o5 = merge(lost, lost, [{x["id"]: good}, {x["id"]: good[::-1]}])[1][0]
    assert [p_[0] for p_ in proposals(o5)] == [o5["a"], []] and [p_[0] for p_ in proposals(o4[0])] == [o4[0]["a"], []], "must-find: 'no clause' stands beside the audit readers' answers"
    assert len(proposals({"a": [("acl", 4)], "b": [], "unsure": [False, False]})) == 2, "a case of the main readers has their two answers"
    assert proposals({"a": [("acl", 4)], "b": [("acl", 4)], "unsure": [True, False]}) == [([("acl", 4)], False)], "one answer two gave stands once"
    this, that = C(9, "advcl", 7, ("acl", 4)), C(9, "acl", 4, ("advcl", 7))
    assert twice([{x["id"]: good[:3] + [this]}, {x["id"]: [that] + good[2::-1]}]), "must-find: a copy with its clauses and answers in another order"
    assert twice([lost, {**lost}]) and not twice([lost, {x["id"]: good}]) and not twice([{}, {}]), "one reader given twice"
    late = key(items, d3, o4, [{"case": f"{x['id']}:{good[3]['head']}", "none": True}])[0][x["id"]][good[3]["head"]]
    assert (late["status"], late["audit_only"]) == ("none", True) and agreement({**lost, "S999": good}, lost) == agreement(lost, lost), "only sentences both hold are compared"
    k39 = key(items, done, open_, [adj[0], adj[1], {**adj[2], "rule": 39}])[0]
    c39 = score([x], k39, {"alma 1:1": [p0 := [t_ if n != 11 else [*t_[:2], "obl", *t_[3:]] for n, t_ in enumerate(s)], pair]})[0]["base " + x["part"]]["coverage"]
    assert p0 and (c39["decided_by_entries_added_for_the_third_reader"], c39["on_entry_39"], c39["on_entry_39_missed"]) == (1, 1, 1), c39
    assert key(items, done, open_, [adj[0], adj[1], {**adj[2], "rule": ENTRIES + 1}])[1], "must-find: an entry the sheet does not have"
    # a later version of the sheet (2026-12-18): word 9 changes, word 4 is added, word 7 stays
    R1, bad = revise(items, K, [row(9, accept=[{"label": "advcl", "to": 5}], rule=52), row(3, accept=[{"label": "acl", "to": 4}], rule=52)])
    assert bad == [] and R1[x["id"]][9]["accept"] == [("advcl", 5)] and R1[x["id"]][9]["revised_from"]["status"] == "several" and R1[x["id"]][3]["revised_from"] is None and R1[x["id"]][7] == K[x["id"]][7], (R1, bad)
    assert K[x["id"]][9]["status"] == "several" and 3 not in K[x["id"]], "the earlier key is not touched"
    gone = revise(items, K, [row(9, none=True, rule=53)])
    assert not gone[1] and gone[0][x["id"]][9]["status"] == "none" and prf(tally(locate(x, {"alma 1:1": [s, pair]}), gone[0][x["id"]]), "found")["extra"] == 1, "a mark taken away counts the parse's clause there as extra"
    for why, rs in (("no entry named", [row(9, none=True)]), ("changes nothing", [row(7, accept=[{"label": "conj", "to": 5}], rule=52)]), ("twice", [row(9, none=True, rule=53)] * 2), ("nothing to take away", [row(1, none=True, rule=53)]),
                    ("no such sentence", [{"case": "S999:2", "none": True, "rule": 53}]), ("a second root", [row(9, accept=[{"label": "root", "to": 0}], rule=52)]), ("a word that is not there", [row(12, accept=[{"label": "acl", "to": 2}], rule=52)])):
        assert revise(items, K, rs)[1], f"must-find: a revision with {why}"
    under = {x["id"]: {**K[x["id"]], 8: {"accept": [("advcl", 9)], "status": "adjudicated", "rules": []}}}
    assert "no longer heads" in revise(items, under, [row(9, none=True, rule=53)])[1][0], "must-find: a clause left on a word that is no longer a head"
    assert not revise(items, under, [row(9, none=True, rule=53), row(8, accept=[{"label": "advcl", "to": 5}], rule=53)])[1], "must-not: the clause moved along with its head"
    stay = {"case": f"{x['id']}:8", "keep": True, "rule": 53}
    assert not revise(items, under, [row(9, none=True, rule=53), stay])[1], "must-not: kept on that word on purpose"
    assert not revise(items, under, [row(9, none=True, rule=53), row(8, accept=[{"label": "conj", "to": 9}], rule=53)])[1], "must-not: a new label for a clause that stays on that word"
    assert "needs a sentence" in revise(items, K, [{**row(9, none=True, rule=53), "case": f"{x['id']}:\u0669"}])[1][0], "must-find: a digit of another script"
    assert revise(items, under, [stay])[1], "must-find: keep where nothing was taken away"
    two = {x["id"]: {**K[x["id"]], 8: {"accept": [("advcl", 2), ("advcl", 10)], "first": [("advcl", 10)], "status": "several", "rules": []}}}
    for why, g, rs in (("the same word as 9 and 09", K, [row(9, none=True, rule=53), {"case": f"{x['id']}:09", "accept": [{"label": "advcl", "to": 5}], "rule": 53}]),
                       ("the same two answers in another order", two, [row(8, accept=[{"label": "advcl", "to": 10}, {"label": "advcl", "to": 2}], rule=53)]),
                       ("none and unresolved", K, [row(9, none=True, unresolved=True, rule=53)]), ("none and accept", K, [row(9, none=True, accept=[{"label": "advcl", "to": 5}], rule=53)])):
        got = revise(items, g, rs)[1]
        assert got and ("changes nothing" in got[0] if g is two else "needs a sentence" in got[0]), (why, got)
    assert "9 (wroth): not settled" in again({x["id"]: x}, {x["id"]: {9: {"accept": [], "status": "unresolved", "rules": []}}})[0]
    with tempfile.TemporaryDirectory() as tmp:
        fresh(Path(tmp) / "a", "one")
        try:
            fresh(Path(tmp) / "a", "two")
            raise AssertionError("must-find: a file that is there already")
        except SystemExit:
            assert (Path(tmp) / "a").read_text(encoding="utf-8") == "one"
    text, n = again({x["id"]: x}, K)
    assert n["sentences"] == 1 and n[52] == 1 and n[46] == 0 and "look for: entry 52" in text and "9 (wroth): acl to 4" in text and x["ref"] not in text and x["part"] not in text, (text, n)
    assert again({"S1": {**x, "words": ["He", "went"], "shown": ["He", "went"]}}, {"S1": {}})[1]["sentences"] == 0
    for e, yes, no in ((45, "he said nay", "he said no"), (46, "they were there in the wilderness", "there were men in the land"), (46, "and so was it", "he did so"), (46, "I knew not who was he that it was", "and it came to pass that he went"), (46, "it is I", "it is good"), (46, "he is here among us", "he came here among us"), (49, "of the plates and that they were hid", "he said that they went"),
                       (52, "he came home weary", "he came home"), (54, "for this cause that they might go", "because that they went")):
        assert AGAIN[e].search(yes) and not AGAIN[e].search(no), (e, yes, no)
    full = locate(x, {"alma 1:1": [s, pair]})
    T_ = [tally(full, K[x["id"]]), tally({h: v for h, v in full.items() if h != 5}, K[x["id"]])] * 10
    sp = spread(T_, n=400)
    assert sp["xcomp"] is None and sp["found"][0] < prf(sum(T_, Counter()), "found")["f1"] < sp["found"][1] <= 1 and spread(T_[:1] * 5, n=50)["found"] == [1.0, 1.0] and sp == spread(T_, n=400), sp
    found = [int(n) for n in re.findall(r"(?m)^(\d+)\. ", SHEET.read_text(encoding="utf-8").split("## 4. ")[1].split("## 5. ")[0])]
    assert found == list(range(1, ENTRIES + 1)), "the sheet's entries are not what the script expects"
    page = "# T\n\nGround: Parse.\n\n## 1. A\n\n| C | H | Ground |\n|---|---|---|\n| a | b | UD |\n\n## 3. L\n\n| `acl` | x | y |\n\n## 4. S\n\n1. One. *Ground: Parse (5 of 6).*\n2. Two. *Ground: UD.* More.\n   Still two. *Ground: Ours, on the Parse.*\n3. The word parse stands here.\n\n## 5. Use\n\n- Rule. The report counts the cases that lean.\n"
    assert parse_grounded(page) == {1, 2} and leaks(page) and for_readers(page) == "# How to mark the clauses\n\n## 1. A\n\n| C | H |\n|---|---|\n| a | b |\n\n## 3. L\n\n| `acl` | x | y |\n\n## 4. S\n\n1. One.\n2. Two. More.\n   Still two.\n3. The word parse stands here.\n\n## 5. Use\n\n- Rule.\n", for_readers(page)
    assert leaks("188 of 195") and leaks("the parse has") and not leaks("a parse or a line layout"), "leaks"
    V1 = {"alma 1:1": [s, pair]}
    full = tally(locate(x, V1), K[x["id"]])
    assert all(prf(full, k)["f1"] == 1.0 for k in ("found", "label", "attachment", "strict", "ccomp", "conj")), full
    # planted parse errors: 5 relabeled parataxis (label wrong, word right); 9 hung on 5 (label right, word wrong); 7 lost; a false acl on 4
    p = [list(t) for t in s]
    p[6][2], p[11][1], p[8][2], p[5][2] = "parataxis", 7, "obl", "acl"
    c = tally(locate(x, {"alma 1:1": [p, pair]}), K[x["id"]])
    want = {"found": (3, 1, 1), "label": (2, 2, 2), "attachment": (2, 2, 2), "strict": (1, 3, 3), "ccomp": (0, 0, 1), "parataxis": (0, 1, 0), "conj": (0, 0, 1), "acl": (.5, 1, 0), "advcl": (.5, 0, 0)}   # word 9 accepts advcl or acl: half each
    assert {k: (prf(c, k)["right"], prf(c, k)["extra"], prf(c, k)["missed"]) for k in want} == want, c
    K2 = {**K[x["id"]], 4: {"accept": [], "status": "unresolved"}}
    assert prf(tally(locate(x, {"alma 1:1": [p]}), K2), "found")["extra"] == 0, "an unresolved word counts neither way"
    moved = {"alma 1:1": [pair, s]}
    assert locate(x, moved) is None and score([x], K, moved)[0]["base " + x["part"]]["coverage"]["aligned"] == 0, "must-find: words that moved are unscorable, and counted"
    G, was, now_ = {str(n): K[x["id"]] for n in range(40)}, locate(x, {"alma 1:1": [p, pair]}), locate(x, V1)
    ids = list(G)
    of_ = lambda v: {i: v for i in ids}
    r = compare(ids, G, of_(was), of_(now_), n=200)
    assert r["ccomp"]["improved"] and r["ccomp"]["fixed"] == 40 and "broken" not in r["ccomp"] and r["xcomp"] == {"unavailable": "too few cases"} and r["sentences paired"] == 40, r
    assert compare(ids, G, of_(now_), of_(was), n=200)["ccomp"]["broken"] == 40 and not compare(ids, G, of_(now_), of_(now_), n=200)["ccomp"]["improved"]
    # CodAM's five, 2026-12-18
    none = compare(ids, G, {}, of_(now_), n=50)
    assert none["sentences paired"] == 0 and none["left out, not aligned in both"] == 40 and isinstance(none["ccomp"], str), "(5) nothing paired is unavailable, not a zero"
    hung = [list(t_) for t_ in s]
    hung[1][1] = 7
    assert locate(x, {"alma 1:1": [hung]})[2] == ("root", 5) and not tally(locate(x, {"alma 1:1": [hung]}), K[x["id"]])["root", "fn"] and prf(tally(locate(x, {"alma 1:1": [hung]}), K[x["id"]]), "strict")["extra"] == 1, "(1) a root hung on a word is wrong"
    for to in (7, 10, -1, True, 0):   # itself, no such word, a lost word, a boolean, the root's place
        assert key(items, done, open_, [adj[0], row(7, accept=[{"label": "conj", "to": to}]), adj[2]])[1], f"(1) must refuse an attachment to {to!r}"
    P2, Q2 = ({x["id"]: good[:1] + [C(5, *o)] + good[2:]} for o in (("ccomp", 2, ("advcl", 2)), ("advcl", 2, ("ccomp", 2))))
    k1, k2 = key(items, *merge(P2, Q2), [])[0], key(items, *merge(Q2, P2), [])[0]
    lost = {h: v for h, v in now_.items() if h != 5}
    assert k1 == k2 and tally(lost, k1[x["id"]])["ccomp", "fn"] == tally(lost, k1[x["id"]])["advcl", "fn"] == .5 and agreement(P2, Q2) == agreement(Q2, P2), "(2) neither the order of answers nor of readers counts"
    g = agreement({x["id"]: good[:1] + [C(5, "ccomp", 2)]}, {x["id"]: good[:1] + [C(5, "advcl", 2, ("ccomp", 2))]})   # ccomp 2 x .5 / 1.5; advcl 0 / .5
    assert g["ccomp"]["agreement"] == .667 and g["advcl"]["agreement"] == 0, f"(3) one reader's label is no agreement: {g}"
    o3 = merge({x["id"]: good[:3] + [{**good[3], "unclear": True}]}, {x["id"]: good})[1]
    assert o3[0]["a"] == [("advcl", 7)] and o3[0]["unsure"] == [True, False], "(3) the third reader sees what an unsure reader proposed"
    # CodAM's three, 2026-12-18, second round
    two = {**K[x["id"]], 5: {"accept": [("advcl", 2), ("ccomp", 2)], "status": "several"}}
    G2 = {str(n): two if n < 20 else K[x["id"]] for n in range(40)}
    cc, ad = ({str(n): {**now_, 5: (lab, 2)} if n < 20 else lost for n in range(40)} for lab in ("ccomp", "advcl"))
    for a_, b_ in ((cc, ad), (ad, cc)):
        sw = compare(list(G2), G2, a_, b_, n=200)["ccomp"]
        assert sw["difference"] == 0 and sw["interval"] == [0, 0] and not sw["improved"] and not sw["worse"] and "fixed" not in sw, f"a change from one accepted label to another is no change: {sw}"
    assert (tally(now_, two)["ccomp", "tp"], tally(now_, two)["advcl", "tp"]) == (.5, 1.0), "a hit earns what a miss loses; word 9 gives advcl its other half"
    assert key(items, done, open_, [row(4, accept=[{"label": "root", "to": 0}]), *adj[1:]])[1] and not broken({2: [("root", 0), ("conj", 5)], 5: [("root", 0), ("conj", 2)]}), "must-find: a second root beside a sure one; two words of which either may be the root are allowed"
    assert broken({2: [("root", 0)], 5: [("advcl", 7)], 7: [("conj", 5)]}) and wrong(items, ans([good[0], C(5, "ccomp", 7), C(7, "conj", 5)]), {x["id"]}), "must-find: a ring"
    assert broken({2: [("root", 0)], 1: [("advcl", 3), ("advcl", 4)], 3: [("conj", 1)], 4: [("conj", 1)]}), "must-find: a ring whichever answer is taken (CodAM, third round)"
    assert not broken({2: [("root", 0)], 1: [("advcl", 3), ("advcl", 2)], 3: [("conj", 1)]}), "must-not: one answer leads out"
    for text in ('{"X": 1, "X": 2}', '{"S1": {"7": {}, "7": {}}}'):
        try:
            json.loads(text, object_pairs_hook=once)
        except ValueError:
            continue
        raise AssertionError("must-find: a name given twice in a JSON file")
    for why, it, gold in (("a sentence the key lacks", [x], {}), ("a sentence the sample lacks", [x], {**K, "S999": K[x["id"]]}), ("one id twice", [x, {**x, "part": "other"}], K), ("a key that hangs a word on itself", [x], {x["id"]: {**K[x["id"]], 9: {"accept": [("advcl", 9)], "status": "agreed"}}})):
        assert unfit(it, gold), f"(4) must-find: {why}"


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


def files(where: str) -> list:
    return sorted(Path(where).glob("*.jsonl")) if Path(where).is_dir() else [Path(where)]


def answers(items: dict, where: str, need=None) -> tuple:
    """need: the sentences that must be there; None, all of the sample; "held", the ones it holds."""
    ans = [a for f in files(where) for a in rows(f)]
    return {a["id"]: a["clauses"] for a in ans if "clauses" in a}, wrong(items, ans, {a.get("id") for a in ans} if need == "held" else set(items) if need is None else need)


def twice(read: list) -> bool:
    """read: what was read from each input. A reader given twice would look like two who agree. The order of clauses or of a clause's answers
    does not make a copy another reader."""
    flat = [{i: sorted((c["head"], sorted(set(norm(c))), bool(c.get("unclear")), c.get("rule") or 0) for c in s) for i, s in X.items()} for X in read]
    return any(a and a == b for i, a in enumerate(flat) for b in flat[:i])


def proposals(c: dict) -> list:
    """The answers the third reader chooses among, before they are shuffled. For a clause only an audit reader marked, "no clause" is one of
    them, since neither main reader saw one there, even when both audit readers agree. Each answer stands once, so the page never tells that two
    gave it; "not sure" stays only where everyone who gave it was not sure."""
    each = defaultdict(list)
    for v, unsure in [(c["a"], c["unsure"][0]), (c["b"], c["unsure"][1]), ([], False)][:3 if c.get("audit") else 2]:
        each[tuple(v)].append(unsure)
    return [(list(v), all(u)) for v, u in each.items()]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    calibrate()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("draw", "sheet", "check", "agree", "merge", "key", "again", "score", "calibrate"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--out")
    ap.add_argument("--rev")
    ap.add_argument("--base")
    ap.add_argument("--audit", nargs="+", default=[])
    ap.add_argument("--revise")
    a = ap.parse_args()
    if a.do == "calibrate":
        print("parse_eval: calibration passes")
        return 0
    if a.do == "sheet":
        t = for_readers(SHEET.read_text(encoding="utf-8"))
        if leaks(t):
            sys.exit(f"the readers' copy still tells what the parse does: {leaks(t)}")
        Path(a.out).write_text(t, encoding="utf-8", newline="\n")
        print(f"{a.out}: no grounds. Entries grounded in the parse: {sorted(parse_grounded(SHEET.read_text(encoding='utf-8')))}")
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
    raw = rows(d / "sample.jsonl")
    items = {x["id"]: x for x in raw}
    assert len(items) == len(raw), "one id twice in the sample"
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
    if a.do == "agree":
        two = [answers(items, f, "held") for f in a.args[1:]]
        if len(two) != 2 or twice([x for x, _ in two]):
            sys.exit("agree compares two different readers")
        if any(w for _, w in two) or not set(two[0][0]) & set(two[1][0]):
            sys.exit(f"answers are not whole ({[len(w) for _, w in two]} faults), or no sentence is in both")
        print(json.dumps({"sentences": len(set(two[0][0]) & set(two[1][0])), "agreement": agreement(two[0][0], two[1][0])}, indent=1))
        return 0
    if a.do in ("merge", "key"):
        (A, wa), (B, wb) = answers(items, a.args[1]), answers(items, a.args[2])
        if wa or wb:
            sys.exit(f"answers are not whole: {len(wa)} and {len(wb)} faults; run check")
        auds = [answers(items, f, {i for i, x in items.items() if x["audit"]}) for f in a.audit]
        if len(auds) > 2 or twice([x for x, _ in auds]) or twice([A, B]):
            sys.exit("merge and key take two different main readers and at most two different audit readers")
        if any(w for _, w in auds):
            sys.exit(f"the audit answers are not whole: {[len(w) for _, w in auds]} faults; run check")
        done, open_ = merge(A, B, [x for x, _ in auds])
        if a.do == "merge":
            rng, page = random.Random(SEED), []
            for c in open_:
                said = proposals(c)
                rng.shuffle(said)
                say = lambda v: "no clause with this head" if not v[0] else ("not sure, but: " if v[1] else "") + " or ".join(f"{lab} to {to}" + (f" ({items[c['id']]['shown'][to - 1]})" if to else "") for lab, to in v[0])
                page.append(f"## {c['id']}:{c['head']}\n{' '.join(f'{n}.{w}' for n, w in enumerate(items[c['id']]['shown'], 1))}\nWord {c['head']} ({items[c['id']]['shown'][c['head'] - 1]}).\n" + "".join(f"  an answer: {say(v)}\n" for v in said))
            (d / "packet-third.txt").write_text("\n".join(page), encoding="utf-8", newline="\n")
            put(d / "agreement.json", agreement(A, B))
            print(json.dumps({"settled": sum(len(v) for v in done.values()), "for the third reader": len(open_), "marked only by an audit reader": sum(bool(c.get("audit")) for c in open_), "agreement": agreement(A, B)}, indent=1))
            return 0
        K, bad = key(items, done, open_, [r for f in sorted(Path(a.args[3]).glob("*.jsonl")) for r in rows(f)])
        if bad:
            sys.exit("\n".join(bad[:20]))
        if a.revise:
            K, bad = revise(items, K, rows(a.revise))
            if bad:
                sys.exit("\n".join(bad[:20]))
            print("revised under a later sheet:", dict(Counter("new" if v["revised_from"] is None else "changed" for s in K.values() for v in s.values() if "revised_from" in v)))
        out = Path(a.out or d / "reference.json")
        if a.revise and not a.out:
            print("checked only; nothing is written without --out")
        else:
            fresh(out, json.dumps(K, indent=1, ensure_ascii=False) + "\n")
        late = [v["status"] for s in K.values() for v in s.values() if v.get("audit_only")]
        print("marked only by an audit reader:", len(late), dict(Counter(late)))
        print(f"decided by entries {ADDED} to {ENTRIES}:", sum((v.get("decided_by") or 0) >= ADDED for s in K.values() for v in s.values()))
        print(dict(Counter(v["status"] for s in K.values() for v in s.values())), *([] if a.revise and not a.out else ["sha256", _load("lens_packet").digest(out.read_bytes())]))
        return 0
    K = {i: {int(h): {**v, **{f: [tuple(x) for x in v[f]] for f in ("accept", "first") if f in v}} for h, v in s.items()} for i, s in get(a.args[1]).items()}
    if a.do == "again":
        page, n = again(items, K)
        fresh(a.out, page)
        print(json.dumps(n))
        return 0
    out, per = score(list(items.values()), K, parse_at(a.args[2]), parse_grounded(SHEET.read_text(encoding="utf-8")))
    res = {"parse": a.args[2], "results": out}
    if a.base:
        old = score(list(items.values()), K, parse_at(a.base))[1]
        res["against"] = {"parse": a.base, **{p: compare([i for i, x in items.items() if x["pool"] == "base" and x["part"] == p], K, old, per) for p in ("working", "sealed")}}
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
