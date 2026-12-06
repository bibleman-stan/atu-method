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


def norm(s):
    return " " + " ".join(re.findall(r"\w+|[^\w\s]", s.lower())) + " "


def resolver(book, ch, toks=None):
    ok = re.compile(rf"^{book} {ch}:\d+$")
    idx, text, byv = defaultdict(list), defaultdict(list), defaultdict(list)
    for t in toks or json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8")):
        idx[(t["sent"], t["id"], t["form"])].append(t["case"])
        byv[(t["case"], t["id"], t["form"])].append(t["sent"])
        text[t["case"]].append(t["form"])
    text = {k: norm(" ".join(v)) for k, v in text.items()}

    def fix(x):
        if ok.match(x["case"]):
            return x["case"] if x["case"] in idx[(x["sent"], x["id"], x["form"])] else None
        c = idx[(x["sent"], x["id"], x["form"])]
        m = re.search(rf"(?:^|\D){ch}:(\d+)\b", x["case"])
        if m:
            c = [k for k in c if k == f"{book} {ch}:{m.group(1)}"]
        else:  # no verse named: if "sent" read as a verse also finds the token elsewhere, the key is ambiguous
            v = f"{book} {ch}:{x['sent']}"
            if byv.get((v, x["id"], x["form"])) and c != [v]:
                return None
        if len(c) > 1:  # tie-break: a fragment the reason (or the key) quotes, holding the token, in exactly one candidate
            frags = [norm(a or b) for a, b in re.findall(r"'([^']{6,}?)'|\"([^\"]{6,}?)\"", x["case"] + " " + x.get("reason", ""))]
            frags = [f for f in frags if f" {x['form'].lower()} " in f]
            hit = [k for k in c if any(f in text[k] for f in frags)]
            c = hit if frags else c
        return c[0] if len(c) == 1 else None

    def resent(x):  # 2 Nephi run: auditors wrote the verse number in "sent" (2 Ne 21 "1 9 of" = verse 1, token 9).
        # Only for a malformed key naming no verse whose (sent, id, form) finds no token at all: read sent as the verse,
        # and take the token only if (id, form) is unique in that verse; sent is corrected to the token's own.
        if ok.match(x["case"]):  # g2 run (Alma 4, auditor B): a well-formed key whose "sent" is its own verse number
            if x["case"] in idx[(x["sent"], x["id"], x["form"])] or x["case"] != f"{book} {ch}:{x['sent']}":
                return x
            s = byv.get((x["case"], x["id"], x["form"]), [])
            return dict(x, sent=s[0]) if len(s) == 1 else x
        if idx[(x["sent"], x["id"], x["form"])]:
            return x
        m = re.search(rf"(?:^|\D){ch}:(\d+)\b", x["case"])
        if m:  # g1 run (Mosiah 14, auditor B): a label naming its verse, with a "sent" no sentence of the chapter has
            v = f"{book} {ch}:{m.group(1)}"  # take the token only if (id, form) is unique in the named verse
            s = byv.get((v, x["id"], x["form"]), [])
            return dict(x, case=v, sent=s[0]) if len(s) == 1 else x
        v = f"{book} {ch}:{x['sent']}"
        s = byv.get((v, x["id"], x["form"]), [])
        return dict(x, case=v, sent=s[0]) if len(s) == 1 else x
    fix.resent = resent
    return fix


def rk(fx, x):
    y = fx.resent(x)
    k = fx(y)
    return dict(y, case=k) if k else None


