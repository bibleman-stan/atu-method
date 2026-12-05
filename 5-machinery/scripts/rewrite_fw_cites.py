"""Rewrite live `l.NN` cites of 1-method/framework.md to the stable rule IDs (consolidation plan v2,
step 4; framework_ids.py made the IDs and the map).

A cite names a line of framework.md *as it stood when the cite was written*. The pinned map
(2-evidence/framework-line-map.json) is only right for cites written against the pinned text, so
each cite is dated twice:
  - birth: the oldest commit that added the cite's text to its file (git pickaxe, -S);
  - blame: the commit that last touched the citing line.
For each date, framework.md as of that moment is aligned to the pinned version line by line
(difflib); the cited line is carried across and looked up in the map. A cite is rewritten only when
both dates give the same ID and the cited line survived to the pin unchanged or nearly so
(ratio >= 0.8). Everything else is listed for a human read, never guessed.

  --calibrate                       known answers (also run first by every other mode)
  --propose REPO FILE...            print a TSV of every cite: decision, ID, dates, reason
  --apply   REPO FILE...            rewrite the confident ones in place; print what was left

A bare `l.NN` counts as a framework cite only when the file is one where bare cites mean the
framework (FRAMEWORK_CONTEXT_FILES) or the line names the framework; a cite right after another
file's name (`seam_sim.py l.2163`) is never touched.
"""
import bisect
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HUB = Path(__file__).resolve().parents[2]
FWPATH = "1-method/framework.md"
MAP = json.loads((HUB / "2-evidence" / "framework-line-map.json").read_text(encoding="utf-8"))
PIN = MAP["pin"]
GOV = {int(k): v for k, v in MAP["lines"].items()}
TAG = re.compile(r"\{FW-[A-Z0-9]+(?:-[A-Z0-9]+)*\} ")
CITE = re.compile(r"(?P<pre>framework(?:\.md)?\s*)?(?:(?<=framework )|(?<=framework\.md )|(?<![\w./-]))"
                  r"l\.\s?(?P<a>\d{2,3})(?:\s?[-–]\s?(?:l\.)?(?P<b>\d{2,3}))?(?!\d)")
OTHER_FILE = re.compile(r"[\w-]+\.(?:py|json|tsv|txt|md)\b|seam_sim|seam\.md|wiki|matrix|canon\b|validator|Open-Work")
FRAMEWORK_CONTEXT_FILES = ("2-evidence/bofm-cleared-switches.json", "5-machinery/rulings-execution.json",
                           "Pending-Decisions.md", "CLAUDE.md")


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout


# ---- framework versions and their alignment to the pin ---------------------------------------
_HIST = None


def history():
    """[(unix time, sha)] of framework.md commits, oldest first."""
    global _HIST
    if _HIST is None:
        rows = git(HUB, "log", "--format=%ct %H", "--", FWPATH).split()
        _HIST = sorted((int(rows[i]), rows[i + 1]) for i in range(0, len(rows), 2))
    return _HIST


def version_at(t):
    h = history()
    i = bisect.bisect_right([x[0] for x in h], t) - 1
    return h[i][1] if i >= 0 else None


_ALIGN = {}


def pin_lines():
    return git(HUB, "show", f"{PIN}:{FWPATH}").split("\n")


def align(sha):
    """old line number at sha -> (pin line number, similarity) for lines carried to the pin."""
    if sha in _ALIGN:
        return _ALIGN[sha]
    old = [TAG.sub("", x) for x in git(HUB, "show", f"{sha}:{FWPATH}").split("\n")]
    new = pin_lines()
    out = {}
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                out[i1 + k + 1] = (j1 + k + 1, 1.0)
        elif op == "replace":
            for i in range(i1, i2):
                best = max(((difflib.SequenceMatcher(None, old[i], new[j]).ratio(), j) for j in range(j1, j2)),
                           default=(0, None))
                if best[1] is not None:
                    out[i + 1] = (best[1] + 1, best[0])
    _ALIGN[sha] = out
    return out


