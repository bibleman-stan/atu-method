"""Prototype layout-hotspot detector over a Text-Fabric dataset (m186 trial). Detector, not criterion: changes nothing.
Signals, thresholds fixed from the WHOLE corpus before any verse is looked at:
  LONG   line content words (frame marker 'And it came to pass' not counted) above the corpus 95th percentile
  SHORT  line of 3 content words or fewer (non-punct)
  CROSS  dependency arcs crossing a line break, at or above the corpus 95th percentile (a break inside a constituent)
  SWING  longest/shortest line ratio in a verse at or above the corpus 95th percentile
Calibration: constructed layouts only (no real verse used as an anchor, so the trial verse is not tuned to)."""
import sys, statistics
from collections import Counter
from tf.fabric import Fabric
TF = Fabric(locations=sys.argv[1], silent="deep")
api = TF.loadAll(silent="deep")
F, E, L = api.F, api.E, api.L
BOOK = sys.argv[2] if len(sys.argv) > 2 else "1 Nephi"
MARK = ["and", "it", "came", "to", "pass"]

def content(ws):
    return [w for w in ws if F.upos.v(w) != "PUNCT"]

def strip_marker(ws):
    forms = [F.form.v(w).lower() for w in ws[:5]]
    if forms == MARK:
        return ws[5:]
    if forms[:4] == MARK[1:]:
        return ws[4:]
    return ws

CHAIN = "--chain" in sys.argv
def head(w):
    h = E.head.f(w)
    h = h[0] if h else None
    if CHAIN and h is not None and F.deprel.v(w).startswith("conj"):
        # UD attaches every conjunct to the FIRST one, so a list laid out one member per line looks like
        # N-1, N-2, ... crossing arcs. Re-attach each conjunct to the nearest preceding sibling conjunct (chain form).
        sibs = [s for s in E.head.t(h) if F.deprel.v(s).startswith("conj") and s < w]
        if sibs:
            return max(sibs)
    return h

def crossings(lines):
    """for each break between line i and i+1: arcs with one end in lines[0..i] and the other in lines[i+1..]"""
    idx = {}
    for i, ln in enumerate(lines):
        for w in ln:
            idx[w] = i
    out = []
    for b in range(len(lines) - 1):
        c = 0
        for w, i in idx.items():
            if F.upos.v(w) == "PUNCT":
                continue
            h = head(w)
            if h is None or h not in idx:
                continue
            j = idx[h]
            if (i <= b < j) or (j <= b < i):
                c += 1
        out.append(c)
    return out

FRONT_RELS = ("advcl", "obl", "advmod", "dislocated", "nmod")
SUBJ_RELS = ("nsubj", "expl", "aux", "cop")
def subtree(w):
    out, stack = {w}, [w]
    while stack:
        x = stack.pop()
        for d in E.head.t(x):
            if d not in out:
                out.add(d); stack.append(d)
    return out

def open_end(lines):
    """OPEN_END: the opening before the main clause breaks inside, but the main clause does not start a line (w264 shape).
    Main predicate = root, or the ccomp under 'came to pass' when the root is that frame. Returns (opening_words, main_start) or None."""
    words = sorted(w for ln in lines for w in ln)
    starts = {ln[0] for ln in lines if ln}
    roots = [w for w in words if F.is_root.v(w)]
    if not roots:
        return None
    main = roots[0]
    if F.lemma.v(main) == "come":
        px = [d for d in E.head.t(main) if F.lemma.v(d) == "pass"]
        cc = [d for p in px for d in E.head.t(p) if F.deprel.v(d) == "ccomp"]
        if cc:
            main = cc[0]
    fronted = [d for d in E.head.t(main) if d < main and F.deprel.v(d).split(":")[0] in FRONT_RELS]
    if not fronted:
        return None
    span = set().union(*(subtree(d) for d in fronted))
    o_start, o_end = min(span), max(span)
    after = {main}
    for d in E.head.t(main):
        if F.deprel.v(d).split(":")[0] in SUBJ_RELS and d > o_end:
            after |= subtree(d)            # the subject PHRASE starts the clause, not its head word
    after = [x for x in after if x > o_end]
    if not after:
        return None
    m_start = min(after)
    # a one-word lead-in on the main verb (therefore, wherefore, yea, and, that) may sit between a line start and the clause
    LEAD = ("advmod", "cc", "mark", "punct", "discourse")
    line_of = {w: ln[0] for ln in lines for w in ln}
    s = line_of.get(m_start)
    if s is not None and s != m_start:
        between = [w for w in words if s <= w < m_start]
        if all(F.deprel.v(w).split(":")[0] in LEAD and len(subtree(w)) == 1 for w in between):
            m_start = s
    breaks_inside = any(o_start < s2 <= o_end for s2 in starts)
    content_open = sum(1 for w in span if F.upos.v(w) != "PUNCT")
    if breaks_inside and m_start not in starts:
        return content_open, m_start
    return None

def verse_lines(v):
    return [list(L.d(a, otype="word")) for a in L.d(v, otype="atu")]

