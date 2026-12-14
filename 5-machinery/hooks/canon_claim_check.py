#!/usr/bin/env python3
"""Outgoing-message check: a negative claim about the canon, made without searching the canon for its subject.

m137 (Stan, 2026-12-05: "m137 approved"). Four times in a week atu-method told Stan or a sibling session what the
canon does or does not say and was wrong (4-process/lessons.md, 2026-12-02 and 2026-12-05). Standing default #7
already forbade it; no gate read messages.

What it checks, and why only this. Calibrated on the session transcript of 2026-11-30 .. 12-06 (2,715 outgoing
messages) before it was built:
  - "was framework.md read this turn" caught none of the recorded errors (each turn had read it, elsewhere);
  - "since the previous message" caught them but fired on 1,365 messages;
  - three of the four errors came AFTER reading the relevant text: a misreading, which no read-check can see.
So the check is narrow: a NEGATIVE canon claim ("not ruled anywhere", "the canon never …", "no rule covers …",
"nothing in the framework …") fires unless, in the last WINDOW transcript entries, a search or read of the
framework used a content word from the claim's own sentence. On that transcript: 12 fires, the cleft message
(the one pure recall error) among them; the two conditionals ("If no rule settles it") are now excluded.
Quoted text and HTML comments are ignored. Bypass: <!-- canon-read: FW-ID or reason -->.

Mode: BLOCKING since 2026-12-14 (m199 (a), Stan: "m199 - a", after m137's warning week, 2026-12-06 to 13, was
reviewed as not noisy). PreToolUse on SendMessage exits 2, so the message is not sent until the claim is checked
against the framework or carries the bypass; Stop returns decision "block", so the session must verify and correct
before it ends. (The warning week used PostToolUse and additionalContext; that registration is retired.)

Scope: sessions whose cwd is in atu-method (registered in atu-method/.claude/settings.json only).
NEVER BLOCKS BY ACCIDENT: any internal error -> exit 0 silently. A calibration failure -> exit 0, no report.
Self-test: python canon_claim_check.py --selftest   (must-find and must-not poles)
"""
import json
import re
import sys
from pathlib import Path

NEG = re.compile(
    r"\b(?:not|never) ruled (?:anywhere|in the (?:canon|framework))\b|\bruled nowhere\b"
    r"|\bno rule (?:covers|bars|licenses|settles|governs|says)\b|\bnothing in the (?:canon|framework)\b"
    r"|\bthe (?:canon|framework) (?:does not|doesn't|never|is silent)\b|\bnot in the (?:canon|framework)\b", re.I)
CONDITIONAL = re.compile(r"\b(?:if|unless|whether|when)\b[^.]{0,40}$|\ba line\s*$", re.I)
QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”")
FW = re.compile(r"framework", re.I)
STOP = set(("about after again against because before being between could every first framework canon which "
            "their there these those through under where whether while would should still other never nothing "
            "rules ruled anywhere doesn break breaks line lines").split())
BYPASS = "<!-- canon-read:"
WINDOW = 400
TAIL_BYTES = 8_000_000


def words(s):
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z-]{4,}", s)} - STOP


def sentence(t, i, j):
    a = max(t.rfind(". ", 0, i), t.rfind("\n", 0, i)) + 1
    ends = [k for k in (t.find(". ", j), t.find("\n", j)) if k != -1]
    return t[a:min(ends) if ends else len(t)]


def claims(text):
    """Negative canon claims in text, each with its topic words; quoted text, comments and conditionals skipped."""
    if BYPASS in text:
        return []
    t = QUOTED.sub("", re.sub(r"<!--[\s\S]*?-->", "", text)).replace("*", "")
    out = []
    for m in NEG.finditer(t):
        if CONDITIONAL.search(t[max(0, m.start() - 60):m.start()]):
            continue
        out.append((m.group(0), words(sentence(t, m.start(), m.end()))))
    return out


