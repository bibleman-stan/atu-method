#!/usr/bin/env python3
"""Stop hook: a turn that answers Stan must carry a UD/TF progress line, and must have actually asked for one.

Stan, 2026-12-11: "you are accountable to check in, every time we interact, whether i ask or not, for updates on
forward progress on UD/TF" - and, of the note filed for it: "create a hook, not an effing md file". Lever-2 trials
C5/C6/C7 were approved 2026-12-10 and sat unstarted until the wiki found it.

What it enforces, on every Stop in a session whose cwd is in atu-method, when the turn began with a human message
(cross-session messages, task notifications and system reminders do not start a turn):
  1. the final message has a line beginning "UD/TF:" (state of lever-2 C5/C6/C7, the Text-Fabric rebuild, the
     parse folds owed - or "nothing moved since <date>" with the date);
  2. in the same turn a SendMessage went out that asks for UD/TF progress (it names UD/TF, lever-2, C5, C6 or C7),
     or a cross-session message about them arrived. A line written from recall, with nobody asked, is the failure
     this hook exists for.
Fail -> {"decision": "block", "reason": ...} ONCE (stop_hook_active ends the loop).
Bypass, with the reason on the record: <!-- udtf-ok: reason -->.
NEVER BLOCKS BY ACCIDENT: any internal error -> exit 0 silently; failed self-test -> exit 0, no report.
Self-test: python udtf_checkin.py --selftest   (must-find and must-not poles)
"""
import json
import re
import sys

LINE = re.compile(r"^\s*(?:\*\*)?UD/TF(?:\*\*)?:", re.M)
TOPIC = re.compile(r"UD/TF|lever-2|lever 2|\bC5\b|\bC6\b|\bC7\b", re.I)
BYPASS = "<!-- udtf-ok:"
TAIL = 6_000_000
NOT_HUMAN = ("<cross-session", "<task-notification", "<system-reminder", "[SYSTEM", "<command-", "<local-command",
             "<agent-message", "Another Claude session sent", "[Request interrupted", "This session is being continued", "Caveat:")


def queued(entry):
    """A message typed while the session was working: an attachment with its own origin, not a user record (atu-nlp-wiki 4f877cc)."""
    a = entry.get("attachment")
    return a if entry.get("type") == "attachment" and isinstance(a, dict) and a.get("type") == "queued_command" else None


def text_of(entry):
    q = queued(entry)
    c = q.get("prompt") if q else (entry.get("message") or {}).get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    return ""


def is_human(entry):
    q = queued(entry)
    if q:
        o = q.get("origin")
        return isinstance(o, dict) and o.get("kind") == "human" and bool(text_of(entry).strip())
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isCompactSummary"):
        return False
    c = (entry.get("message") or {}).get("content")
    if isinstance(c, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
        return False
    origin = entry.get("origin")     # the recorded sender outranks the wording: a peer's plain words are not Stan's, his quote of a peer is
    if origin:
        return isinstance(origin, dict) and origin.get("kind") == "human" and bool(text_of(entry).strip())
    t = text_of(entry).strip()
    return bool(t) and not t.startswith(NOT_HUMAN)


def turn(rows):
    """Entries since the last human message (empty when there is none)."""
    for i in range(len(rows) - 1, -1, -1):
        if is_human(rows[i]):
            return rows[i + 1:]
    return []


def sends(rows):
    for e in rows:
        if e.get("type") != "assistant":
            continue
        for b in (e.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "SendMessage":
                yield str((b.get("input") or {}).get("message", ""))


def final_text(rows):
    for e in reversed(rows):
        if e.get("type") == "assistant":
            t = text_of(e)
            if t.strip():
                return t
    return ""


def verdict(rows):
    """None = fine; else the reason to block."""
    t = turn(rows)
    if not t:
        return None
    last = final_text(t)
    if not last or BYPASS in last:
        return None
    missing = []
    if not LINE.search(last):
        missing.append('the final message has no line beginning "UD/TF:"')
    asked = any(TOPIC.search(m) for m in sends(t)) or any(
        e.get("type") == "user" and "<cross-session" in text_of(e) and TOPIC.search(text_of(e)) for e in t)
    if not asked:
        missing.append("no SendMessage this turn asked for UD/TF progress (lever-2 C5/C6/C7, TF rebuild, parse folds)")
    if not missing:
        return None
    return ("udtf_checkin (Stan 2026-12-11: check in on UD/TF at every interaction, asked or not): "
            + "; ".join(missing) + ". Ask readers-bofm now (SendMessage naming UD/TF and lever-2), then end with "
            "a 'UD/TF:' line stating what ran, what is blocked and the next step, from what you read this turn. "
            "Bypass with the reason: " + BYPASS + " reason -->.")


def load(path):
    rows = []
    with open(path, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - TAIL))
        data = f.read().decode("utf-8", "replace").split("\n")
    for ln in data[1:] if size > TAIL else data:
        try:
            rows.append(json.loads(ln))
        except Exception:
            pass
    return rows


def _u(text):
    return {"type": "user", "message": {"content": text}}


def _a(text):
    return {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}


def _send(text):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "SendMessage",
            "input": {"to": "x", "message": text}}]}}


