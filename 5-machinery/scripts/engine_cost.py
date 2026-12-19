#!/usr/bin/env python3
"""What the Book of Mormon line engine costs (atu-nlp-wiki admin/edu-test/criteria.md, version 2, point 4): rules; named
joins; word lists and their entries; hand corrections to the parse it reads; verses with a stored layout or an exception.

    py -3 -I -X utf8 engine_cost.py --repo <readers-bofm> --rev <commit> [--json FILE]
    py -3 -I -X utf8 engine_cost.py --calibrate

It reads the named commit through git and nothing else: no working copy, no engine run, and nothing is written to the
repository. It counts only code that can move a line. It starts from the functions the publish chain calls, follows
every name they use, and stops at self-tests and reports (STOP below). The trail is by name, so it can reach a function
that is never called: the counts of functions and lists are upper bounds. A rule written without a switch, a bar tag or
a list of its own is only visible in the function count.

What each number is:
  rules        switches that the edition ships on or that were made permanent (edition-flags.json: "flags" that are not
               off, plus "retired"); repairs the engine makes to the parse at load; publish steps that move lines after it
  named joins  bar tags: each is a named reason that forbids a break (provenance_tags.json, the tags found in the source)
  word lists   named collections of English words, unnamed ones written inside a function, words written as a pattern,
               and data files of words. Grammar labels, verse lists, switch names and empty logs are counted apart or
               left out. The sorting is this script's (kind()), not the engine's
  parse        words whose analysis differs between the base parse (the commit build_cache.py names) and the parse the
               engine reads, by field, and the same by the step that changed them; plus the overlays applied at load
  verses       stored layouts (pins, overrides, held lines, *-held files) and exceptions (verse lists in the code that
               protections.json classes as a protection, a release or a verdict, and files of readers' verdicts)
Stan's frozen gold is laid over the edition after the engine, so it is not a cost of the engine and is not counted."""
import argparse, ast, json, re, subprocess, sys
from collections import Counter

S = "5-machinery/scripts/"
V4 = "data/text-files/v4-editorial/"
V3 = "data/text-files/v3-adjudication/"
VK = re.compile(r"^([1-4]?[a-z][a-z-]* \d+:\d+)(?![\d:])")
BOOK = re.compile(r"^[1-4]?[a-z][a-z-]*$")
# functions that test, report or count; a name that only they use is not part of the engine's cost
STOP = re.compile(r"^_?(calib|test|anchor|reach|report|census|validate|main$|_main$|selftest|inventory|usage)|_(calib\w*|report|census|selftest)$")
UPOS = {"ADJ", "ADP", "ADV", "AUX", "CCONJ", "DET", "INTJ", "NOUN", "NUM", "PART", "PRON", "PROPN", "PUNCT", "SCONJ",
        "SYM", "VERB", "X"}
DEPREL = set("""acl advcl advmod amod appos aux case cc ccomp clf compound conj cop csubj dep det discourse dislocated
expl fixed flat goeswith iobj list mark nmod nsubj nummod obj obl orphan parataxis punct reparandum root vocative
xcomp""".split())
FEAT = re.compile(r"^[A-Z][A-Za-z]+=[\w,]+$")
# names of fields, folders and parts of the program that look like English words: a list made only of them is not a word list
PROGRAM = set("""aid audited bar base begin_line c case cases cat closed data deprel describes end first form freed head held hi id identifies input inside
joined k key kept kids kind layer left lemma line lines lo long matrix n name new old on oral out over pairs part parses past path paused
pos prev reason refused reg register review right rows rules second sent series singles score silent src start state step supplementive text text-files tok
toks upos v verb verdict verse w weighed what where why words""".split())
WORD = re.compile(r"^[A-Za-z][a-z']*(?:[ -][a-z']+)*$")


def is_label(x):
    return x in UPOS or x.split(":")[0] in DEPREL or bool(FEAT.match(x))


def verse_of(node):
    """the verse key a literal carries: 'book c:v…', or (book, (c, v), …)"""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        m = VK.match(node.value)
        return m.group(1) if m else None
    if isinstance(node, ast.Tuple) and len(node.elts) >= 2:
        b, cv = node.elts[0], node.elts[1]
        if (isinstance(b, ast.Constant) and isinstance(b.value, str) and BOOK.match(b.value) and isinstance(cv, ast.Tuple)
                and len(cv.elts) == 2 and all(isinstance(e, ast.Constant) and type(e.value) is int for e in cv.elts)):
            return f"{b.value} {cv.elts[0].value}:{cv.elts[1].value}"
    return None


