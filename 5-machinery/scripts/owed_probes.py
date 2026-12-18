"""Data-driven artifact probes for the owed register (5-machinery/owed-probes.json: class id -> spec).

A probe answers one question from the committed artifacts: is this row's remaining work visible on disk? Kinds:
  released   verses            none of them is held, pinned or overridden any more. It says nothing about a verse never held: pair it with a line test
  joined     verse, a, b       in v5-pregold, the words a and b stand on one line
  broken     verse, a, b       in v5-pregold, a line ends with a and the next starts with b
  live       switch            the switch is on in the edition flags, or retired to a constant
  live_re    pattern           a switch whose name matches is live (for work not yet built under a known name)
  edge       verse, form, [head], [deprel], [upos], [not]   the parse has that token with that head form / label / word class
  no_token   field, value      no parse token anywhere has this lemma or upos
  to_pass    part              w351's two jobs over the that-clauses of "it came to pass": "head" (none is ccomp of "came"), "label" (none has another label)
  code       file, pattern, [absent]   the committed code (comments and strings' prose removed) matches, or no longer matches
  file       repo, pattern     a committed file's path matches
  text       repo, pattern, [path]     a committed text file holds the pattern
  ruled      id                a decision log has a row for this ruling
  holds_max  n                 at most n verses are held anywhere
  proofread  file              every 1830 difference classify_1830.py marks for proofreading has a verdict row in this file
                               (columns: book, verse, op, 2020, 1830, verdict; verdict ok / misread / source-error, plus a page)
  all        of                every sub-spec is done
  none       reason            no artifact can show it; the reason says who closes it, and on what
Rules the probes keep:
  - a missing input reads INPUT INCOMPLETE and is never "done";
  - the register is public, so a spec may not name a verse in a frozen or test gold chapter. The loader refuses one.
Calibrated in-script: each kind has a must-find and a must-not on synthetic input (calibrate()).
"""
import io
import json
import re
import subprocess
import tokenize
from collections import Counter
from functools import lru_cache
from pathlib import Path
import os

# Git exports GIT_INDEX_FILE, GIT_DIR and the like to a hook's children, and they outrank "git -C": a calibration repo would then
# write into the commit being made (CodAM, 2026-12-18). Every repo here is named explicitly, so drop them.
for _k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
    os.environ.pop(_k, None)

HUB = Path(__file__).resolve().parents[2]
BOFM = HUB.parent / "readers-bofm"
WIKI = HUB.parent.parent / "work" / "atu-nlp-wiki"
SPECS = HUB / "5-machinery" / "owed-probes.json"
REPOS = {"bofm": BOFM, "hub": HUB, "wiki": WIKI}
SCRIPTS = "5-machinery/scripts/"
# Frozen chapters and unscored test chapters (gold-study record, 2026-12-18). A spec may not name their verses.
GOLD = {"1nephi": set(range(1, 12)), "ether": {1}, "mosiah": {2, 3, 4, 5, 6}, "omni": {1}, "words-of-mormon": {1}}
KINDS = {"released", "joined", "broken", "live", "live_re", "edge", "no_token", "to_pass", "code", "file", "text", "ruled", "holds_max", "proofread", "all", "none"}
BOOKS = 15
HOLD_LINE = re.compile(r"^(?:own-line:\s*)?([1-4]?[a-z-]+ \d+:\d+)\b")


def gap(what: str):
    return False, "INPUT INCOMPLETE: " + what


# ---- committed artifacts (HEAD, never the working tree) ----

def _git(repo: Path, *args) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    return r.stdout if r.returncode == 0 else ""


@lru_cache(None)
def head(repo: str, rel: str) -> str:
    return _git(REPOS[repo], "show", f"HEAD:{rel}").replace("\r\n", "\n")


@lru_cache(None)
def tree(repo: str) -> tuple:
    return tuple(_git(REPOS[repo], "ls-tree", "-r", "--name-only", "HEAD").splitlines())


