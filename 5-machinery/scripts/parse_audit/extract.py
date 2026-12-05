"""Parse audit (Stan 2026-12-05: two hostile auditors over every parse; a third adjudicates what both
call wrong; vexing or far-reaching cases go to Stan). Step 1: dump the LIVE BoFM parse, one chapter per
file, for line-blind auditors.

Live parse = readers-bofm's loader exactly as the engine reads it: v0-cache + Skousen restorations +
parse_repair at load (bofm_generate.parse_book), then the a61 overlay (seam_sim.apply_a61). Read-only:
nothing in readers-bofm is written.

    python -I extract.py <book> <chapter> [<chapter> ...]     e.g. 2nephi 33
Writes 2-evidence/parse-audit/input/<book>-<ch>.txt  (the auditor's view) and .json (token records).
"""
import contextlib, io, json, os, sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[3]
RB = HUB.parent / "readers-bofm" / "5-machinery" / "scripts"
OUT = HUB / "2-evidence" / "parse-audit" / "input"
sys.path.insert(0, str(RB))
os.chdir(RB)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def load(book):
    import bofm_generate as g
    import seam_sim as sp
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        parsed = g.parse_book(book)
        sp.apply_a61(book, parsed)
        text = g.read_v0(book)
    return parsed, text


def dump(book, ch, parsed, text):
    recs, view = [], []
    for (c, v) in sorted(k for k in parsed if k[0] == ch):
        case = f"{book} {c}:{v}"
        view.append(f"## {case}\n{text.get((c, v), '')}")
        for si, sent in enumerate(parsed[(c, v)]):
            for t in sent:
                if not str(t.id).isdigit():
                    continue
                r = {"case": case, "sent": si, "id": int(t.id), "form": t.form, "lemma": t.lemma,
                     "upos": t.upos, "head": int(t.head), "deprel": t.deprel}
                recs.append(r)
                hf = next((x.form for x in sent if str(x.id) == str(t.head)), "ROOT")
                view.append(f"{si}.{t.id}\t{t.form}\t{t.lemma}\t{t.upos}\t{t.head}\t{t.deprel}\t(head: {hf})")
        view.append("")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{book}-{ch}.txt").write_text("\n".join(view), encoding="utf-8")
    (OUT / f"{book}-{ch}.json").write_text(json.dumps(recs, ensure_ascii=False), encoding="utf-8")
    return len(recs), len({r["case"] for r in recs})


def calibrate():
    # must-find in the dump: the known address misparse at 2 Ne 33:13 is present as the engine sees it
    parsed, text = load("2nephi")
    toks = parsed[(33, 13)][0]
    b = next(t for t in toks if t.form == "brethren")
    assert (b.deprel, b.upos) == ("nsubj", "NOUN"), f"calibration: 2 Ne 33:13 brethren is {b.deprel}/{b.upos}"
    assert any(t.form == "ends" and t.upos == "VERB" for t in toks), "calibration: 2 Ne 33:13 'ends' VERB not seen"
    # must-not: a verse outside the chapter never enters the dump
    return parsed, text


if __name__ == "__main__":
    book, chs = sys.argv[1], [int(x) for x in sys.argv[2:]]
    p2, t2 = calibrate()
    parsed, text = (p2, t2) if book == "2nephi" else load(book)
    for ch in chs:
        n, nv = dump(book, ch, parsed, text)
        assert all(r["case"].startswith(f"{book} {ch}:") for r in json.loads((OUT / f"{book}-{ch}.json").read_text(encoding="utf-8")))
        print(f"{book} {ch}: {nv} verses, {n} tokens")
