"""Parse audit step 2b: re-key findings and rulings whose "case" is not "<book> <ch>:<verse>", before collect.py.

    python -I rekey.py <run.json> <out.json>

Why: in the full run of 2026-12-05 one auditor wrote every case key malformed in some chapters ("neither-clause
conjunct", "1nephi 7:1 s0"). Agreement is matched on the key, so those chapters formed no agreement: every token went
to the adjudicator as a one-auditor item, a token both auditors flagged was ruled twice, and collect.py dropped the
malformed copy as a token mismatch. A key is resolved by the token's exact (sent, id, form), narrowed by a verse
number written in the key; a key that resolves to no token or to more than one is listed unresolved, never guessed.
Agreement is then recomputed. Two rulings on one token: a confirm survives only if both confirm the same analysis;
any other conflict becomes "undecided" (never applied). Calibrated in-script on the run's first chapter.
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

IN = Path(__file__).resolve().parents[3] / "2-evidence" / "parse-audit" / "input"
F3 = ("head", "deprel", "upos")


def resolver(book, ch):
    ok = re.compile(rf"^{book} {ch}:\d+$")
    idx = defaultdict(list)
    for t in json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8")):
        idx[(t["sent"], t["id"], t["form"])].append(t["case"])

    def fix(x):
        if ok.match(x["case"]):
            return x["case"] if x["case"] in idx[(x["sent"], x["id"], x["form"])] else None
        c = idx[(x["sent"], x["id"], x["form"])]
        m = re.search(rf"(?:^|\D){ch}:(\d+)\b", x["case"])
        if m:
            c = [k for k in c if k == f"{book} {ch}:{m.group(1)}"]
        return c[0] if len(c) == 1 else None
    return fix


def main(run, out):
    data = json.loads(Path(run).read_text(encoding="utf-8"))
    book, ch = data[0]["chapter"].split()
    fx = resolver(book, ch)  # calibration: a real token resolves to itself; a malformed copy resolves; a stranger does not
    t0 = json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8"))[0]
    assert fx(t0) == t0["case"], "calibration: a well-formed key did not resolve to itself"
    assert fx(dict(t0, case=f"{book} {ch}:{t0['case'].split(':')[1]} s0")) == t0["case"], "calibration: malformed copy unresolved"
    assert fx(dict(t0, form=t0["form"] + "#")) is None, "calibration: a token not in the chapter resolved"
    unresolved, conflicts, total, newly = [], [], 0, 0
    for r in data:
        fx = resolver(*r["chapter"].split())
        for w in "AB":
            keep = []
            for f in r[f"{w}_findings"] or []:
                k = fx(f)
                total += k != f["case"]
                (keep.append(dict(f, case=k)) if k else unresolved.append((r["chapter"], w, f["case"], f["sent"], f["id"], f["form"])))
            r[f"{w}_findings"] = keep
        key = lambda f: (f["case"], f["sent"], f["id"])
        am, bm = {key(f): f for f in r["A_findings"]}, {key(f): f for f in r["B_findings"]}
        pick = lambda f: {k: f.get(k) for k in (*F3, "reason")}
        r["agreed"] = [{"case": k[0], "sent": k[1], "id": k[2], "form": am[k]["form"], "A": pick(am[k]), "B": pick(bm[k])} for k in am if k in bm]
        r["splits"] = [dict(f, by=w) for w, m, o in (("A", am, bm), ("B", bm, am)) for k, f in m.items() if k not in o]
        ak = {key(a) for a in r["agreed"]}
        newly += sum(1 for x in r["rulings"] or [] if x.get("flagged_by") == "one" and (fx(x), x["sent"], x["id"]) in ak)
        groups = defaultdict(list)
        for x in r["rulings"] or []:
            k = fx(x)
            if k is None:
                unresolved.append((r["chapter"], "ruling", x["case"], x["sent"], x["id"], x["form"])); continue
            groups[(k, x["sent"], x["id"])].append(dict(x, case=k))
        rul = []
        for k, xs in groups.items():
            x = xs[0]
            if len(xs) > 1 and len({(y["verdict"], *(y.get(f) for f in F3)) if y["verdict"] == "confirm" else y["verdict"] for y in xs}) > 1:
                conflicts.append((k, [(y["verdict"], *(y.get(f) for f in F3)) for y in xs]))
                x = dict(x, verdict="undecided", reason="rekey: the adjudicator's duplicate rulings on this token disagree; " + x["reason"])
            rul.append(dict(x, flagged_by="both" if k in ak else "one"))
        r["rulings"] = rul
    Path(out).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out}: {total} keys re-keyed; {len(unresolved)} unresolved; {len(conflicts)} duplicate-ruling conflicts; "
          f"{newly} rulings made under the one-auditor bar on tokens both auditors flagged")
    for u in unresolved: print("  unresolved", u)
    for c in conflicts: print("  conflict", c)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