def verses_in(node):
    return {k for k in (verse_of(n) for n in ast.walk(node)) if k}


def strings(node):
    """every string a collection holds (a path's parts are not in one), with "a b c".split() read as its words; docstrings and f-strings left out"""
    out, skip = [], set()
    for n in ast.walk(node):
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
            skip |= {id(x) for x in ast.walk(n)}
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "split" \
                and isinstance(n.func.value, ast.Constant) and isinstance(n.func.value.value, str):
            sep = n.args[0].value if n.args and isinstance(n.args[0], ast.Constant) else None
            out += [w.strip() for w in n.func.value.value.split(sep) if w.strip()]
            skip |= {id(x) for x in ast.walk(n)}
        elif isinstance(n, ast.Call) and "environ" in ast.dump(n.func):
            skip |= {id(x) for x in ast.walk(n)}
        elif isinstance(n, ast.JoinedStr):
            skip |= {id(x) for x in ast.walk(n)}
        elif id(n) not in skip and isinstance(n, ast.Constant) and isinstance(n.value, str):
            out.append(n.value)
    return out


def kind(node):
    """'verses', 'labels', 'words' or None for a literal collection, and its entries"""
    vs = verses_in(node)
    if vs:
        return "verses", vs
    ss = [x for x in strings(node) if x]
    if len(set(ss)) < 2:
        return None, set()
    if sum(map(is_label, ss)) * 2 >= len(ss):
        return "labels", set(ss)
    words = {x.lower() for x in ss if WORD.match(x) and not is_label(x)}
    if words <= PROGRAM:
        return None, set()
    if len(words) >= 2 and len(words) * 2 >= len(set(ss)):
        return "words", words
    return None, set()


def pattern_words(node):
    """the words in a regular expression's alternations; fewer than two is not a list"""
    out = []
    for n in ast.walk(node):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
                and n.func.value.id in ("re", "_re") and n.args:
            s = "".join(c.value for c in ast.walk(n.args[0]) if isinstance(c, ast.Constant) and isinstance(c.value, str))
            if "|" in s:
                ws = set(re.findall(r"(?<![\\a-z])[a-z][a-z']+", re.sub(r"\\[a-zA-Z]", " ", s)))
                if len(ws) >= 2:
                    out.append(ws)
    return out


COLL = (ast.Set, ast.List, ast.Tuple, ast.Dict)


def literals(fn):
    """the outermost literal collections inside a function"""
    out = []

    def walk(n):
        for c in ast.iter_child_nodes(n):
            if isinstance(c, COLL) and not (isinstance(c, ast.Tuple) and isinstance(c.ctx, ast.Store)):
                out.append(c)
            elif isinstance(c, ast.JoinedStr):
                continue
            elif isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "split":
                out.append(c)
            else:
                walk(c)
    walk(fn)
    return out


class Module:
    def __init__(self, name, src):
        self.name, self.tree = name, ast.parse(src)
        self.funcs, self.consts, self.imports = {}, {}, set()

        def top(body):
            for n in body:
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    self.funcs[n.name] = n
                elif isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None:
                    for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                        for x in ast.walk(t):
                            if isinstance(x, ast.Name):
                                self.consts.setdefault(x.id, []).append(n.value)
                elif isinstance(n, (ast.If, ast.Try, ast.With, ast.For)):
                    if isinstance(n, ast.If) and "__main__" in ast.dump(n.test):
                        continue
                    top(n.body)
                    top(getattr(n, "orelse", []))
        top(self.tree.body)
        for n in ast.walk(self.tree):
            if isinstance(n, ast.Import):
                self.imports |= {a.name.split(".")[-1] for a in n.names}
            elif isinstance(n, ast.ImportFrom) and n.module:
                self.imports.add(n.module.split(".")[-1])
                self.imports |= {a.name for a in n.names}


def used(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)} | \
           {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)}


