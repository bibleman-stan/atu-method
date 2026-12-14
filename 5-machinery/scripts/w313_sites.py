"""w313 (b) candidate sites: content clauses (ccomp) of the optional class vs the required class,
by the clause's length in words, and whether the published edition breaks before the clause.

usage: py -3 -I w313_sites.py <export_root> <private_tsv>
Prints counts only. Site keys go to <private_tsv> (private reviews folder), never to stdout.
Calibration (standing default 6): must-find 1 Ne 4:17 'knew' -> content clause starting 'that', class optional,
joined in v5 (framework l.120). Must-not: a ccomp under a verb in neither class is never counted.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT, PRIV = Path(sys.argv[1]), Path(sys.argv[2])
PARSE = ROOT / "data/parses/v0-cache"
V5 = ROOT / "data/text-files/v5-pregold"  # pre-gold lines; v5-published carries Stan's gold (readers-bofm 97efe93)
import sys as _sys
_sys.stderr.write("note: v5-pregold carries readers-bofm's pins and holds, not only the engine's lines; counts include pinned and held verses (exclude them with gold_challenges.protected_refs for an engine-only claim)\n")

# wiki w313 (b1502d1, CGEL pp.301, 1529 n.45, 1536)
OPTIONAL = {"know", "see", "remember", "understand", "perceive", "ask", "inquire"}
REQUIRED = {"think", "suppose", "say", "tell", "hope", "trust", "believe", "pray"}
BANDS = [(0, 8, "1-8"), (9, 13, "9-13"), (14, 17, "14-17"), (18, 999, "18+")]

def band(n):
    return next(lbl for lo, hi, lbl in BANDS if lo <= n <= hi)

def v5_book(path):
    verses, key, lines = {}, None, []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if re.fullmatch(r"\d+:\d+", s):
            if key: verses[key] = lines
            key, lines = s, []
        elif s:
            lines.append(s)
    if key: verses[key] = lines
    return verses

def starts(lines):
    out, p = set(), 0
    for ln in lines:
        out.add(p); p += len(ln) + 1
    return out

def book_pairs():
    v5 = {re.sub(r"^\d+-|-2020.*$", "", f.stem).replace("_", ""): f for f in V5.glob("*.txt")}
    for pj in sorted(PARSE.glob("*.json")):
        k = pj.stem.replace("_", "")
        if k in v5:
            yield pj.stem, pj, v5[k]

def sites(only=None, P_over=None, T_over=None):
    for book, pj, vf in book_pairs():
        if only and book != only[0]: continue
        P = P_over if P_over is not None else json.loads(pj.read_text(encoding="utf-8"))
        T = T_over if T_over is not None else v5_book(vf)
        for cv, sents in P.items():
            if only and cv != only[1]: continue
            if cv not in T: continue
            ls = starts(T[cv])
            for s in sents:
                by = {t[0]: t for t in s}
                kids = {}
                for t in s: kids.setdefault(t[1], []).append(t[0])
                def sub(i):
                    out, st = [], [i]
                    while st:
                        j = st.pop(); out.append(j); st += kids.get(j, [])
                    return out
                for t in s:
                    if t[2].split(":")[0] != "ccomp": continue
                    head = by.get(t[1])
                    if head is None: continue
                    lem = head[4].lower()
                    cls = "optional" if lem in OPTIONAL else "required" if lem in REQUIRED else None
                    ids = sorted(sub(t[0]))
                    if ids[0] < head[0]: continue          # content before its verb (fronted): not this seam
                    words = [by[i] for i in ids if by[i][3] != "PUNCT"]
                    first = by[ids[0]]
                    yield dict(book=book, cv=cv, lemma=lem, cls=cls, n=len(words), first=first[5],
                               broken=first[6] in ls, text=" ".join(w[5] for w in words))

def main():
    rows = list(sites())
    # calibration
    mf = [r for r in rows if r["book"] in ("1nephi", "1_nephi") and r["cv"] == "4:17" and r["lemma"] == "know"]
    ok_find = any(r["cls"] == "optional" and r["first"].lower() == "that" and not r["broken"] for r in mf)
    # planted must-nots on copies of 1 Ne 4:17: (1) head lemma changed to 'go' -> no counted site;
    # (2) a line break planted before the clause's 'that' -> the site must read broken (the detector sees breaks)
    import copy
    bk = next(b for b, _, _ in book_pairs() if b in ("1nephi", "1_nephi"))
    pj = next(p for b, p, _ in book_pairs() if b == bk); vf = next(v for b, _, v in book_pairs() if b == bk)
    P0, T0 = json.loads(pj.read_text(encoding="utf-8")), v5_book(vf)
    P1 = copy.deepcopy({"4:17": P0["4:17"]})
    for s in P1["4:17"]:
        for t in s:
            if t[4].lower() == "know": t[4] = "go"
    plant1 = [r for r in sites(only=(bk, "4:17"), P_over=P1, T_over=T0) if r["cls"] == "optional" and r["lemma"] == "go"]
    site = next(r for r in mf if r["cls"] == "optional")
    joined = " ".join(T0["4:17"]); cut = joined.find(" " + site["text"].split()[0] + " " + site["text"].split()[1])
    T2 = dict(T0); T2["4:17"] = [joined[:cut], joined[cut + 1:]]
    plant2 = [r for r in sites(only=(bk, "4:17"), P_over={"4:17": P0["4:17"]}, T_over=T2) if r["lemma"] == "know"]
    ok_not = cut > 0 and not plant1 and any(r["broken"] for r in plant2)
    if not (ok_find and ok_not):
        print("CALIBRATION FAILED - no report", "must-find:", mf[:2], "must-not ok:", ok_not); sys.exit(1)
    print("calibration pass: must-find 1 Ne 4:17 know/that joined; planted: lemma->go uncounted, planted break read as broken")
    C = Counter((r["cls"], band(r["n"]), r["broken"]) for r in rows if r["cls"])
    L = Counter((r["cls"], r["lemma"]) for r in rows if r["cls"])
    for cls in ("optional", "required"):
        print(f"\n{cls}: " + ", ".join(f"{l} {n}" for (c, l), n in sorted(L.items(), key=lambda x: -x[1]) if c == cls))
        print("  band   joined  broken")
        for _, _, b in BANDS:
            print(f"  {b:6} {C[(cls, b, False)]:6}  {C[(cls, b, True)]:6}")
    PRIV.parent.mkdir(parents=True, exist_ok=True)
    with PRIV.open("w", encoding="utf-8") as f:
        f.write("book\tverse\tlemma\tclass\twords\tband\tv5_broken\tclause\n")
        for r in rows:
            if r["cls"]:
                f.write(f"{r['book']}\t{r['cv']}\t{r['lemma']}\t{r['cls']}\t{r['n']}\t{band(r['n'])}\t{int(r['broken'])}\t{r['text']}\n")
    print(f"\nsite keys written to the private folder ({sum(1 for r in rows if r['cls'])} rows)")

main()
