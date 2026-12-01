#!/usr/bin/env python3
"""Set a board item's Status by title prefix — without PowerShell quoting.

Exists because `gh ... --jq '...test("^X")...'` from Windows PowerShell 5.1
mangles the inner quotes, returns an empty id, and every later call fails
(2026-11-30). Arguments here go to gh as a list, never through a shell.

    python board_set.py "Review fixes R4" Done
    python board_set.py "Review fixes R3" "In Progress"

Refuses unless the prefix matches exactly one item, and reads the value back.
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


def items():
    return json.loads(gh("project", "item-list", PROJECT, "--owner", OWNER, "--limit", "400", "--format", "json"))["items"]


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in OPTIONS["Status"]:
        raise SystemExit(__doc__)
    prefix, status = sys.argv[1], sys.argv[2]
    hits = [i for i in items() if i["title"].startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f"REFUSED: prefix {prefix!r} matches {len(hits)} items: {[h['title'][:60] for h in hits]}")
    gh("project", "item-edit", "--id", hits[0]["id"], "--project-id", PROJECT_ID,
       "--field-id", FIELDS["Status"], "--single-select-option-id", OPTIONS["Status"][status])
    after = next(i for i in items() if i["id"] == hits[0]["id"])
    got = after.get("status")
    print(f"{'ok' if got == status else 'MISMATCH'}: {hits[0]['title'][:70]!r} -> {got}")
    sys.exit(0 if got == status else 1)


if __name__ == "__main__":
    main()