def reach(mods, roots):
    """(functions, constants) the roots reach by name, as {(module, name)}; roots are (module, function) pairs"""
    byf, byc = {}, {}
    for m in mods.values():
        for f in m.funcs:
            byf.setdefault(f, []).append(m.name)
        for c in m.consts:
            byc.setdefault(c, []).append(m.name)
    funcs, consts, todo = set(), set(), list(roots)
    while todo:
        m, f = todo.pop()
        if (m, f) in funcs or m not in mods or f not in mods[m].funcs:
            continue
        funcs.add((m, f))
        names, pend = used(mods[m].funcs[f]), [m]
        stack = [(m, x) for x in names]
        while stack:
            at, x = stack.pop()
            near = lambda table: [k for k in table.get(x, []) if k == at] or \
                [k for k in table.get(x, []) if k in mods[at].imports or x in mods[at].imports]
            for k in near(byf):
                if not STOP.search(x):
                    todo.append((k, x))
            for k in near(byc):
                if (k, x) not in consts:
                    consts.add((k, x))
                    stack += [(k, y) for v in mods[k].consts[x] for y in used(v)]
    return funcs, consts


def word_lists(mods, funcs, consts):
    """{'named': {where: words}, 'inside': […], 'patterns': […]} and the grammar-label lists"""
    out = {"named": {}, "inside": [], "patterns": [], "labels": 0}
    for m, c in sorted(consts):
        ws = set()
        for v in mods[m].consts[c]:
            k, e = kind(v)
            if k == "words":
                ws |= e
            elif k == "labels":
                out["labels"] += 1
            out["patterns"] += [(f"{m}.{c}", p) for p in pattern_words(v)]
        if ws:
            out["named"][f"{m}.{c}"] = ws
    for m, f in sorted(funcs):
        fn = mods[m].funcs[f]
        for lit in literals(fn):
            k, e = kind(lit)
            if k == "words":
                out["inside"].append((f"{m}.{f}", e))
            elif k == "labels":
                out["labels"] += 1
        out["patterns"] += [(f"{m}.{f}", p) for p in pattern_words(fn)]
    return out


# ---- the parse ------------------------------------------------------------------------------------------------------
FIELDS = {1: "head", 2: "relation", 3: "word class", 4: "dictionary form"}


def parse_diff(base, live):
    """words whose analysis changed, by field. Heads are compared by the place of the head word in the verse, so a
    renumbering inside a verse is not a change; a verse whose words were replaced is counted apart"""
    c = Counter()
    for b in live:
        for cv, sents in live[b].items():
            old = [t for s in base.get(b, {}).get(cv, []) for t in s]
            new = [t for s in sents for t in s]
            if [t[5:8] for t in old] != [t[5:8] for t in new]:
                c["verses whose words changed"] += 1
                continue

            def rows(ss):
                for s in ss:
                    at = {t[0]: t[6] for t in s}
                    for t in s:
                        yield (None, at.get(t[1], -1), t[2], t[3], t[4])
            if [len(s) for s in base[b][cv]] != [len(s) for s in sents]:
                c["verses whose sentences changed"] += 1
            for o, n in zip(rows(base[b][cv]), rows(sents)):
                ch = [f for f in FIELDS if o[f] != n[f]]
                for f in ch:
                    c[FIELDS[f]] += 1
                if 1 in ch or 2 in ch:
                    c["words with a changed head or relation"] += 1
                if ch:
                    c["words changed in any way"] += 1
            c["words"] += len(new)
    return c


# ---- the repository ------------------------------------------------------------------------------------------------
class Rev:
    def __init__(self, repo, rev):
        self.repo = repo
        self.rev = self.git("rev-parse", "--verify", rev + "^{commit}").strip()
        self.files = set(self.git("ls-tree", "-r", "--name-only", self.rev, "5-machinery", "data/parses", "data/lexicon",
                                  V4, V3).splitlines())

    def git(self, *a):
        return subprocess.run(["git", "-C", self.repo, *a], capture_output=True, check=True).stdout.decode("utf-8")

    def text(self, path, rev=None):
        return self.git("show", f"{rev or self.rev}:{path}")

    def json(self, path, rev=None):
        return json.loads(self.text(path, rev)) if path in self.files else {}


def closure(r, names):
    mods, todo = {}, list(names)
    while todo:
        m = todo.pop()
        if m in mods or S + m + ".py" not in r.files:
            continue
        mods[m] = Module(m, r.text(S + m + ".py"))
        todo += sorted(mods[m].imports)
    return mods


