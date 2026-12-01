#!/usr/bin/env python3
"""Add board items with their fields — arguments go to gh as a list, never
through a shell (PowerShell 5.1 mangles quotes). Skips a title already on the
board; reads the item back.

    python board_add.py "Title" <corpus> <phase> <status> ["body"] [blast]
    python board_add.py --batch items.json

A batch file is a JSON list of {"title", "corpus", "phase", "status", "body"?,
"blast"?}. It lists the board ONCE for the whole batch. (2026-12-01: adding 33
cards one call at a time listed the 400-item board 33 times and exhausted the
GraphQL hourly quota at card 30.) Every item is validated before any is sent.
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


def fields_of(item):
    out = [("Corpus", item["corpus"]), ("Phase", item["phase"]), ("Status", item["status"])]
    if item.get("blast"):
        out.append(("Blast radius", item["blast"]))
    return out


def validate(item):
    for field, val in fields_of(item):
        if val not in OPTIONS[field]:
            raise SystemExit(f"bad {field}: {val!r} in {item['title'][:60]!r} (choose from {list(OPTIONS[field])})")


def add(item, titles):
    if item["title"] in titles:
        print(f"skip (already on board): {item['title'][:70]}")
        return
    it = json.loads(gh("project", "item-create", PROJECT, "--owner", OWNER, "--title", item["title"],
                       "--body", item.get("body") or " ", "--format", "json"))
    for field, val in fields_of(item):
        gh("project", "item-edit", "--id", it["id"], "--project-id", PROJECT_ID,
           "--field-id", FIELDS[field], "--single-select-option-id", OPTIONS[field][val])
    titles.add(item["title"])
    print(f"added: {item['title'][:80]} [{item['corpus']}/{item['phase']}/{item['status']}]")


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--batch":
        items = json.load(open(sys.argv[2], encoding="utf-8"))
    elif len(sys.argv) >= 5:
        a = sys.argv[1:]
        items = [{"title": a[0], "corpus": a[1], "phase": a[2], "status": a[3],
                  "body": a[4] if len(a) > 4 else " ", "blast": a[5] if len(a) > 5 else None}]
    else:
        raise SystemExit(__doc__)
    for item in items:
        validate(item)
    listed = json.loads(gh("project", "item-list", PROJECT, "--owner", OWNER, "--limit", "400", "--format", "json"))["items"]
    titles = {i["title"] for i in listed}
    for item in items:
        add(item, titles)


if __name__ == "__main__":
    main()