def measure(lines):
    lens = [len(content(strip_marker(ln) if k == 0 else ln)) for k, ln in enumerate(lines)]
    return lens, crossings(lines)

# corpus-wide distributions
all_len, all_cross, all_swing = [], [], []
per = {}
for v in F.otype.s("verse"):
    lines = verse_lines(v)
    lens, cr = measure(lines)
    per[v] = (lines, lens, cr)
    all_len += lens; all_cross += cr
    pos = [x for x in lens if x > 0]
    if len(pos) > 1:
        all_swing.append(max(pos) / min(pos))
q = lambda xs, p: sorted(xs)[int(p * (len(xs) - 1))]
T_LONG, T_CROSS, T_SWING = q(all_len, .95), q(all_cross, .95), q(all_swing, .95)
print(f"thresholds (corpus p95): LONG>{T_LONG} words, CROSS>={T_CROSS} arcs, SWING>={T_SWING:.1f}; SHORT<=3 words")
print(f"corpus: {len(all_len)} lines, median line {statistics.median(all_len)} words, median crossings/break {statistics.median(all_cross)}")

def flags(lines, lens, cr):
    f = []
    for k, n in enumerate(lens):
        if n > T_LONG: f.append(("LONG", k + 1, n))
        if 0 < n <= 3 and len(lines) > 1: f.append(("SHORT", k + 1, n))
    for b, c in enumerate(cr):
        if c >= T_CROSS: f.append(("CROSS", f"{b+1}|{b+2}", c))
    pos = [x for x in lens if x > 0]
    if len(pos) > 1 and max(pos) / min(pos) >= T_SWING: f.append(("SWING", "-", round(max(pos) / min(pos), 1)))
    oe = open_end(lines)
    if oe:
        f.append(("OPEN_END", "main mid-line", oe[0]))
    return f

# calibration on constructed layouts: take any long multi-line verse, (a) join all into one line -> must flag LONG;
# (b) chop every line after its 2nd word -> must flag SHORT and CROSS; (c) a 2-line verse cut at a clause seam with 1 arc must not flag CROSS
sample = next(v for v, (ls, lens, cr) in per.items() if len(ls) >= 4 and sum(lens) > 3 * T_LONG)
ls = per[sample][0]
joined = [sum(ls, [])]
assert any(x[0] == "LONG" for x in flags(joined, *measure(joined))), "must-find LONG on a joined verse"
chopped = []
for ln in ls:
    c = content(ln)
    chopped += [ln[: ln.index(c[2])], ln[ln.index(c[2]):]] if len(c) > 4 else [ln]
fx = flags(chopped, *measure(chopped))
assert any(x[0] == "SHORT" for x in fx) and any(x[0] == "CROSS" for x in fx), "must-find SHORT and CROSS on a chopped verse"
one_arc = next((v for v, (ls2, lens2, cr2) in per.items() if len(ls2) == 2 and cr2 == [1] and min(lens2) > 3), None)
assert one_arc and not flags(*per[one_arc]), "must-not: two-line verse with one crossing arc and no short line"
# OPEN_END calibration on constructed layouts: find a verse whose opening breaks inside AND whose main clause starts a line
# (must-not), then merge the main clause's line into the line before it (must-find).
def oe_candidate(v):
    ls3 = per[v][0]
    if len(ls3) < 3: return None
    starts = [ln[0] for ln in ls3]
    for k in range(1, len(ls3)):
        merged = ls3[:k - 1] + [ls3[k - 1] + ls3[k]] + ls3[k + 1:]
        if open_end(ls3) is None and open_end(merged) is not None:
            return merged
    return None
pair = next(((v, m) for v in per if (m := oe_candidate(v))), None)
assert pair, "must-find: some constructed merge produces OPEN_END"
assert open_end(per[pair[0]][0]) is None, "must-not: the published layout of the calibration verse"
print("calibration ok (OPEN_END anchor chosen automatically, chapter:verse", F.ref.v(pair[0]), ")")

def bookof(v):
    return F.book.v(L.u(v, otype="book")[0])
rows = []
for v, (lines, lens, cr) in per.items():
    if bookof(v) != BOOK:
        continue
    f = flags(lines, lens, cr)
    if f:
        W = {"LONG": 2, "CROSS": 0.5 if CHAIN else 2, "SHORT": 1, "SWING": 1, "OPEN_END": 4}
        score = sum(W[x[0]] for x in f)
        rows.append((score, F.ref.v(v), lens, cr, f))
rows.sort(key=lambda r: -r[0])
n_verses = sum(1 for v in per if bookof(v) == BOOK)
print(f"{BOOK}: {n_verses} verses, {len(rows)} flagged")
cnt = Counter(x[0] for r in rows for x in r[4])
print("flag counts:", dict(cnt))
target = sys.argv[3] if len(sys.argv) > 3 else None
for rank, r in enumerate(rows, 1):
    if rank <= 20 or r[1] == target:
        print(f"#{rank:>3} {r[1]:>6} score={r[0]:.2f} lens={r[2]} cross={r[3]} {r[4]}")