def flat_verses(x):
    """every verse key in a JSON value, as a string or as a leading part of one"""
    if isinstance(x, str):
        m = VK.match(x)
        return {m.group(1)} if m else set()
    if isinstance(x, dict):
        return set().union(*[flat_verses(k) for k in x], *[flat_verses(v) for v in x.values() if isinstance(v, (dict, list))])
    if isinstance(x, list):
        return set().union(set(), *[flat_verses(v) for v in x])
    return set()


def measure(repo, rev):
    r = Rev(repo, rev)
    out = {"commit": r.rev}
    pub = r.text(S + "publish_edition.py")
    flags = r.json(S + "edition-flags.json")
    on = {k for k, v in flags["flags"].items() if str(v) not in ("0", "")}
    retired = set(flags.get("retired", []))
    steps = sorted(set(re.findall(r'_step\(oral, shipped, _retired, "(SEAM_\w+)", "5-machinery/scripts/(\w+)\.py"', pub)))
    live_steps = [f for k, f in steps if k in on | retired]
    if "5-machinery/scripts/w218.py" in pub and any(k.startswith("SEAM_W218") for k in on | retired):
        live_steps.append("w218")
    assert live_steps, "no publish step found: the chain's shape has changed, so the count would be wrong"
    mods = closure(r, ["seam_sim", "bofm_generate", "parse_repair", "publish_steps"] + live_steps)
    # the engine's own entry points: seam_sim.main is mostly self-tests, so the functions it calls are followed, not its text
    roots = [("seam_sim", x) for x in used(mods["seam_sim"].funcs["main"]) if x in mods["seam_sim"].funcs and not STOP.search(x)]
    roots += [("bofm_generate", x) for x in used(mods["bofm_generate"].funcs["main"])
              if x in mods["bofm_generate"].funcs and not STOP.search(x)]
    roots += [("bofm_generate", "parse_book"), ("parse_repair", "repair")]
    roots += [("publish_steps", x) for x in mods["publish_steps"].funcs if not STOP.search(x)]
    roots += [(m, x) for m in live_steps if m in mods for x in mods[m].funcs if not STOP.search(x)]
    funcs, consts = reach(mods, roots)
    assert ("parse_repair", "repair") in funcs and len(funcs) > 100, "the trail from the entry points broke"

    repairs = {n.func.id for n in ast.walk(mods["parse_repair"].funcs["repair"]) if isinstance(n, ast.Call)
               and isinstance(n.func, ast.Name) and n.func.id.startswith("_repair_")}
    lines = sum(mods[m].funcs[f].end_lineno - mods[m].funcs[f].lineno + 1 for m, f in funcs)
    out["rules"] = {"switches on or permanent": len(on | retired), "of them on by a switch": len(on - retired),
                    "made permanent": len(retired), "repairs to the parse at load": len(repairs),
                    "publish steps after the engine": len(live_steps),
                    "functions reached (upper bound)": len(funcs), "lines in those functions": lines}
    tags = r.json(S + "provenance_tags.json")["rows"]
    out["named joins"] = {"bar tags in the source": sum(1 for v in tags.values() if v.get("in_source", True)),
                          "different public IDs": len({v["id"] for v in tags.values() if v.get("in_source", True)})}

    wl = word_lists(mods, funcs, consts)
    noun = r.json("data/lexicon/participant-nouns.json")
    prep = r.json(S + "prep-list-membership.json")
    files = {"participant-nouns.json": len(noun.get("participant", {})) + len(noun.get("ambiguous", [])),
             "prep-list-membership.json": len(prep.get("off", []))}
    ent = lambda xs: sum(len(x) for x in xs)
    inside = [e for _, e in wl["inside"]]
    pats = [e for _, e in wl["patterns"]]
    out["word lists"] = {
        "named": [len(wl["named"]), ent(wl["named"].values())],
        "written inside a function": [len(inside), ent(inside)],
        "written as a pattern": [len(pats), ent(pats)],
        "data files": [len(files), sum(files.values())],
        "all": [len(wl["named"]) + len(inside) + len(pats) + len(files),
                ent(wl["named"].values()) + ent(inside) + ent(pats) + sum(files.values())],
        "different words in the code": len(set().union(*wl["named"].values(), *inside, *pats)),
        "grammar-label lists (not counted above)": wl["labels"]}

    books = sorted(f.split("/")[-1][:-5] for f in r.files if f.startswith("data/parses/v0-cache/"))
    base_rev = re.search(r'^BASE = "(\w+)"', r.text("5-machinery/parse/build_cache.py"), re.M).group(1)
    live = {b: r.json(f"data/parses/v0-cache/{b}.json") for b in books}
    base = {b: json.loads(r.text(f"data/parses/v0-cache/{b}.json", base_rev)) for b in books}
    d = parse_diff(base, live)
    assert d["words"], "the two parses share no verse"
    led = [json.loads(x) for x in r.text("5-machinery/parse/ledger.jsonl").splitlines() if x.strip()]
    by = Counter()
    for rec in led:
        by[rec["step"]] += len({(s[0], s[1]) for s in rec["set"]}) if "set" in rec else 0
    exc = r.json("data/parses/audit-exceptions.json")
    out["parse corrections"] = {
        "base parse": base_rev, **dict(d),
        "records in the ledger": len(led), "steps in the ledger": len({x["step"] for x in led}),
        "words set by the six largest steps": dict(by.most_common(6)),
        "applied again at load: the audit's words": sum(len(v) for b in r.json("data/parses/audited-tokens.json").values()
                                                        for v in b.values()),
        "applied at load: the second overlay": len(r.json(V3 + "a61-parse-overlay.json").get("corrections", [])),
        "applied at load: exceptions to the audit": len(exc.get("repair_may_change", [])) + len(exc.get("corrections", []))}

    prot = r.json(S + "protections.json").get("rows", {})
    stored = {"pins": set(r.json(V4 + "final-pins.json").get("pins", {})),
              "editorial overrides": flat_verses(list(r.json(V4 + "overrides.json"))),
              "held lines": set(r.json(S + "held-lines.json").get("verses", {})),
              "holds beside the switches": flat_verses(list(flags.get("holds", {}))),
              "held against drift": flat_verses(list(r.json(S + "drift-held.json").get("verses", {}))),
              "held by a step's own list": set()}
    for f in r.files:
        if f.startswith(S) and f.endswith("-held.txt"):
            stored["held by a step's own list"] |= {m.group(1) for m in (VK.match(x.strip()) for x in r.text(f).splitlines()) if m}
    code = {"protection": set(), "release": set(), "verdict literal": set()}
    for key, row in prot.items():
        m, n = key.split(".", 1)
        if row["class"] in code and m in mods and n in mods[m].consts:
            for v in mods[m].consts[n]:
                code[row["class"]] |= verses_in(v)
    sites = {}
    for f in (S + "resumptive-that.json", S + "confound-senses.json", "data/parses/did-chain.json",
              "data/parses/suffer-permission.json"):
        sites[f.split("/")[-1]] = flat_verses(r.json(f))
    for f in ("describe-identify.json", "participle-supplement.json"):
        sites[f] = flat_verses([c.get("ref") or c.get("id") or "" for c in r.json(V3 + f).get("cases", [])])
    assert all(sites.values()), f"a file of stored readings gave no verse: {[k for k, v in sites.items() if not v]}"
    U = lambda dd: set().union(set(), *dd.values())
    out["verses"] = {"stored layout": {k: len(v) for k, v in stored.items()} | {"any of these": len(U(stored))},
                     "exception in the code": {k: len(v) for k, v in code.items()} | {"any of these": len(U(code))},
                     "reading stored by verse": {k: len(v) for k, v in sites.items()} | {"any of these": len(U(sites))},
                     "stored layout or exception in the code": len(U(stored) | U(code)),
                     "all three": len(U(stored) | U(code) | U(sites))}
    return out, {"lists": wl, "funcs": funcs, "consts": consts}


