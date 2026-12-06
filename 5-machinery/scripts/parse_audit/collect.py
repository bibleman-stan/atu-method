"""Parse audit step 3: turn a run's confirmed rulings into a61-format overlay entries, gated for tree validity.

    python -I collect.py <run.json> <out.json>

Each entry: {"case","sent","id","form","head","deprel","upos","old":{head,deprel,upos},"stan","single","reason","ud_quote"};
"single" marks a finding only one auditor made. Decoy rulings arrive apart (decoy_rulings) and are never read here.
A verse whose confirmed changes, applied together to the extracted parse, leave an invalid tree (not exactly one
root per sentence, a cycle, a head outside the sentence) keeps none of its changes and is listed as failed.
A confirmed value that neither the parse nor any auditor proposed, or one against a stated project convention,
is held in "review" and never applied. Calibrated in-script: the gate must reject a planted cycle and accept the parse
as extracted.
"""
import json, sys
from collections import defaultdict
from pathlib import Path

IN = Path(__file__).resolve().parents[3] / "2-evidence" / "parse-audit" / "input"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def valid(toks):
    by = defaultdict(dict)
    for t in toks:
        by[t["sent"]][t["id"]] = t["head"]
    for s, heads in by.items():
        if sum(1 for h in heads.values() if h == 0) != 1:
            return False
        for i in heads:
            seen, j = set(), i
            while j != 0:
                if j in seen or j not in heads:
                    return False
                seen.add(j); j = heads[j]
    return True


def convention_breach(x, t0):
    """The project conventions the workflow prompts state (bofm-parse-audit, 2026-12-05): a ruling against one is held."""
    form = (x.get("form") or "").lower()
    dep = (x.get("deprel") or (t0 or {}).get("deprel") or "").split(":")[0]
    if form == "for" and (x.get("upos") == "CCONJ" or dep == "cc"):
        return "convention: causal 'for' is SCONJ / mark"
    if form in ("neither", "nor") and dep not in ("cc", "fixed") and x.get("upos") in (None, "CCONJ"):
        return "convention: neither / nor is CCONJ / cc"
    return ""


def main(run, out):
    data = json.loads(Path(run).read_text(encoding="utf-8"))
    # calibration of the convention hold: it must catch causal For as cc and must pass For as mark
    assert convention_breach({"form": "For", "deprel": "cc", "upos": "CCONJ"}, None), "calibration: For/cc not held"
    assert not convention_breach({"form": "For", "deprel": "mark", "upos": "SCONJ"}, None), "calibration: For/mark held"
    assert not convention_breach({"form": "neither", "deprel": "cc", "upos": "CCONJ"}, None), "calibration: neither/cc held"
    entries, failed, review = [], [], []
    for r in data:
        book, ch = r["chapter"].split()
        toks = json.loads((IN / f"{book}-{ch}.json").read_text(encoding="utf-8"))
        byverse = defaultdict(list)
        for t in toks:
            byverse[t["case"]].append(dict(t))
        # calibration: the extracted parse passes; a planted cycle fails
        v0 = next(iter(byverse.values()))
        assert valid(v0), f"calibration: extracted parse of {v0[0]['case']} fails the gate"
        bad = [dict(t) for t in v0]
        a, b = bad[0], bad[1]
        if a["sent"] == b["sent"]:
            a["head"], b["head"] = b["id"], a["id"]
            assert not valid(bad), "calibration: a planted cycle passed the gate"
        # what the auditors proposed, per token: a final value in neither the parse nor any proposal is held for
        # review, never applied (calibration run 2026-12-05: 'mighty' confirmed as ADP while its reason says ADJ)
        props = defaultdict(list)
        for a in r.get("agreed") or []:
            props[(a["case"], a["sent"], a["id"])] += [a["A"], a["B"]]
        for sp in r.get("splits") or []:
            props[(sp["case"], sp["sent"], sp["id"])].append(sp)
        cur = {(t["case"], t["sent"], t["id"]): t for t in toks}
        rul = defaultdict(list)
        for x in r["rulings"] or []:
            if x["verdict"] != "confirm":
                continue
            k = (x["case"], x["sent"], x["id"])
            t0 = cur.get(k)
            nov = [f for f in ("head", "deprel", "upos") if t0 is not None and x.get(f) is not None and x[f] != t0[f]
                   and all(pp.get(f) != x[f] for pp in props[k])]
            bad = convention_breach(x, t0)
            if nov or bad:
                review.append({"case": x["case"], "sent": x["sent"], "id": x["id"], "form": x["form"],
                               "final": {f: x.get(f) for f in ("head", "deprel", "upos")},
                               "current": t0 and {f: t0[f] for f in ("head", "deprel", "upos")},
                               "proposals": [{f: pp.get(f) for f in ("head", "deprel", "upos")} for pp in props[k]],
                               "why_held": (["novel " + "/".join(nov)] if nov else []) + ([bad] if bad else []),
                               "reason": x.get("reason", "")})
                continue
            rul[x["case"]].append(x)
        for case, xs in rul.items():
            vt = [dict(t) for t in byverse[case]]
            idx = {(t["sent"], t["id"]): t for t in vt}
            es = []
            for x in xs:
                t = idx.get((x["sent"], x["id"]))
                if t is None or t["form"] != x["form"]:
                    failed.append((case, x["id"], "token mismatch")); continue
                old = {k: t[k] for k in ("head", "deprel", "upos")}
                t["head"] = x.get("head", t["head"]); t["deprel"] = x.get("deprel") or t["deprel"]; t["upos"] = x.get("upos") or t["upos"]
                es.append({"case": case, "sent": x["sent"], "id": x["id"], "form": x["form"], "head": t["head"],
                           "deprel": t["deprel"], "upos": t["upos"], "old": old, "stan": bool(x.get("stan")),
                           "single": x.get("flagged_by") == "one",
                           "reason": x.get("reason", ""), "ud_quote": x.get("ud_quote", "")})
            if valid(vt):
                entries.extend(es)
            else:
                failed.append((case, len(es), "tree gate"))
    Path(out).write_text(json.dumps({"entries": entries, "failed": failed, "review": review}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out}: {len(entries)} corrections kept; {len(review)} held for review; {len(failed)} failed: {failed}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
