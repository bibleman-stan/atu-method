"""The gold-study ledger: one private page with Stan's line readings, per chapter and verse (build plan "Back end").

    py -3 -I gold_ledger.py --gold <private gold-study folder> --history <local history folder> --data <page data folder>

Runs gold_snapshot.py first and refuses to run if it fails, so every read is also a snapshot. Reads only the history's
open state (sealed test chapters are never read), the page's data files (words and the published breaks), and
backend/earlier-*.json. Writes <gold>/ledger.md (private; refuses a folder inside a git repository).

Per chapter: split, verses committed, and whether it binds (w314: a dev chapter when frozen; a test chapter after its
one score, w304 (1)(a)). Binding marks come only from the frozen copy (S.sections[ch].verses); a later revision is
shown as NOT binding. Records still mid-revision are marked. Per committed verse: the lines (unsure gaps shown as
" ? ", lines marked "awaits more" flagged), the reason, the note, the difference from the published lines, and the
earlier word (shown only for committed verses). The comparison is to the PUBLISHED text until the raw engine file
exists (build plan l.26).

Calibration (refuses to write if it fails): a planted mark in a test chapter with no score file must not appear in the
output, and a planted dev mark must.
"""
import json, re, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from gold_snapshot import split_state, local_config, retest_pending, withhold  # noqa: E402

BOOK_ORDER = ["1 Ne", "2 Ne", "Jacob", "Enos", "Jarom", "Omni", "W of M", "Mosiah", "Alma", "Hel", "3 Ne", "4 Ne",
              "Mormon", "Ether", "Moroni"]


def chapter_of(ref):
    return ref.rsplit(":", 1)[0]


def ch_key(ch):
    b, n = ch.rsplit(" ", 1)
    return (BOOK_ORDER.index(b) if b in BOOK_ORDER else 99, int(n))


def v_key(ref):
    return ch_key(chapter_of(ref)) + (int(ref.rsplit(":", 1)[1]),)


def load_data(folder):
    data = {}
    for f in sorted(Path(folder).glob("data-*.js")):
        m = re.search(r"(?:=|\(\.\.\.)\s*(\[.*\])", f.read_text(encoding="utf-8"), re.S)
        for v in json.loads(m.group(1)):
            data[v["ref"]] = v
    return data


def lines(words, marks, complete):
    out, cur = [], []
    for k, w in enumerate(words):
        x = marks.get(str(k))
        if k > 0 and x == "b":
            out.append(cur); cur = []
        elif k > 0 and x == "u":
            cur.append("?")
        cur.append(w)
    out.append(cur)
    return [("(awaits more) " if (complete or {}).get(str(j)) == "n" else "") + " ".join(l) for j, l in enumerate(out)]


def render(S, data, early, scored_chs):
    out = ["# Gold study ledger (private)", "",
           f"Written {time.strftime('%Y-%m-%d %H:%M')}. Binding (w314): a dev chapter when frozen; a test chapter after its "
           "one score. Compared with the published lines until the raw engine file exists.", ""]
    chs = sorted({chapter_of(r) for r in data} | set((S.get("split") or {}).keys()), key=ch_key)
    out += ["| Chapter | Split | Committed | Binds |", "|---|---|---|---|"]
    detail = []
    pending = retest_pending(S)     # w304 (2)(a): a draw awaiting Stan's blind retest is never shown (added 2026-12-15:
                                    # this builder alone did not withhold; the SUBJ_TITLE lens read 1 Ne 2:13 here)
    for ch in chs:
        split = (S.get("split") or {}).get(ch, "not opened")
        refs = sorted([r for r in data if chapter_of(r) == ch], key=v_key)
        recs = {r: S.get("verses", {}).get(r) for r in refs}
        done = sum(1 for r in recs.values() if r and r.get("committed"))
        sec = (S.get("sections") or {}).get(ch)
        if split == "test" and ch not in scored_chs:
            out.append(f"| {ch} | test | sealed until scored | no |"); continue
        binds = f"yes (frozen v{sec.get('version')})" if sec else "no (not frozen)"
        out.append(f"| {ch} | {split} | {done}/{len(refs)} | {binds} |")
        if not done:
            continue
        detail += ["", f"## {ch}", ""]
        for ref in refs:
            r = recs.get(ref)
            if not r or not r.get("committed"):
                continue
            if ref in pending:
                detail.append(f"**{ref}** (withheld until your blind retest, w304 (2)(a))")
                continue
            v = data[ref]
            frozen = (sec or {}).get("verses", {}).get(ref)
            cur = r.get("revised") or r.get("blind") or {}
            m = frozen if frozen is not None else cur
            tags = []
            if frozen is not None and frozen != cur:
                tags.append("REVISED AFTER FREEZE - the revision does not bind")
            if r.get("revising"):
                tags.append("mid-revision")
            if r.get("revised"):
                tags.append("revised" + (f": {r.get('reason')}" if r.get("reason") else ""))
            detail.append(f"**{ref}**" + (f" ({'; '.join(tags)})" if tags else ""))
            detail += ["    " + l for l in lines(v["words"], m, r.get("complete"))]
            pub = {str(k) for k in v["reader"]}
            mine = {k for k, x in m.items() if x == "b"}; uns = {k for k, x in m.items() if x == "u"}
            w = v["words"]
            diff = [f"+break before '{w[int(k)]}'" for k in sorted(mine - pub, key=int)] + \
                   [f"-break before '{w[int(k)]}'" for k in sorted(pub - mine - uns, key=int)]
            if diff:
                detail.append("  - vs published: " + "; ".join(diff))
            if r.get("note"):
                detail.append(f"  - note: {withhold(r['note'], pending)}")
            for e in early.get(ref, []):
                label = {"your-words": "your words", "ruled-class": "ruled class", "delegated": "delegated (Claude's)",
                         "you-pasted": "you pasted"}.get(e.get("kind"), e.get("kind"))
                txt = withhold(re.sub(r"\s+", " ", e.get("text") or "")[:400], pending)
                detail.append(f"  - earlier, {label} ({e.get('src', '')})" + (f': "{txt}"' if txt else ""))
    return "\n".join(out + detail) + "\n"