def main(run, out):
    data = json.loads(Path(run).read_text(encoding="utf-8"))
    book, ch = data[0]["chapter"].split()
    fx = resolver(book, ch)  # calibration: a real token resolves to itself; a malformed copy resolves; a stranger does not
    t0 = json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8"))[0]
    assert fx(t0) == t0["case"], "calibration: a well-formed key did not resolve to itself"
    assert fx(dict(t0, case=f"{book} {ch}:{t0['case'].split(':')[1]} s0")) == t0["case"], "calibration: malformed copy unresolved"
    assert fx(dict(t0, form=t0["form"] + "#")) is None, "calibration: a token not in the chapter resolved"
    # quote tie-break on a synthetic chapter: 'of' at (0, 2) in two verses; a quote unique to one resolves, a shared one does not
    syn = [{"case": f"x 1:{v}", "sent": 0, "id": i, "form": f} for v, ws in ((1, "out of Egypt"), (2, "out of Zion")) for i, f in enumerate(ws.split(), 1)]
    fs = resolver("x", "1", syn)
    assert fs({"case": "out-of fixed", "sent": 0, "id": 2, "form": "of", "reason": "'out of Zion' is a fixed pair"}) == "x 1:2", "calibration: unique quote unresolved"
    assert fs({"case": "out-of fixed", "sent": 0, "id": 2, "form": "of", "reason": "'out of' x"}) is None, "calibration: short quote resolved"
    assert fs({"case": "out-of fixed", "sent": 0, "id": 2, "form": "of", "reason": "no quote"}) is None, "calibration: no quote resolved"
    # verse-as-sent: (sent 2, id 3, Zion) finds nothing as a sentence, so it reads as verse 2 and resolves with sent 0
    assert rk(fs, {"case": "label", "sent": 2, "id": 3, "form": "Zion", "reason": ""}) == {"case": "x 1:2", "sent": 0, "id": 3, "form": "Zion", "reason": ""}, "calibration: verse-as-sent unresolved"
    assert rk(fs, {"case": "label", "sent": 3, "id": 3, "form": "Zion", "reason": ""}) is None, "calibration: verse-as-sent resolved a verse without the token"
    assert rk(fs, {"case": "label", "sent": 0, "id": 3, "form": "Zion", "reason": ""}) == {"case": "x 1:2", "sent": 0, "id": 3, "form": "Zion", "reason": ""}, "calibration: a real sentence key changed"
    assert rk(fs, {"case": "x 1:2", "sent": 2, "id": 3, "form": "Zion", "reason": ""}) == {"case": "x 1:2", "sent": 0, "id": 3, "form": "Zion", "reason": ""}, "calibration: well-formed key with verse-as-sent unresolved"
    assert rk(fs, {"case": "x 1:2", "sent": 5, "id": 3, "form": "Zion", "reason": ""}) is None, "calibration: well-formed key with a wrong sent resolved"
    # label naming its verse with a sentence number no sentence has: resolves in the named verse only
    assert rk(fs, {"case": "x 1:2 pair", "sent": 7, "id": 3, "form": "Zion", "reason": ""}) == {"case": "x 1:2", "sent": 0, "id": 3, "form": "Zion", "reason": ""}, "calibration: verse-named label with a bad sent unresolved"
    assert rk(fs, {"case": "x 1:1 pair", "sent": 7, "id": 3, "form": "Zion", "reason": ""}) is None, "calibration: verse-named label resolved in a verse without the token"
    f2 = resolver("x", "1",[{"case": "x 1:1", "sent": 0, "id": 1, "form": "Zion"}, {"case": "x 1:2", "sent": 1, "id": 1, "form": "Zion"}])
    assert rk(f2, {"case": "label", "sent": 1, "id": 1, "form": "Zion", "reason": ""}) is None, "calibration: sentence-vs-verse ambiguity resolved"
    unresolved, conflicts, total, newly, moved = [], [], 0, 0, 0
    for r in data:
        fx = resolver(*r["chapter"].split())
        for w in "AB":
            keep = []
            for f in r[f"{w}_findings"] or []:
                y = rk(fx, f)
                total += y is None or (y["case"], y["sent"]) != (f["case"], f["sent"])
                (keep.append(y) if y else unresolved.append((r["chapter"], w, f["case"], f["sent"], f["id"], f["form"])))
            r[f"{w}_findings"] = keep
        key = lambda f: (f["case"], f["sent"], f["id"])
        am, bm = {key(f): f for f in r["A_findings"]}, {key(f): f for f in r["B_findings"]}
        pick = lambda f: {k: f.get(k) for k in (*F3, "reason")}
        r["agreed"] = [{"case": k[0], "sent": k[1], "id": k[2], "form": am[k]["form"], "A": pick(am[k]), "B": pick(bm[k])} for k in am if k in bm]
        r["splits"] = [dict(f, by=w) for w, m, o in (("A", am, bm), ("B", bm, am)) for k, f in m.items() if k not in o]
        ak = {key(a) for a in r["agreed"]}
        groups = defaultdict(list)
        for x in r["rulings"] or []:
            y = rk(fx, x)
            if y is None:
                unresolved.append((r["chapter"], "ruling", x["case"], x["sent"], x["id"], x["form"])); continue
            newly += x.get("flagged_by") == "one" and key(y) in ak
            groups[key(y)].append(y)
        # a re-keyed ruling on a planted decoy (adjudicator mis-keyed it) goes back to decoy_rulings for the decoy check
        dks = {key(d) for d in r.get("decoys") or []}
        for k in [k for k in groups if k in dks and k not in ak and k not in {key(s) for s in r["splits"]}]:
            r["decoy_rulings"] = (r.get("decoy_rulings") or []) + groups.pop(k)
            moved += 1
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
          f"{newly} rulings made under the one-auditor bar on tokens both auditors flagged; {moved} re-keyed decoy rulings returned")
    for u in unresolved: print("  unresolved", u)
    for c in conflicts: print("  conflict", c)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
