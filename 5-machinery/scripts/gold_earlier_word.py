"""Earlier word for the gold-study back end: every message Stan typed that names a Book of Mormon verse.

    py -3 -I gold_earlier_word.py --gold <private gold-study folder> <session.jsonl> [<session.jsonl> ...]

Writes <gold>/backend/earlier-atu-method.json in the page's format (build plan "Back end", atu-method 82a41d6). Read by the page (after the verse
is committed) and by the ledger. Stan's words only: a user record with turnOrigin "human" (or, in older records with
no turnOrigin, a non-meta user record that is not a tool result or a relayed wrapper), and queue-operation enqueues
(mid-turn typing). Relayed peer messages, subagent reports (<agent-message), task notifications, tool results and
compaction summaries are never his words. IDE-attached text is stripped. A pasted block is never his word: its verses
are kept as a pointer (session + line) under the label "you pasted", without its text.

Blinding (w304): verses of an unscored test chapter (split "test" in the state file and no whole score file, per
gold_snapshot.scored) are left out entirely; they return when the chapter is scored.

Privacy: refuses an output folder inside any git repository (the file holds Stan's verbatim words).

Calibration (refuses to write unless all pass, on the sessions given):
  must-find: Stan's readers-bofm message of 2026-12-13 ~22:57Z naming Moroni 8:30;
  must-not:  atu-method's relayed pairs question in the wiki session; the relayed subagent report at readers-bofm
             line 102095;
  paste:     readers-bofm line 143395 (a message whose verses are all inside a pasted block) names no verse in his
             typed words and many inside the pasted block.
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gold_snapshot import scored  # noqa: E402  (one definition of "scored" for every gold script)

BOOKS = [
    (r"1\s*ne(?:phi)?", "1 Ne"), (r"2\s*ne(?:phi)?", "2 Ne"), (r"3\s*ne(?:phi)?", "3 Ne"), (r"4\s*ne(?:phi)?", "4 Ne"),
    (r"jacob", "Jacob"), (r"enos", "Enos"), (r"jarom", "Jarom"), (r"omni", "Omni"),
    (r"(?:w\.?\s*of\s*m\.?|words\s+of\s+mormon|wom)", "W of M"), (r"mosiah", "Mosiah"), (r"alma", "Alma"),
    (r"hel(?:aman)?", "Hel"), (r"mormon", "Mormon"), (r"ether", "Ether"), (r"moro(?:ni)?", "Moroni"),
]
REF = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(b for b, _ in BOOKS) + r")\.?\s*(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*(\d{1,3}))?",
                 re.I)
CANON = [(re.compile(r"^" + b + r"$", re.I), c) for b, c in BOOKS]
WRAPPERS = ("<agent-message", "<cross-session-message", "Another Claude session sent a message", "<task-notification", "[Subagent hand-back]",
            "This session is being continued", "<local-command", "<command-name>", "[SYSTEM NOTIFICATION")
STRIP = re.compile(r"<(ide_opened_file|ide_selection|system-reminder)>.*?</\1>", re.S)
PASTE = re.compile(r"<pasted_content[^>]*>.*?</pasted_content[^>]*>", re.S)


def canon(book):
    b = re.sub(r"\s+", " ", book.strip().rstrip("."))
    for rx, c in CANON:
        if rx.match(b):
            return c
    return None


def refs_in(text):
    out = []
    for m in REF.finditer(text):
        b = canon(m.group(1))
        if b == "Mormon" and re.search(r"book\s+of\s*$", text[:m.start()], re.I):
            continue
        a, z = int(m.group(3)), int(m.group(4) or m.group(3))
        if b and 0 < a <= z < a + 40:
            out += [f"{b} {m.group(2)}:{v}" for v in range(a, z + 1)]
    return list(dict.fromkeys(out))


def stan_text(d):
    """Return Stan's typed text from a record, or None."""
    t = d.get("type")
    if t == "queue-operation":
        if d.get("operation") != "enqueue" or not isinstance(d.get("content"), str):
            return None
        txt = d["content"]
    elif t == "user":
        if d.get("isMeta") or d.get("isSidechain") or d.get("isCompactSummary"):
            return None
        to = d.get("turnOrigin")
        if to is not None and to != "human":
            return None
        if d.get("promptSource") == "system":
            return None
        c = (d.get("message") or {}).get("content")
        if isinstance(c, str):
            txt = c
        elif isinstance(c, list):
            if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
                return None
            txt = "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
        else:
            return None
    else:
        return None
    if txt.lstrip().startswith(WRAPPERS) or any(w in txt[:400] for w in WRAPPERS):
        return None
    txt = STRIP.sub("", txt).strip()
    return txt or None


