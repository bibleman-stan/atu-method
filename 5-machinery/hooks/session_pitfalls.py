#!/usr/bin/env python3
"""PreToolUse guard against mistakes Claude repeated on 2026-11-30.

Stan, after a day of the same slips recurring: "write a skill or hook or
something so you stop making the same mistakes?" Prose rules had not stopped
them (CLAUDE.md #6/#7 already covered the principles), so this blocks the
specific, mechanically recognisable forms — each with the fix in the message.

  P1  BOM. Windows PowerShell 5.1 `Set-Content`/`Add-Content`/`Out-File
      -Encoding utf8` writes a byte-order mark. It put an invisible character
      at the start of a commit subject and broke a JSON file a test read.
  P2  JSON piped to a native program. PowerShell 5.1 re-encodes a string piped
      into `py`/`python`; a hook-payload test read garbage and gave a false
      result. (Piping a here-string *script* into `py -3 -` is fine.)
  P3  `gh run watch` + `ConvertFrom-Json`. PS 5.1 does not enumerate a JSON
      array, so a Where-Object filter hands `gh` several run IDs. Happened twice.
  P4  Editing a live guard in place. A three-step Edit of the Stop/PreToolUse
      hook left a syntax error between steps, and the broken guard then blocked
      the edit that would fix it. Use 5-machinery/scripts/swap_guard.py.

NEVER BLOCKS BY ACCIDENT: any internal error -> allow (exit 0). A guard that
crashes locks out the session (the harness treats a crash as a block).
Self-test: python session_pitfalls.py --selftest   (both poles per rule)
"""
import json
import re
import sys
from pathlib import Path

GUARD_PATH = re.compile(
    r"(?i)([\\/]\.claude[\\/]hooks[\\/][^\\/]+\.py$)|([\\/]\.git[\\/]hooks[\\/])|"
    r"([\\/]5-machinery[\\/](validators[\\/])?hooks[\\/])")

RULES = [
    ("P1-BOM", "PowerShell",
     re.compile(r"(?i)\b(Set-Content|Add-Content|Out-File)\b[^|;\n]*-Encoding\s+['\"]?utf-?8\b"),
     "Windows PowerShell 5.1 writes a UTF-8 BYTE-ORDER MARK with -Encoding utf8 (it broke a commit "
     "subject and a JSON file on 2026-11-30). Use "
     "[System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding $false)), "
     "or write the file from Python."),
    ("P2-JSON-PIPE", "PowerShell",
     re.compile(r"""(?s)['"]\s*\{.*\}\s*['"]\s*\|\s*(py|python3?)\b"""),
     "Piping a JSON string into py/python from PowerShell 5.1 re-encodes it, and the program reads "
     "garbage (a hook test gave a false result on 2026-11-30). Build and send the JSON from Python "
     "(subprocess.run(..., input=json.dumps(payload))) or write it to a file first."),
    ("P3-GH-IDS", "PowerShell",
     re.compile(r"(?s)(ConvertFrom-Json.*\bgh\s+run\s+(watch|view)\b)|(\bgh\s+run\s+(watch|view)\b.*ConvertFrom-Json)"),
     "In PowerShell 5.1 ConvertFrom-Json does not enumerate a JSON array, so a Where-Object filter "
     "hands `gh run watch` SEVERAL run IDs (happened twice on 2026-11-30). Use the run URL that "
     "`gh workflow run` prints, or `gh run list ... --json databaseId --jq '.[0].databaseId'`."),
]


_QUOTED = re.compile(r"@'.*?'@|@\".*?\"@|'[^'\n]*'|\"[^\"\n]*\"", re.S)


def _unquoted(cmd: str) -> str:
    """The command with string literals and here-strings blanked out. P1 and P3
    look only at what will EXECUTE: on 2026-11-30 P3 fired on a commit message
    that merely described the pattern, and P1 then blocked the command carrying
    this very fix because its test case quoted the pattern. P2 is the exception
    — a quoted JSON literal is exactly what it looks for."""
    return _QUOTED.sub("''", cmd)