def resolve(n, t):
    """Cited line n of framework.md as of time t -> (ID or None, reason)."""
    sha = version_at(t)
    if sha is None:
        return None, "cite predates framework.md"
    pl, sim = align(sha).get(n, (None, 0))
    if pl is None:
        return None, f"l.{n}@{sha[:7]} deleted before the pin"
    if sim < 0.8:
        return None, f"l.{n}@{sha[:7]} rewritten before the pin (sim {sim:.2f})"
    rid = GOV.get(pl)
    if rid is None:
        return None, f"l.{n}@{sha[:7]} -> pin l.{pl}: no rule (prose or outside §2-§2.2)"
    return rid, f"l.{n}@{sha[:7]} -> pin l.{pl}"


STOP = set("""that this with which their there these those from into than then when where while what
whose only also does each line lines break breaks rule rules framework join joins joined split seam
seams here before after under over between other same must never always keep keeps kept held hold
holds ruled ruling rulings readers bofm atu method wiki stan verse verses until test case cases""".split())
_RULE_WORDS = {}


def words(text):
    return {w for w in re.findall(r"[a-z][a-z-]{3,}", text.lower()) if w not in STOP}


def rule_words(rid):
    """Content words of every pin line the ID governs."""
    if rid not in _RULE_WORDS:
        pl = pin_lines()
        _RULE_WORDS[rid] = words(" ".join(pl[n - 1] for n, g in GOV.items() if g == rid))
    return _RULE_WORDS[rid]


_DF = None


def rare(word):
    """A word that names few rules (in at most 6 rule IDs' text): 'clause' or 'frame' match half
    the framework and prove nothing; 'floor', 'apposition', 'distributive' pick a rule out."""
    global _DF
    if _DF is None:
        _DF = {}
        for rid in set(GOV.values()):
            for w in rule_words(rid):
                _DF[w] = _DF.get(w, 0) + 1
    return _DF.get(word, 0) <= 6


def content_ok(rid, context):
    shared = {w for w in words(context) & rule_words(rid) if rare(w)}
    return bool(shared), sorted(shared)[:4]


def candidates(n, t, self_cite=False):
    """IDs line n resolves to as the cite's writer could have seen it: framework.md just before the
    commit that wrote the cite, and as that commit left it. A self-cite reads the file before its own
    edit (calibrated on the framework's own cites), so only the first counts."""
    out = {}
    for tt in ((t - 1,) if self_cite else (t - 1, t)):
        rid, why = resolve(n, tt)
        out.setdefault(rid, why)
    return out


# ---- dating a cite ---------------------------------------------------------------------------
def blame_times(repo, path):
    """line number -> author time of the commit that last touched it (uncommitted: now)."""
    out, cur, times = {}, None, {}
    for ln in git(repo, "blame", "--line-porcelain", "--", path).split("\n"):
        m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)", ln)
        if m:
            cur = (m.group(1), int(m.group(2)))
        elif ln.startswith("author-time ") and cur:
            sha, n = cur
            t = int(ln.split()[1])
            out[n] = 10 ** 10 if sha.startswith("0000000") else t
    return out


def birth_time(repo, path, needle, fallback):
    rows = git(repo, "log", "--format=%at", "-S", needle, "--", path).split()
    return int(rows[-1]) if rows else fallback


# ---- finding and deciding --------------------------------------------------------------------
def cites_in(path_rel, text):
    ctx_file = path_rel.startswith(FRAMEWORK_CONTEXT_FILES)
    for ln_no, line in enumerate(text.split("\n"), 1):
        if "l." not in line:
            continue
        for m in CITE.finditer(line):
            before = line[max(0, m.start() - 40):m.start()]
            if not m.group("pre") and OTHER_FILE.search(before):
                continue
            if not (m.group("pre") or ctx_file or "framework" in line.lower()):
                continue
            yield ln_no, line, m