def searches(rows):
    """(index, lowercased input text) of every tool call that read or searched the framework."""
    out = []
    for n, e in enumerate(rows):
        if e.get("type") != "assistant":
            continue
        for b in (e.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Grep", "Read", "Bash", "PowerShell"):
                i = b.get("input") or {}
                blob = " ".join(str(i.get(k, "")) for k in ("file_path", "path", "glob", "command", "pattern"))
                if FW.search(blob):
                    out.append((n, blob.lower()))
    return out


def unbacked(text, rows):
    """The claims in text whose topic no framework search in the last WINDOW entries of rows touched."""
    end = len(rows)
    ss = [s for k, s in searches(rows) if k > end - WINDOW]
    return [(c, sorted(topic)) for c, topic in claims(text) if not any(w in s for s in ss for w in topic)]


def load(path):
    p = Path(path)
    with p.open("rb") as fh:
        fh.seek(0, 2)
        size = fh.tell()
        fh.seek(max(0, size - TAIL_BYTES))
        lines = fh.read().decode("utf-8", errors="ignore").splitlines()
    rows = []
    for ln in lines:
        try:
            rows.append(json.loads(ln))
        except Exception:
            continue
    return rows


def last_text(rows):
    for e in reversed(rows):
        if e.get("type") != "assistant":
            continue
        c = (e.get("message") or {}).get("content")
        if isinstance(c, list):
            parts = [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
            if parts:
                return "\n".join(parts)
        elif isinstance(c, str):
            return c
    return ""


def _a(text):
    return {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}


def _grep(pattern):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Grep",
            "input": {"pattern": pattern, "path": "1-method/framework.md"}}]}}


def selftest():
    cleft = "Whether a cleft's focus and its that-clause may be broken is not ruled anywhere. I'm not filing it."
    checks = [
        ("must-find: the 2026-12-05 cleft message, no search", bool(unbacked(cleft, [_grep("FW-SIZE-OUTER")]))),
        ("must-not: same message after a framework search for 'cleft'", not unbacked(cleft, [_grep("cleft")])),
        ("must-find: 'the canon never says which is best', no search",
         bool(unbacked("The engine sees two candidate break points, and the canon never says which is best.", []))),
        ("must-not: a conditional", not unbacked("If no rule settles it, it goes to the wiki before any repair ships.", [])),
        ("must-not: a definition", not unbacked("A line no rule licenses is a defect.", [])),
        ("must-not: a quotation of the phrase", not unbacked('My "not ruled anywhere" was a negative claim I did not check.', [])),
        ("must-not: the bypass", not unbacked("<!-- canon-read: FW-BAR-CLEFT --> Clefts are not ruled anywhere else.", [])),
        ("must-not: a status report", not unbacked("Stan has not ruled on the order.", [])),
        ("must-find: Stop path reads the last message", last_text([_grep("x"), _a(cleft)]) == cleft),
    ]
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("ok   " if ok else "FAIL ") + name)
    return not bad


def warn(found, where):
    lines = "; ".join(f'"{c}" (subject: {", ".join(t[:6])})' for c, t in found)
    return (f"canon_claim_check (m137 / m199, blocking): {where} makes a negative claim about the canon - {lines} - "
            f"and no search of 1-method/framework.md in the recent transcript used a word from that sentence. "
            f"Search the framework for the subject now; if the claim is wrong, correct it (for a message not yet sent, fix it before sending). "
            f"Bypass when the claim was checked: {BYPASS} FW-ID -->.")


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    try:
        payload = json.load(sys.stdin)
        if not selftest_quiet():
            return 0
        if "atu-method" not in str(payload.get("cwd", "")).replace("\\", "/"):
            return 0
        rows = load(payload.get("transcript_path", ""))
        event = payload.get("hook_event_name", "")
        if event == "Stop":
            if payload.get("stop_hook_active"):
                return 0
            found = unbacked(last_text(rows), rows)
            where = "your last message"
        elif event == "PreToolUse" and payload.get("tool_name") == "SendMessage":
            found = unbacked(str((payload.get("tool_input") or {}).get("message", "")), rows)
            where = "the SendMessage about to be sent"
        else:
            return 0
        if not found:
            return 0
        if event == "PreToolUse":
            sys.stderr.write(warn(found, where) + "\n")
            return 2
        print(json.dumps({"decision": "block", "reason": warn(found, where)}))
        return 0
    except Exception:
        return 0


def selftest_quiet():
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return selftest()


if __name__ == "__main__":
    sys.exit(main())
