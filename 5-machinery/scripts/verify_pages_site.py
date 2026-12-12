#!/usr/bin/env python3
"""Does a reader site publish exactly its guest list — no less, no more?

Each reader repo publishes through `.github/workflows/pages.yml`, which copies
only the paths named in `.github/site-files.txt` (the "guest list"). This
checks the LIVE domain against the repo:

  MUST SERVE — every tracked file under a guest-list path is fetched and
               compared to the repo copy (byte hash; size only for files over
               --hash-limit MB, e.g. audio). A mismatch or a 404 means the
               reader is missing something it needs.
  MUST HIDE  — a spread sample of tracked files NOT on the guest list (notes,
               canon, scripts, data) must return 404. A 200 means the source
               tree is still being published.

CALIBRATION, both poles, in the run itself: the first MUST-SERVE probe has to
return 200 (a probe that cannot see a served file proves nothing), and
--expect-exposed asserts the MUST-HIDE sample is currently 200 — run it BEFORE
switching a site, so the "hidden" result afterwards is known to come from the
switch and not from a probe that could never see the files.

    python verify_pages_site.py <repo-dir> <domain> --expect-exposed   # before
    python verify_pages_site.py <repo-dir> <domain>                    # after

Written 2026-11-30 for the move off branch-root publishing.
"""

import argparse
import hashlib
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = {"User-Agent": "pages-site-verifier", "Accept-Encoding": "identity",
      "Cache-Control": "no-cache"}


def tracked(repo: Path) -> list:
    out = subprocess.run(["git", "-C", str(repo), "ls-files", "-z"],
                         capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


def committed(repo: Path, paths: list) -> dict:
    """{path: bytes} as COMMITTED at HEAD — what GitHub actually serves.

    Never the working tree: with core.autocrlf on Windows the checkout has CRLF
    while the server has LF, and every text file reads as 'content differs'.
    That false alarm is what the first run of this script produced.
    """
    if not paths:
        return {}
    inp = "".join(f"HEAD:{p}\n" for p in paths).encode("utf-8")
    raw = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"],
                         input=inp, capture_output=True, check=True).stdout
    out, i = {}, 0
    for p in paths:
        nl = raw.index(b"\n", i)
        header = raw[i:nl].split()
        size = int(header[2])
        out[p] = raw[nl + 1: nl + 1 + size]
        i = nl + 1 + size + 1
    return out


def committed_sizes(repo: Path, paths: list) -> dict:
    if not paths:
        return {}
    inp = "".join(f"HEAD:{p}\n" for p in paths).encode("utf-8")
    raw = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch-check"],
                         input=inp, capture_output=True, check=True).stdout
    return {p: int(line.split()[2]) for p, line in
            zip(paths, raw.decode("utf-8").splitlines())}


def guest_list(repo: Path) -> list:
    f = repo / ".github" / "site-files.txt"
    rows = []
    for line in f.read_text(encoding="utf-8").splitlines():
        p = line.split("#", 1)[0].strip().rstrip("/")
        if p:
            rows.append(p)
    return rows


def on_list(path: str, guests: list) -> bool:
    return any(path == g or path.startswith(g + "/") for g in guests)


def _fetch_once(url: str, head: bool):
    req = urllib.request.Request(url, headers=UA, method="HEAD" if head else "GET")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, (None if head else r.read()), r.headers.get("Content-Length")
    except urllib.error.HTTPError as e:
        return e.code, None, None
    except Exception as e:  # network trouble is a failure, never a pass
        return f"ERR {type(e).__name__}", None, None


def fetch(url: str, head: bool):
    """Retry only TRANSIENT failures (5xx, network). A 404 or 200 is an answer
    and is never retried. Added after tanakh's first switch: one 503 among 970
    parallel fetches read as 'missing' and triggered a rollback."""
    import time
    for attempt in range(4):
        st, body, clen = _fetch_once(url, head)
        transient = (isinstance(st, str)) or (isinstance(st, int) and st >= 500)
        if not transient:
            return st, body, clen
        time.sleep(2 * (attempt + 1))
    return st, body, clen


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("domain")
    ap.add_argument("--expect-exposed", action="store_true")
    ap.add_argument("--hash-limit", type=float, default=5.0, help="MB")
    ap.add_argument("--hide-sample", type=int, default=12)
    a = ap.parse_args()

    repo = Path(a.repo).resolve()
    base = f"https://{a.domain}/"
    guests = guest_list(repo)
    files = tracked(repo)
    serve = [p for p in files if on_list(p, guests)]
    if "index.html" not in serve:
        print("FAIL guest list does not include index.html")
        return 1
    # put index.html first: it is the calibration probe
    serve.remove("index.html")
    serve.insert(0, "index.html")

    # MUST-HIDE sample: spread across top-level folders, notes first.
    others = [p for p in files if not on_list(p, guests) and p != "CNAME"
              and not p.split("/")[-1].startswith(".")
              and not p.startswith((".", "_"))]
    priority = [p for p in others if p in ("CLAUDE.md", "README.md",
                                           "Pending-Decisions.md", "method-pending-decisions.md")]
    by_top = {}
    for p in others:
        by_top.setdefault(p.split("/")[0], p)
    hide = list(dict.fromkeys(priority + list(by_top.values())))[: a.hide_sample]

    limit = a.hash_limit * 1024 * 1024
    # CNAME is Pages configuration, never served — not a reader file.
    serve = [p for p in serve if p != "CNAME"]
    sizes = committed_sizes(repo, serve)
    small = [p for p in serve if sizes[p] <= limit]
    blobs = committed(repo, small)

    def check_serve(p):
        big = p not in blobs
        st, body, clen = fetch(base + p, head=big)
        if st != 200:
            return p, f"status {st}"
        if big:
            return p, None if clen and int(clen) == sizes[p] else f"size {clen} != {sizes[p]}"
        ok = hashlib.sha256(body).digest() == hashlib.sha256(blobs[p]).digest()
        return p, None if ok else "content differs from repo"

    def check_hide(p):
        st, _, _ = fetch(base + p, head=True)
        return p, st

    with ThreadPoolExecutor(16) as ex:
        served = list(ex.map(check_serve, serve))
        hidden = list(ex.map(check_hide, hide))

    ok = True
    first = served[0]
    print(f"calibration  index.html must be served: {'PASS' if first[1] is None else 'FAIL ' + first[1]}")
    ok &= first[1] is None

    bad = [(p, why) for p, why in served if why]
    print(f"MUST SERVE   {len(served) - len(bad)}/{len(served)} guest-list files match the repo")
    for p, why in bad[:20]:
        print(f"   MISSING/WRONG  {p}  ({why})")
    ok &= not bad

    exposed = [(p, st) for p, st in hidden if st != 404]
    if a.expect_exposed:
        cal = len(exposed) == len(hidden)
        print(f"calibration  non-site sample currently exposed: {'PASS' if cal else 'FAIL'} "
              f"({len(exposed)}/{len(hidden)} return 200 before the switch)")
        for p, st in hidden:
            if st == 404:
                print(f"   NOT EXPOSED (probe cannot see it)  {p}")
        ok &= cal
    else:
        print(f"MUST HIDE    {len(hidden) - len(exposed)}/{len(hidden)} non-site files return 404")
        for p, st in exposed:
            print(f"   STILL PUBLISHED  {p}  ({st})")
        ok &= not exposed

    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