def harvest(path):
    sess = Path(path).stem
    seen, out = set(), []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if '"user"' not in line[:400] and "queue-operation" not in line[:200]:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            txt = stan_text(d)
            if not txt:
                continue
            typed = PASTE.sub(" [pasted] ", txt)
            pasted = [m.group(0) for m in PASTE.finditer(txt)]
            rs = refs_in(typed)
            prs = [r for b in pasted for r in refs_in(b) if r not in rs]
            if not rs and not prs:
                continue
            key = (txt[:300], (d.get("timestamp") or "")[:16])
            if key in seen:
                continue
            seen.add(key)
            # Stan's typed words are kept; a pasted block is kept as a pointer only (session + line), never as his word
            out.append({"refs": rs, "pasted_refs": prs, "session": sess, "project": Path(path).parent.name, "line": n,
                        "t": d.get("timestamp"), "text": typed.strip(), "pasted_blocks": len(pasted)})
    return out


def calibrate(recs, paths):
    names = " ".join(str(p) for p in paths)
    ok = True
    if "readers-bofm" in names:
        hit = [r for r in recs if "readers-bofm" in r["project"] and "Moroni 8:30" in r["refs"]
               and (r["t"] or "").startswith("2026-12-13T22:5")]
        print(f"calibration must-find (readers-bofm, Moroni 8:30, 2026-12-13 22:5x): {len(hit)} record(s)")
        ok &= bool(hit)
    if "atu-nlp-wiki" in names:
        bad = [r for r in recs if "unconnected pair" in r["text"].lower() and "atu-method" in r["text"]]
        print(f"calibration must-not (relayed atu-method pairs question in the wiki): {len(bad)} record(s)")
        ok &= not bad
    if "readers-bofm" in names:
        bad = [r for r in recs if "readers-bofm" in r["project"] and r["line"] == 102095]
        print(f"calibration must-not (relayed subagent report, readers-bofm line 102095): {len(bad)} record(s)")
        ok &= not bad
    if "readers-bofm" in names:
        p = [r for r in recs if "readers-bofm" in r["project"] and r["line"] == 143395]
        good = bool(p) and not p[0]["refs"] and len(p[0]["pasted_refs"]) > 20
        print(f"calibration paste (readers-bofm line 143395: typed refs 0, pasted refs >20): {'pass' if good else 'FAIL'}")
        ok &= good
    return ok


def in_repo(path):
    p = Path(path).resolve()
    while p != p.parent:
        if (p / ".git").exists():
            return p
        p = p.parent
    return None


if __name__ == "__main__":
    import time
    args = sys.argv[1:]
    cfg_p = Path.home() / ".gold-study.json"
    cfg = json.loads(cfg_p.read_text(encoding="utf-8")) if cfg_p.exists() else {}
    if len(args) >= 3 and args[0] == "--gold":
        gold, paths = Path(args[1]), args[2:]
    elif not args and cfg.get("gold") and cfg.get("projects"):   # no arguments: every session record in the
        gold = Path(cfg["gold"])                                   # configured project folders
        paths = [str(f) for d in cfg["projects"] for f in sorted(Path(d).glob("*.jsonl"))]
    else:
        sys.exit(__doc__)
    if in_repo(gold):
        sys.exit(f"refusing: {gold} is inside a git repository; earlier word holds Stan's verbatim words")
    S = json.loads((gold / "gold-study-state.json").read_text(encoding="utf-8"))
    sealed = {ch for ch, sp in (S.get("split") or {}).items() if sp == "test" and not scored(gold, ch)}
    recs = []
    for p in paths:
        r = harvest(p)
        print(f"{Path(p).parent.name}/{Path(p).name}: {len(r)} records")
        recs += r
    if not calibrate(recs, paths):
        sys.exit("calibration failed; nothing written")
    # The page's format (wiki 47029bf): {writer, version, data: {ref: [{kind, text, src}]}}, kind one of
    # "your-words" | "ruled-class" | "delegated". A pasted block is none of these, so its verses go under
    # "pointers" (session + line only), which the page does not read and the ledger does.
    data, pointers, held = {}, {}, 0
    for r in sorted(recs, key=lambda r: r["t"] or ""):
        src = re.sub(r"^[A-Za-z]--Users-[^-]+-(repos|work)-", "", r["project"]) +             f" session, {(r['t'] or '')[:10]}, line {r['line']}"
        for ref in r["refs"]:
            if ref.rsplit(":", 1)[0] in sealed:
                held += 1; continue
            data.setdefault(ref, []).append({"kind": "your-words", "text": r["text"], "src": src})
        for ref in r["pasted_refs"]:
            if ref.rsplit(":", 1)[0] in sealed:
                held += 1; continue
            pointers.setdefault(ref, []).append({"kind": "you-pasted", "src": src})
    out = {"writer": "atu-method gold_earlier_word.py", "written": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "version": __import__("hashlib").sha256(json.dumps([data, pointers], sort_keys=True).encode()).hexdigest()[:12],
           "data": data, "pointers": pointers}
    dst = gold / "backend" / "earlier-atu-method.json"; dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(".tmp-earlier-atu-method"); tmp.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    __import__("os").replace(tmp, dst)
    verses = {**pointers, **data}
    yw = len(data)
    print(f"wrote {dst}: {len(verses)} verses ({yw} with your words); {held} entries held for unscored test chapters")