@lru_cache(None)
def holds() -> dict:
    """verse -> the places that hold or pin it. {} only when nothing could be read."""
    out = {}
    for f in tree("bofm"):
        if f.startswith(SCRIPTS) and f.endswith("-held.txt") and f.count("/") == 2:
            for line in head("bofm", f).splitlines():
                m = HOLD_LINE.match(line.strip())
                if m:
                    out.setdefault(m.group(1), set()).add(f.rsplit("/", 1)[1])
                elif line.strip() and not line.strip().startswith("#"):
                    raise ValueError(f"{f}: a hold line this reader cannot parse")
    for rel, key, name in ((SCRIPTS + "held-lines.json", "verses", "held-lines"), (SCRIPTS + "edition-flags.json", "holds", "edition-flags holds"),
                           (SCRIPTS + "drift-held.json", "verses", "drift-held"),
                           ("data/text-files/v4-editorial/final-pins.json", "pins", "pin"),
                           (SCRIPTS + "stan-overrides.json", "verses", "stan-override"), ("data/text-files/v4-editorial/overrides.json", "", "override")):
        src = head("bofm", rel)
        if not src:
            return {}
        d = json.loads(src)
        for v in (k for k in (d[key] if key else d) if re.fullmatch(r"[1-4]?[a-z-]+ \d+:\d+", k)):
            out.setdefault(v, set()).add(name)
    return out


@lru_cache(None)
def lines() -> dict:
    """verse -> its v5-pregold lines, words only."""
    out = {}
    files = [f for f in tree("bofm") if re.fullmatch(r"data/text-files/v5-pregold/[^/]+-v5\.txt", f)]
    for f in files:
        book = re.sub(r"^\d+-|-2020.*$", "", f.rsplit("/", 1)[1]).replace("words_of_mormon", "words-of-mormon").replace("_", "")
        cur = None
        for line in head("bofm", f).splitlines():
            s = line.strip()
            if re.fullmatch(r"\d+:\d+", s):
                cur = f"{book} {s}"
                out[cur] = []
            elif s and cur:
                out[cur].append(" ".join(norm(s)))
    return out if len(files) == BOOKS else {}


@lru_cache(None)
def parse(book: str) -> dict:
    src = head("bofm", f"data/parses/v0-cache/{book}.json")
    return json.loads(src) if src else {}


@lru_cache(None)
def live_switches() -> frozenset:
    d = json.loads(head("bofm", SCRIPTS + "edition-flags.json") or "{}")
    return frozenset([k for k, v in d.get("flags", {}).items() if str(v) not in ("0", "")] + list(d.get("retired", [])))


@lru_cache(None)
def rulings() -> frozenset:
    out = set()
    for repo, rel in (("wiki", "wiki-decision-log.md"), ("bofm", "bofm-decision-log.md"), ("hub", "method-decision-log.md")):
        src = head(repo, rel)
        if not src:
            return frozenset()
        out |= set(re.findall(r"(?m)^\| \*\*([amw]\d+)\*\* \|", src))
    return frozenset(out)


# ---- pure tests (calibrated on synthetic input) ----

def norm(s: str) -> list:
    return re.findall(r"[a-z]+(?:'[a-z]+)?", s.replace("\u2019", "'").lower())


def seam(vlines: list, a: str, b: str) -> str:
    """'joined', 'broken', 'ambiguous' (the words stand there more than once, laid out differently) or '' (not in the verse)."""
    a, b = " ".join(norm(a)), " ".join(norm(b))
    got = {"broken" if "|" in m else "joined" for m in re.findall(rf"(?=\b{re.escape(a)}( \| | ){re.escape(b)}\b)", " | ".join(vlines))}
    return "ambiguous" if len(got) > 1 else next(iter(got), "")


def edge_hit(sents: list, sp: dict) -> tuple:
    """(tokens with that form, how many have the wanted head / deprel / upos). Rows: id, head, deprel, upos, lemma, form."""
    seen = ok = 0
    for s in sents:
        forms = {t[0]: t[5].lower() for t in s}
        for t in s:
            if t[5].lower() == sp["form"].lower():
                seen += 1
                ok += (("head" not in sp or forms.get(t[1], "root") == sp["head"].lower()) and ("deprel" not in sp or t[2] == sp["deprel"])
                       and ("upos" not in sp or t[3] == sp["upos"]))
    return seen, ok


def to_pass(sents: list) -> tuple:
    """(that-marked clauses governed by "came to pass", those ccomp of "came", those with another label). w351 wants ccomp of "pass"."""
    n = head = label = 0
    for s in sents:
        marked = {t[1] for t in s if t[5].lower() == "that" and t[2] == "mark"}
        for a, b, c in zip(s, s[1:], s[2:]):
            if a[5].lower() in ("came", "come", "comes", "cometh") and (b[5].lower(), c[5].lower()) == ("to", "pass"):
                got = [t for t in s if t[0] > c[0] and t[1] in (a[0], c[0]) and t[0] in marked]
                n += len(got)
                head += sum((t[1], t[2]) == (a[0], "ccomp") for t in got)
                label += sum(t[2] != "ccomp" for t in got)
    return n, head, label


VERDICTS = {"ok", "misread", "source-error"}