def decide(repo, path_rel, ln_no, line, m, blames):
    tb = blames.get(ln_no, 10 ** 10)
    needle = line[max(0, m.start() - 25):m.end()]
    tbirth = birth_time(repo, path_rel, needle, tb)
    context = line[max(0, m.start() - 60):m.start()] + " " + line[m.end():m.end() + 100]
    return decide_n(m, tbirth, context, path_rel == FWPATH)


def decide_n(m, t, context, self_cite=False):
    ends = [int(m.group("a"))] + ([int(m.group("b"))] if m.group("b") else [])
    ids, why = [], []
    for n in ends:
        allc = candidates(n, t, self_cite)
        cands = {k: v for k, v in allc.items() if k}
        if len(allc) != 1 or not cands:
            return None, f"l.{n}: " + " | ".join(f"{k or '-'} ({v})" for k, v in allc.items())
        rid = next(iter(cands))
        good, shared = content_ok(rid, context)
        ids.append(rid if good else rid + "?")
        why.append(f"{cands[rid]} [{', '.join(shared) if good else 'no rare word shared: read it'}]")
    ids = list(dict.fromkeys(ids))
    return ", ".join(ids), "; ".join(why)


def replacement(m, rid):
    return (m.group("pre") or "") + rid


# ---- the apply gate: a verbatim quote ------------------------------------------------------------
# Dating plus a content check was measured on a 12-cite sample of the ledger and got 2 wrong (a cite
# already wrong the day it was written; generic words shared with a 23-line rule). Dating is kept as
# the suggestion. A cite is REWRITTEN only when a quote beside it is found, verbatim after
# normalising, in exactly one rule's text (the clearance guard's test, consolidation plan step 7).
# That also recovers what a cite wrong at birth meant, since the quote says it.
QUOTE = re.compile(r"(?<![\w\\])\\?[\"“‘']([^\"“”‘’]{12,}?)\\?[\"”’'](?!\w)")


