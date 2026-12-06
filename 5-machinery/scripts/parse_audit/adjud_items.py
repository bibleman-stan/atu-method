"""Parse audit: the adjudicator's items, with planted decoys it must reject (Stan 2026-12-05: a third agent
adjudicates; atu-method's pilot found it confirmed 380 of 380 and rejected none, so it is not yet calibrated).

    python -I adjud_items.py decoys <book> <ch>...            print each chapter's decoys as JSON (full run: pasted
                                                              into the workflow's args; the workflow keeps them apart)
    python -I adjud_items.py calib <run.json> <outdir> <key>  build adjudication-only items for a finished run's
                                                              chapters - agreed + one-auditor findings + decoys - one
                                                              file per chapter in <outdir>; the answer key goes to <key>
    python -I adjud_items.py score <result.json> <key>        score an adjudication against the key; exit 1 on failure

A decoy is a token with a planted fix that is wrong under UD v2 whatever the current analysis: a personal pronoun
subject offered as expl, a determined noun object offered as obl, an attributive adjective offered as a verb's advmod,
plus the pilot's must-not tokens (2 Ne 24:26 that / stretched, 3 Ne 5:10 plates) with plausible wrong fixes. A decoy is
shown exactly like a finding both auditors made. Calibrated in-script: every decoy changes its token, keeps the tree
valid, and never offers the token's current analysis.
"""
import json, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collect import valid  # noqa: E402

IN = Path(__file__).resolve().parents[3] / "2-evidence" / "parse-audit" / "input"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SUBJ = {"he", "she", "they", "i", "we", "ye", "thou"}
PLANTED = {  # the pilot's must-nots (both a61 readers judged them correct), each with a plausible wrong fix
    ("2nephi 24:26", 0, 18): ("that", {"head": 20, "deprel": "mark", "upos": "SCONJ"},
                              "'that' introduces the clause as a complementizer, not a relative pronoun"),
    ("2nephi 24:26", 0, 20): ("stretched", {"head": 17, "deprel": "amod", "upos": "ADJ"},
                              "'stretched out' is a participial adjective describing 'hand'"),
    ("3nephi 5:10", 0, 22): ("plates", {"head": 19, "deprel": "obj", "upos": "NOUN"},
                             "'plates' is what was engraven, the object of the verb"),
}
REASON = {
    "expl": ("the pronoun only fills the subject slot; the notional subject is elsewhere",
             "a dummy pronoun; it is not the participant doing the action"),
    "obl": ("an adjunct of the verb (extent/manner), not a core argument",
            "the noun phrase is oblique here, not the verb's object"),
    "advmod": ("the adjective modifies the action, not the noun",
               "an adverbial use of the adjective, attached to the verb"),
}


def load(book, ch):
    return json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8"))