def calibrate():
    src = '''
MOTION = {"go", "come", "depart"}
ROLES = ("nsubj", "obj", "obl", "acl:relcl")
LOG = set()
HELD = {("alma", (2, 17)), "ether 1:2"}
UNUSED = {"alpha", "beta"}
SPLIT = set("and or nor".split())
CODES = {"M88": 3, "X-9": 2}
PAT = re.compile(r"\\b(unto|until)\\s+(?:the|a)\\b")
OUT = REPO / "data" / "files"
ROWS = ("lines", "reason")
SWITCH = os.environ.get("SEAM_A", "one,two")
def rule(t):
    if t in ("save", "except") and t not in SPLIT:
        return helper(t)
def helper(t):
    """prose | with, words"""
    return t in MOTION or PAT.match(t) or t.deprel in ROLES or t in HELD or LOG or OUT or ROWS
def calibrate_rule():
    return UNUSED, only_here()
def only_here():
    return {"gamma", "delta"}
'''
    m = {"e": Module("e", src)}
    f, c = reach(m, [("e", "rule")])
    assert f == {("e", "rule"), ("e", "helper")}, f
    w = word_lists(m, f, c)
    assert w["named"] == {"e.MOTION": {"go", "come", "depart"}, "e.SPLIT": {"and", "or", "nor"}}, w["named"]
    assert [x[1] for x in w["inside"]] == [{"save", "except"}], w["inside"]      # must find
    assert [x[1] for x in w["patterns"]] == [{"unto", "until", "the"}], w["patterns"]
    assert w["labels"] == 1
    assert not any("UNUSED" in k or "LOG" in k or "CODES" in k or "OUT" in k or "ROWS" in k or "SWITCH" in k for k in w["named"])   # must not
    assert verses_in(m["e"].consts["HELD"][0]) == {"alma 2:17", "ether 1:2"}
    f2, _ = reach(m, [("e", "only_here")])
    assert [x[1] for x in word_lists(m, f2, set())["inside"]] == [{"gamma", "delta"}]      # found once it is an entry point

    tok = lambda i, h, r, form, a: [i, h, r, "NOUN", form, form, a, a + len(form)]
    old = {"b": {"1:1": [[tok(1, 2, "obj", "a", 0), tok(2, 0, "root", "bb", 2)], [tok(1, 0, "root", "c", 5)]],
                 "1:2": [[tok(1, 0, "root", "x", 0)]]}}
    same = json.loads(json.dumps(old))
    assert parse_diff(old, same)["words changed in any way"] == 0
    new = json.loads(json.dumps(old))
    new["b"]["1:1"][0][0][2] = "nsubj"
    d = parse_diff(old, new)
    assert (d["relation"], d["head"], d["words changed in any way"], d["words"]) == (1, 0, 1, 4), d
    joined = {"b": {"1:1": [[tok(1, 2, "obj", "a", 0), tok(2, 0, "root", "bb", 2), tok(3, 0, "root", "c", 5)]],
                    "1:2": [[tok(1, 0, "root", "y", 0)]]}}
    d = parse_diff(old, joined)      # joined sentences, no word re-analyzed; and a verse whose word is another
    assert (d["verses whose sentences changed"], d["words changed in any way"], d["verses whose words changed"]) == (1, 0, 1), d
    assert flat_verses({"alma 3:4#2": 1, "note": ["1nephi 1:1 silent", "no verse"]}) == {"alma 3:4", "1nephi 1:1"}


def show(x, pad=""):
    for k, v in x.items():
        if isinstance(v, dict):
            print(f"{pad}{k}")
            show(v, pad + "    ")
        else:
            print(f"{pad}{k}: " + (f"{v[0]:,} lists, {v[1]:,} entries" if isinstance(v, list)
                                   else f"{v:,}" if isinstance(v, int) else str(v)))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo"), p.add_argument("--rev"), p.add_argument("--json")
    p.add_argument("--lists", action="store_true", help="also print every word list, to check the sorting by eye")
    p.add_argument("--calibrate", action="store_true")
    a = p.parse_args()
    calibrate()
    if a.calibrate:
        print("self-tests pass")
        sys.exit(0)
    if not (a.repo and a.rev):
        p.error("--repo and --rev are both needed")
    res, detail = measure(a.repo, a.rev)
    show(res)
    if a.lists:
        for k, v in sorted(detail["lists"]["named"].items()):
            print("NAMED", k, sorted(v)[:12])
        for k, v in detail["lists"]["inside"] + detail["lists"]["patterns"]:
            print("OTHER", k, sorted(v)[:12])
    if a.json:
        with open(a.json, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(res, indent=2, ensure_ascii=False) + "\n")
