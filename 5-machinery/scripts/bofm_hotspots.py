"""BoFM hotspots: where are ATU decisions measurably harder? Four independent per-verse signals, aggregated by book and chapter.
  W  witness disagreement: 1 - F1 between published (v5) and Skousen break positions (letter offsets), verse text equal
  G  gate difficulty: Stage B 2026-12-05 outcome on gated verses (reject or doubt = hard; lens split = the lenses disagreed)
  P  parse damage: audited UD-correction tokens per verse (data/parses/audited-tokens.json)
  H  hold: the UD fold changed the verse's build (ud-fold-held.txt as gated, i.e. Stage B's index)
Counts only leave this script; Skousen's lines never do.
argv: stageb_index.json stageb_tally.json recheck_tally.json out.json"""
import json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, r"C:\Users\bibleman\repos\readers-bofm\5-machinery\scripts")
import skousen_column as sc

REPO = Path(r"C:\Users\bibleman\repos\readers-bofm")
V5 = REPO / "data/text-files/v5-pregold"  # pre-gold lines; v5-published carries Stan's gold (readers-bofm 97efe93)
import sys as _sys
_sys.stderr.write("note: v5-pregold carries readers-bofm's pins and holds, not only the engine's lines; counts include pinned and held verses (exclude them with gold_challenges.protected_refs for an engine-only claim)\n")
idx = json.load(open(sys.argv[1], encoding="utf-8"))
T = json.load(open(sys.argv[2], encoding="utf-8"))
RC = json.load(open(sys.argv[3], encoding="utf-8"))
AUD = json.load(open(REPO / "data/parses/audited-tokens.json", encoding="utf-8"))
gated = {v for c in idx["verses"] for v in c}

def f1(a, b):
    if not a and not b:
        return 1.0
    tp = len(a & b)
    return 0.0 if tp == 0 else 2 * tp / (len(a) + len(b))

rows = {}
for f in sorted(V5.glob("*-v5.txt")):
    bk = re.sub(r"^\d+-|-2020.*$", "", f.stem).replace("_", "").replace("wordsofmormon", "words-of-mormon")
    pv = sc.verses(f)
    skf = sc.skousen_file(f, sc.SKOUSEN)
    sv = sc.verses(skf) if skf and Path(skf).exists() else {}
    for cv, pl in pv.items():
        v = f"{bk} {cv}"
        r = {"book": bk, "ch": cv.split(":")[0], "words": len(" ".join(pl).split()), "lines": len(pl)}
        sl = sv.get(cv)
        if sl and sc.al(" ".join(sl)) == sc.al(" ".join(pl)):
            r["W"] = 1 - f1(sc.breaks(pl), sc.breaks(sl))
        r["P"] = len(AUD.get(bk, {}).get(cv, []))
        r["H"] = v in gated
        if v in gated:
            final_ok = v in RC["ok"] or v in ("alma 50:10", "jacob 2:16", "ether 11:8")
            rj = T["reject"].get(v); db = T["doubt"].get(v)
            r["G"] = 0 if final_ok else 1
            if isinstance(rj, dict):
                r["split"] = len([k for k, y in rj.items() if y["verdict"] == "REJECT"]) == 1
        rows[v] = r

# calibration: 1 Ne 4:17 differs from Skousen (Stan's m132 took Skousen's two because published differs); a verse Skousen
# lays out identically must score 0; a verse with corrections in audited-tokens must have P > 0
assert rows["1nephi 4:17"].get("W", 0) > 0, "must-find: 1 Ne 4:17 published vs Skousen differ"
assert any(r.get("W") == 0 for r in rows.values()), "must-not: some verse matches Skousen exactly"
assert rows["1nephi 1:1"]["P"] > 0, "must-find: 1 Ne 1:1 carries audited tokens"

def agg(key):
    g = defaultdict(list)
    for v, r in rows.items():
        g[key(r)].append(r)
    out = {}
    for k, rs in g.items():
        n = len(rs); w = [r["W"] for r in rs if "W" in r]; gg = [r["G"] for r in rs if "G" in r]
        out[k] = {"verses": n, "words_per_verse": sum(r["words"] for r in rs) / n,
                  "W_disagree": sum(w) / len(w) if w else None, "W_n": len(w),
                  "P_tok_per_verse": sum(r["P"] for r in rs) / n,
                  "H_held_share": sum(r["H"] for r in rs) / n,
                  "G_hard_share": sum(gg) / len(gg) if gg else None, "G_n": len(gg),
                  "split_share": sum(1 for r in rs if r.get("split")) / len(gg) if gg else None}
    return out

books = agg(lambda r: r["book"])
chaps = {k: v for k, v in agg(lambda r: f"{r['book']} {r['ch']}").items() if v["verses"] >= 10}
json.dump({"books": books, "chapters": chaps}, open(sys.argv[4], "w"), indent=1)
ORDER = ["1nephi", "2nephi", "jacob", "enos", "jarom", "omni", "words-of-mormon", "mosiah", "alma", "helaman", "3nephi", "4nephi", "mormon", "ether", "moroni"]
print(f"{'book':16}{'verses':>7}{'w/v':>6}{'W':>7}{'P':>6}{'H':>6}{'G':>6}{'Gn':>5}")
for b in ORDER:
    x = books[b]
    fmt = lambda z, p=2: f"{z:.{p}f}" if z is not None else "  -"
    print(f"{b:16}{x['verses']:>7}{x['words_per_verse']:>6.1f}{fmt(x['W_disagree']):>7}{x['P_tok_per_verse']:>6.2f}{x['H_held_share']:>6.2f}{fmt(x['G_hard_share']):>6}{x['G_n']:>5}")
# corpus means and z-composite per chapter
import statistics as st
keys = ["W_disagree", "P_tok_per_verse", "H_held_share"]
mu = {k: st.mean([c[k] for c in chaps.values() if c[k] is not None]) for k in keys}
sd = {k: st.pstdev([c[k] for c in chaps.values() if c[k] is not None]) for k in keys}
for c in chaps.values():
    c["z"] = sum((c[k] - mu[k]) / sd[k] for k in keys if c[k] is not None) / len(keys)
top = sorted(chaps.items(), key=lambda kv: -kv[1]["z"])[:15]
print("\nTop chapters (mean z of W, P, H; chapters with 10+ verses):")
for k, c in top:
    print(f"  {k:18} z={c['z']:.2f}  W={c['W_disagree']:.2f} P={c['P_tok_per_verse']:.2f} H={c['H_held_share']:.2f} w/v={c['words_per_verse']:.0f}")
bot = sorted(chaps.items(), key=lambda kv: kv[1]["z"])[:5]
print("Easiest chapters:", ", ".join(f"{k} ({c['z']:.2f})" for k, c in bot))
# do the signals agree? rank correlation across chapters
def spearman(a, b):
    ra = {k: i for i, k in enumerate(sorted(a, key=a.get))}; rb = {k: i for i, k in enumerate(sorted(b, key=b.get))}
    n = len(a); return 1 - 6 * sum((ra[k] - rb[k]) ** 2 for k in a) / (n * (n * n - 1))
ks = [k for k, c in chaps.items() if c["W_disagree"] is not None]
for x, y in (("W_disagree", "P_tok_per_verse"), ("W_disagree", "H_held_share"), ("P_tok_per_verse", "H_held_share"), ("W_disagree", "words_per_verse")):
    print(f"spearman {x} ~ {y}: {spearman({k: chaps[k][x] for k in ks}, {k: chaps[k][y] for k in ks}):.2f}")