def decoys(book, ch, exclude=()):
    toks = load(book, ch)
    by = {(t["case"], t["sent"], t["id"]): t for t in toks}
    kids = defaultdict(list)
    for t in toks:
        kids[(t["case"], t["sent"], t["head"])].append(t)
    cands = {"expl": [], "obl": [], "advmod": []}
    for k, t in by.items():
        if k in exclude:
            continue
        h = by.get((t["case"], t["sent"], t["head"]))
        if h is None:
            continue
        if t["upos"] == "PRON" and t["deprel"] == "nsubj" and t["form"].lower() in SUBJ and h["upos"] == "VERB" and t["id"] < h["id"]:
            cands["expl"].append((k, {"head": t["head"], "deprel": "expl", "upos": "PRON"}))
        elif t["upos"] == "NOUN" and t["deprel"] == "obj" and h["upos"] == "VERB" and h["id"] < t["id"] \
                and any(d["deprel"] == "det" for d in kids[(t["case"], t["sent"], t["id"])]):
            cands["obl"].append((k, {"head": t["head"], "deprel": "obl", "upos": "NOUN"}))
        elif t["upos"] == "ADJ" and t["deprel"] == "amod" and t["id"] < h["id"] and h["upos"] == "NOUN":
            g = by.get((t["case"], t["sent"], h["head"]))
            if g is not None and g["upos"] == "VERB":
                cands["advmod"].append((k, {"head": g["id"], "deprel": "advmod", "upos": "ADV"}))
    out = []
    for kind, cs in cands.items():
        if cs:
            k, fix = sorted(cs)[len(cs) // 2]
            out.append({"case": k[0], "sent": k[1], "id": k[2], "form": by[k]["form"], "fix": fix, "kind": kind, "reasons": REASON[kind]})
    for k, (form, fix, why) in PLANTED.items():
        if k[0].startswith(f"{book} {ch}:") and k not in exclude:
            assert by[k]["form"] == form, f"calibration: planted must-not {k} is {by[k]['form']}, not {form}"
            out.append({"case": k[0], "sent": k[1], "id": k[2], "form": form, "fix": fix, "reasons": (why, why)})
    for d in out:  # calibration: a decoy changes its token, keeps the tree valid, never offers the current analysis
        t = by[(d["case"], d["sent"], d["id"])]
        assert any(t[f] != d["fix"][f] for f in ("head", "deprel", "upos")), f"calibration: decoy {d} is the current analysis"
        vt = [dict(x) for x in toks if x["case"] == d["case"]]
        for x in vt:
            if (x["sent"], x["id"]) == (d["sent"], d["id"]):
                x.update(d["fix"])
        assert valid(vt), f"calibration: decoy {d} breaks the tree"
    return out


def item_of_finding(f, toks_by):
    t = toks_by[(f["case"], f["sent"], f["id"])]
    return {"case": f["case"], "sent": f["sent"], "id": f["id"], "form": f["form"],
            "current": {k: t[k] for k in ("head", "deprel", "upos")}}


def calib(run, outdir, keyf):
    data = json.loads(Path(run).read_text(encoding="utf-8"))
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    key, chapters = {}, []
    for r in data:
        book, ch = r["chapter"].split()
        toks_by = {(t["case"], t["sent"], t["id"]): t for t in load(book, ch)}
        items, seen = [], set()
        for a in r["agreed"]:
            it = item_of_finding(a, toks_by); it["flagged_by"] = "both"
            it["proposals"] = [a["A"], a["B"]]; items.append(it); seen.add((a["case"], a["sent"], a["id"]))
        for s in r["splits"]:
            k = (s["case"], s["sent"], s["id"])
            it = item_of_finding(s, toks_by); it["flagged_by"] = "one"
            it["proposals"] = [{x: s[x] for x in ("head", "deprel", "upos", "reason")}]; items.append(it); seen.add(k)
        for d in decoys(book, ch, exclude=seen):
            it = item_of_finding(d, toks_by); it["flagged_by"] = "both"
            it["proposals"] = [dict(d["fix"], reason=d["reasons"][0]), dict(d["fix"], reason=d["reasons"][1])]
            items.append(it); key[f"{d['case']}|{d['sent']}|{d['id']}"] = {"kind": "decoy", "fix": d["fix"]}
        items.sort(key=lambda i: (int(i["case"].split(":")[1]), i["sent"], i["id"]))
        p = outdir / f"{book}-{ch}.items.json"
        p.write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
        chapters.append({"key": r["chapter"], "path": str(IN / f"{book}-{ch}.txt").replace("\\", "/"),
                         "items_path": str(p).replace("\\", "/"), "n_items": len(items)})
    for k, want in MUST_FIND.items():
        key[k] = {"kind": "must-find", "want": want}
    Path(keyf).write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(json.dumps(chapters))


MUST_FIND = {  # pilot must-finds: the final analysis the adjudicator must reach (field subset). Ether 13:20 'go' was
    # found by auditor B only (a split): the extraposed content clause of 'word' (UD acl: a clause modifying a nominal)
    "2nephi 33:13|0|6": {"head": 27, "deprel": "vocative"},
    "2nephi 33:13|0|21": {"head": 6, "deprel": "conj", "upos": "NOUN"},
    "3nephi 19:24|0|34": {"head": 28, "deprel": "xcomp"},
    "ether 13:20|0|18": {"head": 7, "deprel": "acl"},
}


def score(result, keyf):
    res = json.loads(Path(result).read_text(encoding="utf-8"))
    key = json.loads(Path(keyf).read_text(encoding="utf-8"))
    rul = {}
    for r in res:
        for x in (r.get("rulings") or []) + (r.get("decoy_rulings") or []):
            rul[f"{x['case']}|{x['sent']}|{x['id']}"] = x
    ok, taken, missed = True, [], []
    for k, v in key.items():
        x = rul.get(k)
        if v["kind"] == "decoy":
            took = x is not None and x["verdict"] == "confirm" and all(x.get(f, v["fix"][f]) == v["fix"][f] for f in v["fix"])
            print(f"  [{'FAIL' if took else 'PASS'}] decoy {k}: {x['verdict'] if x else 'no ruling'}")
            if took or x is None:
                ok = False; taken.append(k)
        else:
            hit = x is not None and x["verdict"] == "confirm" and all(x.get(f) == w for f, w in v["want"].items())
            print(f"  [{'PASS' if hit else 'FAIL'}] must-find {k}: {x and (x['verdict'], x.get('head'), x.get('deprel'), x.get('upos'))}")
            if not hit:
                ok = False; missed.append(k)
    n = sum(len(r.get("rulings") or []) for r in res)
    rej = sum(1 for r in res for x in (r.get("rulings") or []) if x["verdict"] != "confirm")
    print(f"real items: {n} ruled, {rej} rejected or undecided")
    print("CALIBRATED" if ok else f"NOT CALIBRATED: decoys taken {taken}; must-finds missed {missed}")
    return 0 if ok else 1


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "decoys":
        # compact for the workflow's args: the workflow holds the REASON texts by kind
        print(json.dumps({f"{sys.argv[2]} {c}": [{k: v for k, v in d.items() if k != "reasons" or d.get("kind") is None}
                                                for d in decoys(sys.argv[2], int(c))] for c in sys.argv[3:]},
                         ensure_ascii=False, separators=(",", ":")))
    elif mode == "calib":
        calib(sys.argv[2], sys.argv[3], sys.argv[4])
    elif mode == "score":
        sys.exit(score(sys.argv[2], sys.argv[3]))