def unread(classified: str, read: str) -> tuple:
    """(differences to proofread, how many have no verdict). Counted with repeats: one verdict row answers one difference."""
    todo = Counter(tuple(c[:5]) for c in (x.split("\t") for x in classified.splitlines()[1:]) if len(c) >= 6 and c[5] in ("near-word", "residue"))
    got = Counter(tuple(c[:5]) for c in (x.split("\t") for x in read.splitlines()[1:]) if len(c) >= 6 and c[5] in VERDICTS)
    return sum(todo.values()), sum((todo - got).values())


def code_only(src: str) -> str:
    """The source without comments and without strings that stand alone as statements (docstrings)."""
    out, prev, line = [], None, 1
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type == tokenize.COMMENT or (t.type == tokenize.STRING and prev in (None, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.NL)):
            prev = t.type if t.type != tokenize.COMMENT else prev
            continue
        out.append("\n" if t.type in (tokenize.NEWLINE, tokenize.NL) else t.string + " ")
        prev = t.type
    return "".join(out)


# ---- running a spec ----

def refs(spec: dict) -> list:
    out = list(spec.get("verses", [])) + ([spec["verse"]] if "verse" in spec else [])
    return out + [r for s in spec.get("of", []) for r in refs(s)]


def refuse(cid: str, spec: dict) -> str:
    """Why a spec may not be loaded, or ''."""
    if spec.get("kind") not in KINDS:
        return f"{cid}: unknown probe kind {spec.get('kind')!r}"
    if spec["kind"] == "none" and len(spec.get("reason", "")) < 20:
        return f"{cid}: 'none' needs a reason that says what closes the row"
    if spec["kind"] == "all" and not spec.get("of") or spec["kind"] == "released" and not spec.get("verses"):
        return f"{cid}: an empty '{spec['kind']}' would read as done"
    for r in refs(spec):
        m = re.fullmatch(r"([1-4]?[a-z-]+) (\d+):\d+", r)
        if not m:
            return f"{cid}: bad verse key"
        if int(m.group(2)) in GOLD.get(m.group(1), ()):
            return f"{cid}: names a verse in a frozen or test gold chapter"
    return next((w for s in spec.get("of", []) for w in [refuse(cid, s)] if w), "")