def norm(text):
    text = TAG.sub("", text)
    text = re.sub(r"[*_`]", "", text)
    text = text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    text = re.sub(r"\s*[–—]\s*|--", " - ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


_RULE_TEXT = None


def rule_text():
    """ID -> normalised text of every line it governs, in the CURRENT framework (no line has moved
    since the pin; tags are stripped)."""
    global _RULE_TEXT
    if _RULE_TEXT is None:
        cur = (HUB / FWPATH).read_text(encoding="utf-8").split("\n")
        by = {}
        for n, rid in GOV.items():
            if n <= len(cur):
                by.setdefault(rid, []).append(cur[n - 1])
        _RULE_TEXT = {rid: norm(" ".join(v)) for rid, v in by.items()}
    return _RULE_TEXT


NEXT_CITE = re.compile(r"(?<![\w./-])l\.\s?\d|FW-[A-Z]")


def quote_id(line, m):
    """The one rule whose text holds THIS cite's own quote, else (None, reason).

    The quote must stand after the cite and before the next cite on the line (an l.NN of any file,
    or an FW ID already rewritten), and only the FIRST quote there is read: no falling through to a
    later one. atu-wiki's run on 2026-12-04 found 6 of 28 gate rows wrong without this - a cite with
    no quote took the next cite's quote (seam:155, seam:275, seam:288), and a cite whose own quote
    no longer matched fell through to a later cite's (matrix:298)."""
    nxt = NEXT_CITE.search(line, m.end())
    stop = min(m.end() + 200, nxt.start() if nxt else len(line))
    # search the whole line within bounds, so the lookbehind sees the real preceding character
    first = next((g for q in QUOTE.finditer(line, m.end(), stop) for g in q.groups() if g), None)
    if first is None:
        return None, "no quote of its own before the next cite"
    # six words or more: a short quote was a verse example in the 2026-12-04 dry run ('it came to
    # pass that', 'thy Son, Jesus Christ'), not rule text
    if len(first.split()) < 6:
        return None, f"its quote '{first[:40]}' is under six words"
    frags = [norm(f) for f in re.split(r"\.\.\.|…", first) if len(f.split()) >= 3]
    hits = [rid for rid, txt in rule_text().items() if frags and all(f in txt for f in frags)]
    if len(hits) == 1:
        return hits[0], f"quote '{first[:50]}' found only in {hits[0]}"
    if len(hits) > 1:
        return None, f"quote '{first[:40]}' in {len(hits)} rules ({', '.join(sorted(hits)[:3])})"
    return None, f"quote '{first[:40]}' not in any rule's text"


# ---- calibration -----------------------------------------------------------------------------
def calibrate():
    ok = True
    # must-find: the framework's own drifted self-cites, answered by hand in 7acc536 after reading
    # each target. Dated by blame at the pin (they were written then and never moved).
    # Dated by pickaxe birth in framework.md; context is the pin line's own words around the cite.
    pinl = pin_lines()
    known = [(29, "l.90's floor", "FW-RBAR-FLOOR"), (101, "(l.250)", "FW-REASON"),
             (109, "l.90's floor", "FW-RBAR-FLOOR"), (161, "l.159,", "FW-SIZE-FRAMECOUNT"),
             (183, "l.35;", "FW-SEAM-SC"), (80, "l.32's copular", "FW-SEAM-SA"),
             # pin l.149 is where the positive signs are listed; the hand rewrite in 7acc536 sent
             # this cite to FW-SIZE-JDSIGNS (which only lowers their threshold) and was wrong
             (183, "l.149's positive", "FW-CALIB")]
    # must-not: cites already wrong the day they were written (l.80 then was the guard-sentence
    # line, Activation was l.81). No dating recovers the intent: the suggestion must carry the '?'
    # flag (no rare word shared), and only the quote gate below may rewrite it.
    wrong_at_birth = [(88, "l.80's S-a default", "FW-ACT")]
    for line_no, needle, want in known + wrong_at_birth:
        rows = [r for r in git(HUB, "log", "--format=%at", "-S", needle, "--", FWPATH).split() if r]
        t = int(rows[-1])
        line = pinl[line_no - 1]
        m = next(x for (_, _, x) in cites_in("CLAUDE.md", line) if needle.startswith(x.group(0)) or x.group(0) in needle)
        got, why = decide_n(m, t, line[max(0, m.start() - 60):m.start()] + " " + line[m.end():m.end() + 100], True)
        good = (got.rstrip("?") == want) if (line_no, needle, want) in known else (got is None or got.endswith("?"))
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] pin l.{line_no} '{needle}' -> {want if good and got else ('refused' if got is None else got)} ({why})")
    # must-not: the pinned map read naively gives the wrong answer for the l.80 case
    naive = GOV.get(80)
    good = naive != "FW-ACT"
    ok &= good
    print(f"  [{'PASS' if good else 'FAIL'}] naive map of l.80 is {naive}, not FW-ACT (dating is needed)")
    # must-not: a cite of a line deleted before the pin resolves to nothing, not a guess
    h = history()
    first = h[0]
    al = align(first[1])
    old_n = len(git(HUB, "show", f"{first[1]}:{FWPATH}").split("\n"))
    gone = [n for n in range(1, old_n + 1) if n not in al]
    if gone:
        got, why = resolve(gone[0], first[0])
        good = got is None
        print(f"  [{'PASS' if good else 'FAIL'}] l.{gone[0]}@{first[1][:7]} (deleted) -> None ({why})")
        ok &= good
    # must-find: a cite written at the pin maps straight through
    got, _ = resolve(75, history()[-1][0])
    good = got == "FW-BAR-COMP"
    ok &= good
    print(f"  [{'PASS' if good else 'FAIL'}] l.75 written after the pin -> FW-BAR-COMP (got {got})")
    # regex: a cite after another file's name is not a framework cite; a range keeps both ends
    t = list(cites_in("Pending-Decisions.md", "framework l.75-76 and l.80's, not seam_sim.py l.2163 or wiki matrix l.47"))
    good = [(x[2].group("a"), x[2].group("b")) for x in t] == [("75", "76"), ("80", None)]
    ok &= good
    print(f"  [{'PASS' if good else 'FAIL'}] regex: skips seam_sim.py l.2163; keeps l.75-76 and l.80 ({[(x[2].group('a'), x[2].group('b')) for x in t]})")
    # the apply gate (quote): must-find a quoted cite; must-find the wrong-at-birth cite recovered
    # by its quote; must-not an unquoted cite, a quote from nowhere, a quote two rules share
    rt = rule_text()
    shared = None
    for rid, txt in sorted(rt.items()):
        ws = txt.split()
        for i in range(len(ws) - 5):
            g = " ".join(ws[i:i + 6])
            if len(g) > 25 and sum(g in t2 for t2 in rt.values()) >= 2:
                shared = g
                break
        if shared:
            break
    cases = [
        ("l.75 ('separate a verb from a complement it requires. That covers its object') never sees it", "FW-BAR-COMP"),
        ("l.80's S-a default ('a break that is licensed and guarded is taken')", "FW-ACT"),
        ("held under l.75 until the reach is measured", None),
        ("Alma 24:5 (l.75 moved not created), Moroni 5:2 ('thy Son, Jesus Christ' - to the wiki", None),
        ("l.75 ('the moon is made of green cheese today') says", None),
        # atu-wiki's shapes: a quoteless cite must not borrow the next cite's quote; a cite whose own
        # quote fails must not fall through to a later quote; an FW ID already rewritten is a cite
        ("the floor (l.90), and l.80 ('separate a noun or pronoun from a relative, participle or infinitive that defines it')", None),
        ("l.172 ('the moon is made of green cheese today') and ('separate a verb from a complement it requires. That covers its object')", None),
        ("(l.183; FW-BAR-COMP: 'separate a verb from a complement it requires. That covers its object')", None),
    ] +([(f"l.88 ('{shared}')", None)] if shared else [])
    good = shared is not None
    print(f"  [{'PASS' if good else 'FAIL'}] found a phrase two rules share for the must-not ('{shared}')")
    ok &= good
    for text, want in cases:
        m = next(x for (_, _, x) in cites_in("CLAUDE.md", text))
        got, why = quote_id(text, m)
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] quote gate: {text[:60]!r} -> {want} (got {got}; {why})")
    return ok


