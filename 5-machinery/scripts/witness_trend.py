"""Outcome trend: how far the published BoFM lines agree with Skousen's lineation, commit by commit.

Fills maturation-loops.md Gap 1 ("no instrument for 'does this improve output'") for BoFM. For each
sampled commit that touched readers-bofm's data/text-files/v5-published/, it compares every verse's line
breaks (word offsets) with Skousen's (data/text-files/v1-skousen-breaks/, local, third-party) and reports
precision (our breaks Skousen also has), recall (Skousen's breaks we also have) and F1. Verses whose word
counts differ (restorations, spelling) are skipped and counted.

Skousen is a witness, not gold (framework §2: success is measured against outside witnesses; a source is a
candidate, never a verdict). Read the trend, not the level: a rule may rightly depart from him. Output is
counts only - no Skousen lines are printed (public repo).

Calibrated in-script (default #6): Skousen scored against itself must give 1.0 on all three; a one-line-per-
verse edition must give recall 0. On failure it refuses to report.

    python -I 5-machinery/scripts/witness_trend.py [--every N]     (default: every 6th v5 commit + HEAD)
"""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BOFM = Path(__file__).resolve().parents[3] / "readers-bofm"
V5 = "data/text-files/v5-published"
PREGOLD = "data/text-files/v5-pregold"  # the engine's own lines once Stan's gold is laid over v5-published (publication
# (b), readers-bofm 97efe93); a gold commit would otherwise score his lines as engine movement (tactical lens H4)
SKD = BOFM / "data/text-files/v1-skousen-breaks"
words = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("--", " "))


def parse(text):
    out, cur = {}, None
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"\d+:\d+", s):
            cur = s
            out[cur] = []
        elif cur and s:
            out[cur].append(words(s))
    return out


def breaks(lines):
    b, n = set(), 0
    for ln in lines[:-1]:
        n += len(ln)
        b.add(n)
    return b, sum(len(ln) for ln in lines)


def score(edition, sk):
    agree = ours = theirs = verses = skipped = 0
    for key, book in edition.items():
        for ref, ls in book.items():
            sl = sk.get(key, {}).get(ref)
            if not sl:
                continue
            b1, n1 = breaks(ls)
            b2, n2 = breaks(sl)
            if n1 != n2:
                skipped += 1
                continue
            verses += 1
            agree += len(b1 & b2)
            ours += len(b1)
            theirs += len(b2)
    p = agree / ours if ours else 0.0
    r = agree / theirs if theirs else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return verses, skipped, ours, theirs, p, r, f


def git(*a):
    return subprocess.run(["git", "-C", str(BOFM), *a], capture_output=True, text=True, encoding="utf-8").stdout


def edition_at(rev):
    out = {}
    folder = PREGOLD if git("ls-tree", "--name-only", rev, PREGOLD + "/").strip() else V5
    for fp in git("ls-tree", "--name-only", rev, folder + "/").split():
        if fp.endswith(".txt"):
            out[Path(fp).name[:2]] = parse(git("show", f"{rev}:{fp}"))
    return out


def main():
    every = int(sys.argv[sys.argv.index("--every") + 1]) if "--every" in sys.argv else 6
    sk = {f.name[:2]: parse(f.read_text(encoding="utf-8")) for f in sorted(SKD.glob("*.txt"))}
    if not sk:
        print("FAIL: no Skousen lineation at", SKD)
        return 1
    # calibration
    v, _, _, _, p, r, f = score(sk, sk)
    one_line = {k: {ref: [sum(ls, [])] for ref, ls in b.items()} for k, b in sk.items()}
    _, _, _, _, _, r0, _ = score(one_line, sk)
    if not (v > 6000 and p == r == f == 1.0 and r0 == 0.0):
        print(f"FAIL calibration: self-score p={p} r={r} f={f} verses={v}; one-line recall={r0}. Refusing to report.")
        return 1
    revs = [ln.split(" ", 1) for ln in git("log", "--reverse", "--format=%h %ad", "--date=format:%Y-%m-%d %H:%M",
                                            "--", V5, PREGOLD).splitlines() if ln.strip()]
    pick = revs[::every] + ([revs[-1]] if revs and revs[-1] not in revs[::every] else [])
    print("calibration ok (self 1.0, one-line recall 0)")
    print("date              commit   verses skipped  ours  skousen  precision recall  F1")
    for h, dt in pick:
        v, s, o, t, p, r, f = score(edition_at(h), sk)
        print(f"{dt}  {h}  {v:6d} {s:5d}  {o:6d} {t:7d}   {p:.3f}    {r:.3f}  {f:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