def run(sp: dict) -> tuple:
    k = sp["kind"]
    if k == "none":
        return False, "no artifact probe: " + sp["reason"]
    if k == "all":
        got = [run(s) for s in sp["of"]]
        return all(d for d, _ in got), "; ".join(e for _, e in got)
    if k in ("released", "holds_max"):
        h = holds()
        if not h or len(h) < 1 or not lines():
            return gap("hold files or v5-pregold not readable at readers-bofm HEAD")
        if k == "holds_max":
            return len(h) <= sp["n"], f"verses held or pinned anywhere: {len(h)} (target {sp['n']})"
        lost = [v for v in sp["verses"] if v not in lines()]
        if lost:
            return gap(f"no such verse: {', '.join(lost)}")
        still = [v for v in sp["verses"] if v in h]
        return not still, f"still held or pinned: {', '.join(still) or 'none'} (of {len(sp['verses'])})"
    if k in ("joined", "broken"):
        got = seam(lines().get(sp["verse"], []), sp["a"], sp["b"])
        if got == "ambiguous":
            return False, f"AMBIGUOUS: '{sp['a']} | {sp['b']}' stands more than once in {sp['verse']}, laid out differently"
        if not got:
            return gap(f"the words are not in v5-pregold {sp['verse']}")
        return got == k, f"{sp['verse']} '{sp['a']} | {sp['b']}' is {got}, wanted {k}"
    if k == "live":
        if not live_switches():
            return gap("edition flags not readable")
        return sp["switch"] in live_switches(), f"{sp['switch']} {'is' if sp['switch'] in live_switches() else 'is not'} live"
    if k == "live_re":
        if not live_switches():
            return gap("edition flags not readable")
        hit = sorted(s for s in live_switches() if re.fullmatch(sp["pattern"], s))
        return bool(hit), f"live switches matching {sp['pattern']}: {', '.join(hit) or 'none'}"
    if k == "edge":
        book, cv = sp["verse"].rsplit(" ", 1)
        seen, ok = edge_hit(parse(book).get(cv, []), sp)
        if not seen:
            return gap(f"'{sp['form']}' is not in the parse of {sp['verse']}")
        if 0 < ok < seen and not sp.get("not"):
            return False, f"AMBIGUOUS: {ok} of {seen} tokens '{sp['form']}' in {sp['verse']} fit; the spec must say which"
        ok = ok > 0
        want = " ".join(f"{x}={sp[x]}" for x in ("head", "deprel", "upos") if x in sp)
        neg = bool(sp.get("not"))
        return ok != neg, f"{sp['verse']} '{sp['form']}' {'has' if ok else 'lacks'} {want}{' (must lack it)' if neg else ''}"
    if k == "no_token":
        books = [f for f in tree("bofm") if re.fullmatch(r"data/parses/v0-cache/[^/]+\.json", f)]
        if len(books) != BOOKS:
            return gap(f"{len(books)} of {BOOKS} parse files")
        col = {"upos": 3, "lemma": 4}[sp["field"]]
        empty = [f for f in books if not any(t for ss in parse(f.rsplit("/", 1)[1][:-5]).values() for s in ss for t in s)]
        if empty:
            return gap(f"{len(empty)} parse files hold no token")
        n = sum(1 for f in books for ss in parse(f.rsplit("/", 1)[1][:-5]).values() for s in ss for t in s if str(t[col]) == sp["value"])
        return n == 0, f"parse tokens with {sp['field']} {sp['value']}: {n}"
    if k == "to_pass":
        books = [f for f in tree("bofm") if re.fullmatch(r"data/parses/v0-cache/[^/]+\.json", f)]
        got = [to_pass([s for ss in parse(f.rsplit("/", 1)[1][:-5]).values() for s in ss]) for f in books]
        n, off = sum(g[0] for g in got), sum(g[1 if sp["part"] == "head" else 2] for g in got)
        if len(books) != BOOKS or not n:
            return gap(f"{len(books)} of {BOOKS} parse files, {n} clauses")
        return off == 0, f"came-to-pass that-clauses {'that are ccomp of came' if sp['part'] == 'head' else 'with a label other than ccomp'}: {off} of {n}"
    if k == "code":
        src = head("bofm", sp["file"])
        if not src:
            return gap(f"{sp['file']} not at HEAD")
        hit = bool(re.search(sp["pattern"], code_only(src)))
        return hit != bool(sp.get("absent")), f"{sp['file'].rsplit('/', 1)[1]} code {'matches' if hit else 'does not match'} /{sp['pattern']}/{' (must not)' if sp.get('absent') else ''}"
    if k == "file":
        if not tree(sp["repo"]):
            return gap(f"{sp['repo']} tree not readable")
        hit = [f for f in tree(sp["repo"]) if re.search(sp["pattern"], f)]
        return bool(hit), f"committed files matching {sp['pattern']} in {sp['repo']}: {', '.join(hit[:3]) or 'none'}"
    if k == "text":
        if not tree(sp["repo"]):
            return gap(f"{sp['repo']} tree not readable")
        hit = _git(REPOS[sp["repo"]], "grep", "-l", "-E", sp["pattern"], "HEAD", "--", sp.get("path", ".")).split()
        return bool(hit), f"'{sp['pattern']}' found in {len(hit)} committed files under {sp.get('path', '.')}"
    if k == "proofread":
        n, left = unread(head("hub", "2-evidence/align-1830/classified.tsv"), head("hub", sp["file"]))
        return (left == 0, f"1830 differences read against the page images: {n - left} of {n}") if n else gap("classified.tsv not readable")
    if k == "ruled":
        if not rulings():
            return gap("a decision log is not readable")
        return sp["id"] in rulings(), f"{sp['id']} is {'ruled' if sp['id'] in rulings() else 'not ruled yet'}"
    raise AssertionError(k)


def state(done: bool, evidence: str) -> str:
    """One vocabulary for every kind (CodAM, 2026-12-18). Only 'satisfied' is done; the other four keep the row open, for different reasons."""
    if done:
        return "satisfied"
    return ("manual" if evidence.startswith("no artifact probe") else "ambiguous" if "AMBIGUOUS" in evidence
            else "incomplete" if "INPUT INCOMPLETE" in evidence or evidence.startswith("probe failed") else "unsatisfied")


def load() -> dict:
    specs = {k: v for k, v in json.loads(SPECS.read_text(encoding="utf-8")).items() if k != "about"}
    bad = [w for w in (refuse(k, v) for k, v in specs.items()) if w]
    assert not bad, "owed-probes.json refused: " + "; ".join(bad)
    return specs


