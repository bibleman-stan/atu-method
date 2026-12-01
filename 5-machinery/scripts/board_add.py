#!/usr/bin/env python3
"""Add one board item with its fields — arguments go to gh as a list, never
through a shell (PowerShell 5.1 mangles quotes). Skips a title already on the
board; reads the item back.

    python board_add.py "Title" <corpus> <phase> <status> ["body"] [blast]
"""
import json
import subprocess
import sys
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from seed_board import GH, OWNER, PROJECT, PROJECT_ID, FIELDS, OPTIONS  # noqa: E402


def gh(*a):
    r = subprocess.run([GH, *a], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(f"gh failed: {r.stderr.strip()}")
    return r.stdout


def main():
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    title, corpus, phase, status = sys.argv[1:5]
    body = sys.argv[5] if len(sys.argv) > 5 else " "
    blast = sys.argv[6] if len(sys.argv) > 6 else None
    for field, val in (("Corpus", corpus), ("Phase", phase), ("Status", status)) + ((("Blast radius", blast),) if blast else ()):
        if val not in OPTIONS[field]:
            raise SystemExit(f"bad {field}: {val!r} (choose from {list(OPTIONS[field])})")
    items = json.loads(gh("project", "item-list", PROJECT, "--owner", OWNER, "--limit", "400", "--format", "json"))["items"]
    if any(i["title"] == title for i in items):
        print(f"skip (already on board): {title[:70]}")
        return
    it = json.loads(gh("project", "item-create", PROJECT, "--owner", OWNER, "--title", title, "--body", body, "--format", "json"))
    for field, val in (("Corpus", corpus), ("Phase", phase), ("Status", status)) + ((("Blast radius", blast),) if blast else ()):
        gh("project", "item-edit", "--id", it["id"], "--project-id", PROJECT_ID,
           "--field-id", FIELDS[field], "--single-select-option-id", OPTIONS[field][val])
    print(f"added: {title[:80]} [{corpus}/{phase}/{status}]")


if __name__ == "__main__":
    main()
