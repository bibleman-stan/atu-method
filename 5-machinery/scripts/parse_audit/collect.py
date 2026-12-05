"""Parse audit step 3: turn a run's confirmed rulings into a61-format overlay entries, gated for tree validity.

    python -I collect.py <run.json> <out.json>

Each entry: {"case","sent","id","form","head","deprel","upos","old":{head,deprel,upos},"stan","reason","ud_quote"}.
A verse whose confirmed changes, applied together to the extracted parse, leave an invalid tree (not exactly one
root per sentence, a cycle, a head outside the sentence) keeps none of its changes and is listed as failed.
Calibrated in-script: the gate must reject a planted cycle and accept the parse as extracted.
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


def main(run, out):
    data = json.loads(Path(run).read_text(encoding="utf-8"))
    entries, failed = [], []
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
        rul = defaultdict(list)
        for x in r["rulings"] or []:
            if x["verdict"] == "confirm":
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
                           "reason": x.get("reason", ""), "ud_quote": x.get("ud_quote", "")})
            if valid(vt):
                entries.extend(es)
            else:
                failed.append((case, len(es), "tree gate"))
    Path(out).write_text(json.dumps({"entries": entries, "failed": failed}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{out}: {len(entries)} corrections kept; {len(failed)} failed: {failed}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
