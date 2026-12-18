"""Fetch, or verify, the GUM corpus at its pinned commit.

GUM (Georgetown University Multilayer corpus; Zeldes 2017, Language Resources
and Evaluation 51(3): 581-612) is English with UD parses and RST discourse units
(EDUs) on the same documents. Stan asked for it on 2026-12-18 (relayed by
atu-nlp-wiki: "tell method to bring in the gum data in the appropriate place").
It is the reference for how UD parses map onto EDU boundaries (wiki w109, a
possible Test E for w347). Notes: 2-evidence/external-gum.md.

It lives beside the other vendored corpora, in ../biblical-corpora/gum, as a
plain clone. It is never committed to a public repository: the texts carry
mixed Creative Commons licenses, several non-commercial share-alike. Reddit
documents (GUM_reddit_*) ship with underscores in place of their text. Stan accepted
Reddit's non-commercial terms on 2026-12-18 and the text was restored in most layers by
gum_restore_reddit.py, including rst/disrpt; dep/ and coref/ontogum/conllu stay blank
(an upstream restore failure). The calibration below reads dep/, so it still holds.

Usage:  py -3 -I 5-machinery/scripts/fetch_gum.py           # clone if missing, then verify
        py -3 -I 5-machinery/scripts/fetch_gum.py --verify  # verify only
"""
import subprocess
import sys
from pathlib import Path

URL = "https://github.com/amir-zeldes/gum.git"
PIN = "1d999e5a0327ecb83015007774f6a9be23ecbc41"   # 2026-11-10, fetched 2026-12-18
DEST = Path(__file__).resolve().parents[2].parent / "biblical-corpora" / "gum"

# Counts measured at PIN on 2026-12-18. A clone that differs is not the pinned corpus.
EXPECT = {"dep conllu": 301, "dep GUM_": 275, "dep GENTLE_": 26, "dep reddit (placeholder text)": 18,
          "rst rs4": 301, "disrpt docs": 275}


def git(*args):
    return subprocess.run(["git", "-C", str(DEST), *args], capture_output=True, text=True,
                          encoding="utf-8", stdin=subprocess.DEVNULL).stdout.strip()


def counts() -> dict:
    dep, rst, dis = DEST / "dep", DEST / "rst" / "rstweb", DEST / "rst" / "disrpt"
    docs = 0
    for s in ("train", "dev", "test"):
        f = dis / f"eng.erst.gum_{s}.conllu"
        docs += sum(1 for line in f.open(encoding="utf-8") if line.startswith("# newdoc"))
    return {"dep conllu": len(list(dep.glob("*.conllu"))), "dep GUM_": len(list(dep.glob("GUM_*.conllu"))),
            "dep GENTLE_": len(list(dep.glob("GENTLE_*.conllu"))),
            "dep reddit (placeholder text)": len(list(dep.glob("GUM_reddit_*.conllu"))),
            "rst rs4": len(list(rst.glob("*.rs4"))), "disrpt docs": docs}


def calibrate() -> None:
    """Must-find: a known UD token carries an EDU start (Seg=B-seg) in the DISRPT dev file.
    Must-not: a Reddit document's first token is a placeholder, not text."""
    dev = (DEST / "rst" / "disrpt" / "eng.erst.gum_dev.conllu").read_text(encoding="utf-8")
    assert "Seg=B-seg" in dev and "Seg=O" in dev, "must-find: EDU segment marks on UD tokens"
    first = next(l for l in (DEST / "dep" / "GUM_reddit_superman.conllu").open(encoding="utf-8")
                 if l[:1].isdigit())
    assert set(first.split("\t")[1]) == {"_"}, "must-not: Reddit text is not in the repository"


def main() -> int:
    if "--verify" not in sys.argv and not DEST.exists():
        subprocess.run(["git", "clone", URL, str(DEST)], check=True, stdin=subprocess.DEVNULL)
        subprocess.run(["git", "-C", str(DEST), "checkout", PIN], check=True, stdin=subprocess.DEVNULL)
    if not DEST.exists():
        print(f"missing: {DEST}")
        return 1
    head = git("rev-parse", "HEAD")
    calibrate()
    got = counts()
    bad = {k: (v, got.get(k)) for k, v in EXPECT.items() if got.get(k) != v}
    print(f"GUM at {DEST} - HEAD {head[:12]} ({'pinned' if head == PIN else 'NOT the pin ' + PIN[:12]})")
    for k, v in got.items():
        print(f"  {k}: {v}")
    if head != PIN or bad:
        print(f"MISMATCH: {bad or 'head'}")
        return 1
    print("ok: pinned commit, counts and calibration pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