def selftest():
    good = [_u("where are we"), _send("UD/TF progress check: lever-2 C5 state?"), _a("Done.\nUD/TF: C5 harness built.")]
    checks = [
        ("must-find: no UD/TF line, nobody asked", verdict([_u("hi"), _a("Done. BL: ok")]) is not None),
        ("must-find: line written but nobody asked (recall)", verdict([_u("hi"), _a("UD/TF: all fine")]) is not None),
        ("must-find: asked but no line", verdict([_u("hi"), _send("lever-2 status?"), _a("Done.")]) is not None),
        ("must-not: asked and line present", verdict(good) is None),
        ("must-not: bypass", verdict([_u("hi"), _a("ok <!-- udtf-ok: one-word ack -->")]) is None),
        ("must-not: no human turn (cross-session start only)",
         verdict([_u("<cross-session-message from=x>hello</cross-session-message>"), _a("ack")]) is None),
        ("must-not: a peer's plain words, by recorded origin",
         verdict([dict(_u("status please"), origin={"kind": "peer"}), _a("ack")]) is None),
        ("must-find: Stan quoting a peer, by recorded origin",
         verdict([dict(_u("<cross-session-message> what is this?"), origin={"kind": "human"}), _a("ack")]) is not None),
        ("must-find: a message Stan types mid-turn starts the turn anew",
         verdict([_u("hi"), _send("UD/TF?"), {"type": "attachment", "attachment": {"type": "queued_command", "prompt": "and this?",
                  "origin": {"kind": "human"}}}, _a("UD/TF: x")]) is not None),
        ("must-not: a peer's queued message does not",
         verdict([_u("hi"), _send("UD/TF?"), {"type": "attachment", "attachment": {"type": "queued_command", "prompt": "peer words",
                  "origin": {"kind": "peer"}}}, _a("UD/TF: x")]) is None),
        ("must-not: an interruption notice", verdict([_u("[Request interrupted by user]"), _a("ack")]) is None),
        ("must-not: tool_result entries do not start a turn",
         verdict([_u("hi"), _send("UD/TF?"), {"type": "user", "message": {"content": [{"type": "tool_result"}]}},
                  _a("UD/TF: C5 running")]) is None),
        ("must-find: an old turn's ask does not count for a new human message",
         verdict([_u("hi"), _send("UD/TF?"), _a("UD/TF: x"), _u("and now?"), _a("UD/TF: still x")]) is not None),
        ("must-not: reply to cross-session about lever-2 counts as asked",
         verdict([_u("hi"), _u("<cross-session-message>lever-2 C5 built</cross-session-message>"),
                  _a("UD/TF: C5 built")]) is None),
    ]
    for name, ok in checks:
        print(("ok   " if ok else "FAIL ") + name)
    return all(ok for _, ok in checks)


def quiet_selftest():
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return selftest()


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    try:
        payload = json.load(sys.stdin)
        if payload.get("hook_event_name") != "Stop" or payload.get("stop_hook_active"):
            return 0
        if "atu-method" not in str(payload.get("cwd", "")).replace("\\", "/"):
            return 0
        if not quiet_selftest():
            return 0
        why = verdict(load(payload.get("transcript_path", "")))
        if why:
            print(json.dumps({"decision": "block", "reason": why}))
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    sys.exit(main())