def calibrate():
    S = {"split": {"1 Ne 1": "dev", "1 Ne 2": "test"},
         "verses": {"1 Ne 1:1": {"committed": True, "blind": {"2": "b"}, "note": "DEVNOTE"},
                    "1 Ne 2:1": {"committed": True, "blind": {"3": "b"}, "note": "TESTNOTE"}}}
    data = {"1 Ne 1:1": {"ref": "1 Ne 1:1", "words": ["a", "b", "DEVWORD", "d"], "reader": []},
            "1 Ne 2:1": {"ref": "1 Ne 2:1", "words": ["a", "b", "c", "TESTWORD"], "reader": []}}
    with tempfile.TemporaryDirectory() as td:
        O, _, _ = split_state(S, td)
    txt = render(O, data, {"1 Ne 2:1": [{"kind": "your-words", "src": "x", "text": "TESTEARLY"}],
                           "1 Ne 1:1": [{"kind": "your-words", "src": "x", "text": "DEVEARLY"}]}, set())
    ok = "DEVNOTE" in txt and "DEVWORD" in txt and "DEVEARLY" in txt and "TESTNOTE" not in txt \
        and "TESTWORD" not in txt and "TESTEARLY" not in txt
    S2 = {"split": {"1 Ne 1": "dev"}, "retest": [{"ref": "1 Ne 1:1", "done": False}],
          "verses": {"1 Ne 1:1": {"committed": True, "blind": {"2": "b"}}, "1 Ne 1:2": {"committed": True, "blind": {"1": "b"}}}}
    d2 = {"1 Ne 1:1": {"ref": "1 Ne 1:1", "words": ["a", "b", "PENDWORD", "d"], "reader": []},
          "1 Ne 1:2": {"ref": "1 Ne 1:2", "words": ["a", "SHOWWORD", "c"], "reader": []}}
    t2 = render(S2, d2, {}, set())
    ok = ok and "PENDWORD" not in t2 and "withheld until your blind retest" in t2 and "SHOWWORD" in t2   # must-not / must-find
    print(f"calibration (test mark absent without a score file; dev mark present; a pending retest draw withheld): {'pass' if ok else 'FAIL'}")
    return ok


def main():
    import argparse
    ap = argparse.ArgumentParser()
    cfg = local_config()
    ap.add_argument("--gold", default=cfg.get("gold")); ap.add_argument("--history", default=cfg.get("history"))
    ap.add_argument("--data", default=cfg.get("data"))
    a = ap.parse_args()
    if not (a.gold and a.history and a.data):
        sys.exit("give --gold, --history and --data, or put them in ~/.gold-study.json")
    gold = Path(a.gold).resolve()
    p = gold
    while p != p.parent:
        if (p / ".git").exists():
            sys.exit(f"refusing: {gold} is inside a git repository")
        p = p.parent
    if not calibrate():
        sys.exit("calibration failed; nothing written")
    r = subprocess.run([sys.executable, "-I", str(HERE / "gold_snapshot.py"), "--gold", a.gold, "--history", a.history])
    if r.returncode:
        sys.exit("refusing: the snapshot failed, so the ledger would not match the history")
    S = json.loads((Path(a.history) / "open" / "state.json").read_text(encoding="utf-8"))
    early = {}
    for ef in sorted((gold / "backend").glob("earlier-*.json")):    # page format: {writer, version, data, pointers?}
        j = json.loads(ef.read_text(encoding="utf-8"))
        for part in (j.get("data", j), j.get("pointers", {})):
            for ref, es in part.items():
                early.setdefault(ref, []).extend(es)
    from gold_snapshot import scored
    scored_chs = {ch for ch in (S.get("split") or {}) if scored(gold, ch)}
    txt = render(S, load_data(a.data), early, scored_chs)
    (gold / "ledger.md").write_text(txt, encoding="utf-8")
    print(f"wrote {gold / 'ledger.md'} ({len(txt.splitlines())} lines)")


if __name__ == "__main__":
    main()