def calibrate() -> None:
    v = ["now he went unto them", "and spake"]
    assert seam(v, "unto them", "and spake") == "broken" and seam(v, "he went", "unto them") == "joined" and seam(v, "he went", "and") == "", "seam"
    assert seam(["go up", "and up and", "go up and"], "up", "and") == "ambiguous", "must-find: one phrase, laid out two ways"
    assert seam(["go go", "go"], "go", "go") == "ambiguous", "must-find: overlapping matches (CodAM, 2026-12-18)"
    assert refuse("ZZ", {"kind": "all", "of": []}) and refuse("ZZ", {"kind": "released", "verses": []}), "must refuse an empty spec"
    assert [state(*x) for x in ((True, ""), (False, "x"), (False, "INPUT INCOMPLETE: x"), (False, "AMBIGUOUS: x"), (False, "no artifact probe: x"))] == [
        "satisfied", "unsatisfied", "incomplete", "ambiguous", "manual"], "states"
    s = [[[1, 2, "nsubj", "PRON", "he", "He"], [2, 0, "root", "VERB", "go", "went"], [3, 2, "obl", "NOUN", "land", "land"]]]
    assert edge_hit(s, {"form": "land", "head": "went", "deprel": "obl"}) == (1, 1), "must-find edge"
    assert edge_hit(s, {"form": "land", "head": "he"}) == (1, 0) and edge_hit(s, {"form": "sea"}) == (0, 0), "must-not edge"
    ctp = [[1, 2, "expl", "PRON", "it", "it"], [2, 0, "root", "VERB", "come", "came"], [3, 4, "mark", "PART", "to", "to"], [4, 2, "xcomp", "VERB", "pass", "pass"],
           [5, 7, "mark", "SCONJ", "that", "that"], [6, 7, "nsubj", "PRON", "he", "he"], [7, 4, "ccomp", "VERB", "go", "went"]]
    assert to_pass([ctp]) == (1, 0, 0) and to_pass([ctp[:6] + [[7, 2, "ccomp", "VERB", "go", "went"]]]) == (1, 1, 0), "to_pass head"
    assert to_pass([ctp[:6] + [[7, 4, "advcl", "VERB", "go", "went"]]]) == (1, 0, 1) and to_pass([ctp[:4]]) == (0, 0, 0), "to_pass label"
    src = '"""doc FOO"""\nx = 1  # FOO\ny = "BAR"\ndef f():\n    """FOO"""\n    return y\n'
    assert "FOO" not in code_only(src) and "BAR" in code_only(src) and re.search(r"x = 1", code_only(src)), f"code_only: {code_only(src)!r}"
    for line, want in (("own-line: alma 62:28  # x", "alma 62:28"), ("1nephi 18:4  # y", "1nephi 18:4"), ("words-of-mormon 1:3", "words-of-mormon 1:3")):
        assert HOLD_LINE.match(line).group(1) == want, line
    assert HOLD_LINE.match("# alma 1:1") is None, "must-not: a comment is a hold"
    assert "frozen" in refuse("ZZ", {"kind": "all", "of": [{"kind": "released", "verses": ["ether 1:1"]}]}), "must refuse a gold verse, nested"
    assert refuse("ZZ", {"kind": "none", "reason": "later"}) and refuse("ZZ", {"kind": "zz"}), "must refuse a vague 'none' and an unknown kind"
    assert refuse("ZZ", {"kind": "released", "verses": ["alma 1:1"]}) == "", "must-not refuse an ordinary verse"
    cl = "h\nA\t1:1\treplace\tx\ty\tresidue\nA\t1:1\treplace\tx\ty\tresidue\nA\t1:2\treplace\tx\ty\tspelling\n"
    one = "h\nA\t1:1\treplace\tx\ty\tok\n"
    assert unread(cl, "") == (2, 2) and unread(cl, one) == (2, 1) and unread(cl, one + "A\t1:1\treplace\tx\ty\tok\n") == (2, 0), "proofread count"
    assert unread(cl, one.replace("ok", "")) == (2, 2), "must-not: a row with no verdict is read"
    # on the real artifacts (no anchor on one held verse: holds are meant to be released, so such an anchor goes stale)
    places = {x for v in holds().values() for x in v}
    assert {"pin", "held-lines", "edition-flags holds", "drift-held", "override", "stan-override", "switch-gate-held.txt"} <= places, f"hold sources read: {sorted(places)}"
    assert set(holds()) <= set(lines()), "must-not: a held key that is no verse of the text"
    assert "SEAM_W130" in live_switches() and "SEAM_ZZ" not in live_switches(), "live switches"
    assert {"w286", "m215", "a105"} <= rulings() and "w999" not in rulings(), "rulings"
    assert len(lines()) == 6604, f"v5-pregold verses read: {len(lines())}"


if __name__ == "__main__":
    calibrate()
    for cid, spec in load().items():
        done, ev = run(spec)
        print("DONE " if done else "owed ", cid, "|", ev[:230])