def main():
    if not calibrate():
        sys.exit("FAIL calibration: refusing to act")
    if len(sys.argv) < 4 or sys.argv[1] not in ("--propose", "--apply"):
        return 0
    mode, repo, files = sys.argv[1], Path(sys.argv[2]).resolve(), sys.argv[3:]
    print("file\tline\tcite\tAPPLY\tdated suggestion\twhy (quote)\twhy (dating)")
    n_apply = n_left = 0
    for f in files:
        p = repo / f
        text = p.read_text(encoding="utf-8")
        blames = blame_times(repo, f)
        lines = text.split("\n")
        for ln_no, line in enumerate(lines, 1):
            out, pos = [], 0
            for _, _, m in cites_in(f, line):
                sugg, why_d = decide(repo, f, ln_no, line, m, blames)
                rid, why_q = (None, "a range: read by hand") if m.group("b") else quote_id(line, m)
                print(f"{f}\t{ln_no}\t{m.group(0)}\t{rid or '-'}\t{sugg or '-'}\t{why_q}\t{why_d}")
                if rid:
                    n_apply += 1
                    out.append(line[pos:m.start()] + replacement(m, rid))
                    pos = m.end()
                else:
                    n_left += 1
            out.append(line[pos:])
            lines[ln_no - 1] = "".join(out)
        if mode == "--apply":
            p.write_text("\n".join(lines), encoding="utf-8")
    print(f"# {'rewritten' if mode == '--apply' else 'would rewrite'} {n_apply}; left as dated l.NN cites {n_left}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