def check(tool: str, tool_input: dict):
    """Return (rule_id, message) for the first rule this call breaks, else None."""
    if tool == "PowerShell":
        cmd = tool_input.get("command", "") or ""
        bare = _unquoted(cmd)
        for rid, applies, rx, msg in RULES:
            if rx.search(cmd if rid == "P2-JSON-PIPE" else bare):
                return rid, msg
    if tool in ("Edit", "Write", "MultiEdit"):
        path = tool_input.get("file_path", "") or ""
        if GUARD_PATH.search(path.replace("/", "\\")) or GUARD_PATH.search(path):
            return ("P4-LIVE-GUARD",
                    f"{path} is a live guard. Editing it in place in steps can leave it broken between "
                    "steps, and a broken guard blocks its own repair (2026-11-30). Write the full new "
                    "version to a scratch copy, then run: py -3 C:/Users/bibleman/repos/atu-method/"
                    "5-machinery/scripts/swap_guard.py <target> <staged-copy> [-- <self-test args>] "
                    "— it compiles, self-tests, backs up, and swaps in one step.")
    return None


def selftest() -> bool:
    cases = [
        ("PowerShell", {"command": "$x | Set-Content out.json -Encoding utf8"}, "P1-BOM"),
        ("PowerShell", {"command": "[System.IO.File]::WriteAllText($p, $t, (New-Object System.Text.UTF8Encoding $false))"}, None),
        ("PowerShell", {"command": "'{\"cwd\":\"C:\\\\x\"}' | py -3 hook.py"}, "P2-JSON-PIPE"),
        ("PowerShell", {"command": "$py = @'\nimport json\nprint(1)\n'@; $py | py -3 -"}, None),
        ("PowerShell", {"command": "$id = (gh run list --json databaseId | ConvertFrom-Json | Where-Object x).databaseId; gh run watch $id"}, "P3-GH-IDS"),
        ("PowerShell", {"command": "gh run watch 46447137405 -R o/r --exit-status"}, None),
        # Quoted text that merely DESCRIBES a pattern must not fire (false positives, 2026-11-30).
        ("PowerShell", {"command": "git commit -m \"blocks gh run watch fed from ConvertFrom-Json and Set-Content -Encoding utf8\""}, None),
        ("PowerShell", {"command": "$m = @'\nnote: Set-Content -Encoding utf8 writes a BOM\n'@; git commit -m $m"}, None),
        # ...but the real thing outside quotes still fires.
        ("PowerShell", {"command": "git commit -m \"x\"; $t | Set-Content f.md -Encoding utf8"}, "P1-BOM"),
        ("Edit", {"file_path": r"C:\Users\bibleman\.claude\hooks\_check_bash_discipline_biblical.py"}, "P4-LIVE-GUARD"),
        ("Write", {"file_path": r"C:\Users\bibleman\repos\readers-gnt\.git\hooks\pre-commit"}, "P4-LIVE-GUARD"),
        ("Edit", {"file_path": r"C:\Users\bibleman\repos\atu-method\Pending-Decisions.md"}, None),
        ("Write", {"file_path": r"C:\Users\bibleman\AppData\Local\Temp\claude\scratch\hook_staged.py"}, None),
    ]
    ok = True
    for tool, ti, want in cases:
        got = (check(tool, ti) or (None,))[0]
        good = got == want
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {tool:10} -> {got} (want {want})  {str(ti)[:60]}")
    return ok


def main() -> int:
    if "--selftest" in sys.argv:
        print("session_pitfalls self-test")
        return 0 if selftest() else 1
    try:
        payload = json.loads(sys.stdin.read() or "{}")
        hit = check(payload.get("tool_name", ""), payload.get("tool_input", {}) or {})
        if hit:
            rid, msg = hit
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": f"[{rid}] {msg}"}}))
    except Exception:
        pass  # never block on an internal error
    return 0


if __name__ == "__main__":
    sys.exit(main())
