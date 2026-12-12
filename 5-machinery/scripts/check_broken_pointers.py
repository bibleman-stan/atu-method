#!/usr/bin/env python3
# PROVENANCE: recovered 2026-08-06 from Claude Code file-history
# (b15d8d3f-13d4-4a90-bd66-6ad57e8b4350/f3b1940b03ed6ed6@v3, state 2026-05-22),
# then RETARGETED 2026-08-06 from its original reader-repo layout
# (private/01-method/, handoffs/, REPO_ROOT=parents[2]) to this hub. Original
# recovered text is in git history at commit 3920810.
"""
Detect broken pointers in atu-method canon, memories, scholarship and CLAUDE.md,
plus each reader repo's orientation files (CLAUDE.md, 3-project/00-index.md;
m17) — that reader pass asserts its own poles and refuses to report on failure.

Three failure classes, all of which have actually bitten this repo:

  1. BROKEN PATH — a cited file that does not exist. Origin: the 2026-04-27
     detritus audit found ~12 references to `10-colometry.md` after the
     methodology moved. Still live: `feedback_sense_line_mission.md` cites that
     same dead file today.

  2. BROKEN ANCHOR — a link destination `file.md#Heading` whose fragment matches
     no heading in the target. This class was created 2026-08-06 when
     5-machinery/scripts/link_canon_refs.py made section citations clickable: an anchor
     silently stops resolving the moment a heading is reworded, and a link that
     lands on the wrong section is worse than plain text. Also catches the
     phantom §-IDs the canon-xref arc tracks (e.g. glossary.md's framework.md
     §1.2 / §1.3, where live framework §1 has no sub-sections).

  3. BROKEN WIKILINK — an Obsidian [[target]] / [[target#Heading|alias]] whose
     basename resolves to no file, or to MORE than one. Added 2026-08-08 with
     5-machinery/scripts/add_wikilinks.py, and added in the SAME pass for a specific reason:
     link_canon_refs.py shipped a new link class with no validator and created
     the broken-anchor class above. A link syntax the checker cannot read is a
     link syntax that rots silently. Ambiguity counts as broken because Obsidian
     resolves a duplicate basename to whichever file it likes, and a link that
     lands on the wrong one of two files is worse than plain text.

This is the mechanical half of the CLAUDE.md audit tier. It exists because the
tool existing was never the problem — nothing ran it. Run it on the weekly audit
wake, and before/after any file move.

Exit code: 0 clean, 1 if anything is broken.

Usage:
    python 5-machinery/scripts/check_broken_pointers.py
    python 5-machinery/scripts/check_broken_pointers.py --verbose
    python 5-machinery/scripts/check_broken_pointers.py --json OUT   # also WRITES OUT
"""

import argparse
import re
import sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def _find_repo_root():
    """Repo root by MARKER, not by counting parents.

    Counting encodes this file's depth in the tree, so moving the file silently
    breaks it and no text-based check notices. Anchoring on .git survives any
    move. Added 2026-08-10 after a reorg broke three different counted idioms.
    """
    from pathlib import Path as _P
    _here = _P(__file__).resolve()
    for _p in _here.parents:
        if (_p / ".git").exists():
            return _p
    return _here.parent


REPO_ROOT = _find_repo_root()
SCAN_GLOBS = [
    "CLAUDE.md",
    "README.md",
    "canon-index.md",
    "Pending-Decisions.md",
    "method-pending-decisions.md",
    "00-start-here.md",
    "1-method/*.md",
    "2-evidence/*.md",
    "3-implementation/*.md",
    "4-process/*.md",
    "4-process/records/*.md",   # m30, 2026-11-30: dated proposals/audits moved here
    "memories/*.md",
    "2-evidence/scholarship/*.md",
    "2-evidence/scholarship/*/*.md",
]

# memories/operational/ is deliberately NOT path-linted. It is the recovered
# cross-repo archive (2026-08-06): its citations point at sibling reader repos,
# reader-repo 5-machinery/scripts, and ~/.claude paths that this repo neither owns nor can
# resolve, so linting it reports noise rather than rot.

# _old/ is retired canon kept as a historical receipt; its internal pointers
# are frozen artifacts of the state they were archived in, so linting them would
# report rot that is intentional.
EXCLUDE_PARTS = {"_old", ".archive", "__pycache__"}

PATH_RE = re.compile(
    r"`((?:[\w./\\-]+/)*[\w.-]+\.(?:md|py|html|js|json|txt|sh|ipynb|cff|toml))`"
    r"|"
    r"\]\(<?((?:[\w./\\-]+/)*[\w.-]+\.(?:md|py|html|js|json|txt|sh|ipynb|cff|toml))"
    r"(?:#[^)>]*)?>?\)"
    r"|"
    r"(?<![\w`/.~-])((?:[\w-]+/)+[\w.-]+\.(?:md|py|html|js|json|txt|sh|ipynb))(?![\w/-])"
)

# Link destinations, for anchor checking: [text](dest) and [text](<dest>)
LINK_RE = re.compile(r"\]\((<[^>\n]*>|[^)\s\n]*)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
# Obsidian [[target]], [[target#Heading]], [[target|alias]], [[target#H|alias]]
WIKI_RE = re.compile(r"\[\[([^\]|#]+?)(?:#([^\]|]+?))?(?:\|[^\]]*?)?\]\]")

# Wikilink ambiguity must be judged the way OBSIDIAN judges it — over the whole
# vault, including _old/. Skipping _old/ here was a real bug: it made this
# checker report 0 broken wikilinks on a file Obsidian immediately flagged,
# because _old/ shadows 7 live basenames (framework.md, apparatus.md,
# architecture.md, glossary.md, retraction-log-protocol.md,
# toolset-architecture.md, _index.md). Validating against our own index instead
# of the resolver that actually runs is the same proxy-trust failure the repo
# keeps finding elsewhere. Only truly non-vault dirs are skipped.
INDEX_SKIP_PARTS = {".git", ".obsidian", "node_modules", "__pycache__"}

SKIP_PATHS = {
    "example.md", "tmp/file.py", "10-colometry.md",
    "transcript.md", "session-notes.md", "decisions.md", "pending.md",
    "Welcome.md",
}

# Docs retired in the 2026-05-18 mechanical-first rewrite. They are NAMED IN
# RETIREMENT NOTICES on purpose ("replaced by framework §7"), so a citation is
# correct prose, not rot. Triaged 2026-08-08: these accounted for 22 of the 65
# reported "broken paths", which is why the raw number was uninformative.
# Per lint-workflow's rule — when a scan says most of the corpus is broken,
# suspect the scan; never report a total the metric cannot support.
RETIRED_DOCS = {
    "structural-licenses.md", "change-protocol.md",
    "canon-validator-alignment-protocol.md", "editorial-review-protocol.md",
    "rule-template.md", "rule-equivalence-map.md",
}

SKIP_PREFIXES = (
    "C:/", "c:/", "/", "~",
    "readers-", "biblical-corpora/", "rev-reader/",   # sibling repos
    "repos/",                                         # sibling repos, absolute-from-home form
    "atu-nlp-wiki/", "meta-wiki/",                    # sibling vaults (work/, not repos/)
    "findings/", "admin/",                            # wiki-internal dirs, cited cross-vault
    "private/",                                       # gitignored per-repo substrate
    "handoffs/",                                      # reader-repo convention
    "archive/", ".archive/",
    "http://", "https://",
)

# Memory files are cited bare by filename across the canon; they live in
# memories/ or memories/operational/ and resolve() finds them there.
SEARCH_SUBDIRS = ["", "1-method", "2-evidence", "3-implementation", "4-process",
                  "4-process/records", "memories", "memories/operational", "5-machinery/scripts",
                  "2-evidence/scholarship", "2-evidence/scholarship/bofm",
                  "2-evidence/scholarship/gnt", "2-evidence/scholarship/methodology",
                  "data", "atu_method", "5-machinery/tests"]


def slugify(h: str) -> str:
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", h.lower()).strip())


def build_vault_index():
    """basename -> [paths]. Wikilinks resolve by basename, so ambiguity matters."""
    import collections
    names = collections.defaultdict(list)
    for p in REPO_ROOT.rglob("*.md"):
        if set(p.relative_to(REPO_ROOT).parts) & INDEX_SKIP_PARTS:
            continue
        names[p.name].append(p)
    return names


def scan_paths() -> list:
    out = []
    for pattern in SCAN_GLOBS:
        for p in sorted(REPO_ROOT.glob(pattern)):
            if set(p.relative_to(REPO_ROOT).parts) & EXCLUDE_PARTS:
                continue
            if p.is_file():
                out.append(p)
    return out


def headings_of(path: Path) -> set:
    if not path.exists() or path.suffix != ".md":
        return set()
    hs = set()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = HEADING_RE.match(line)
        if m:
            hs.add(m.group(1))
            hs.add(slugify(m.group(1)))
    return hs


def is_skip(ref: str) -> bool:
    return (ref in SKIP_PATHS or ref.startswith(SKIP_PREFIXES)
            or ref.split("/")[-1] in RETIRED_DOCS)


def resolve(ref: str, source: Path):
    rel = ref.replace("\\", "/")
    # Canon cites this repo's own files with the repo name attached
    # ("atu-method/3-implementation/substrate.md") as often as bare; both are correct.
    for prefix in ("repos/atu-method/", "atu-method/", "./"):
        if rel.startswith(prefix):
            rel = rel[len(prefix):]
    cand = (source.parent / rel).resolve()
    if cand.exists():
        return cand
    for sub in SEARCH_SUBDIRS:
        cand = (REPO_ROOT / sub / rel) if sub else (REPO_ROOT / rel)
        if cand.exists():
            return cand
    return None


# ---------------------------------------------------------------------------
# READER PASS (added 2026-11-30, atu-method m17).
#
# Everything above skips "readers-", "repos/", "~" and scans only this hub, so
# a dead cross-repo pointer in a READER repo was invisible by construction —
# exactly the class that left four reader CLAUDE.md files sending every session
# to a retired orchestrator and a deleted `~/repos/atu-method/docs/` for months.
# The file-path regex above also cannot see a backticked DIRECTORY, which is
# what that dead pointer was. This pass reads each reader's orientation files
# (CLAUDE.md + 3-project/00-index.md) and resolves every path they name —
# files and folders, relative, `~/`, cross-repo, absolute — against disk.
# ---------------------------------------------------------------------------
REPOS_DIR = REPO_ROOT.parent
HOME = Path.home()
READERS = ["readers-bofm", "readers-tanakh", "readers-gnt", "readers-lxx", "readers-vulgate"]
READER_FILES = ["CLAUDE.md", "3-project/00-index.md"]
TICKED_RE = re.compile(r"`([^`\s<>*|]+)`")      # any backticked token without spaces
LINKED_RE = re.compile(r"\]\(<?([^)>#\s]+)")       # markdown link destinations


def looks_like_path(tok: str) -> bool:
    tok = tok.rstrip(".,;:")
    if tok.startswith(("http", "mailto", "--", "#", "§")) or "=" in tok or "(" in tok:
        return False
    if re.search(r"\.(md|py|json|txt|html|js|yml|yaml|cff|ps1|sh|csv|jsonl|conllu)$", tok):
        return True
    return "/" in tok and tok.endswith("/")          # a folder: `x/y/`


_NAME_INDEX = {}
_INDEX_SKIP = {".git", ".venv", "node_modules", "private", "audio", "_archive",
               "__pycache__", ".obsidian", "parses"}


def name_index(root: Path) -> set:
    """Every file and folder basename under root (heavy/vendored dirs skipped).
    Orientation files cite tier contents bare — `06-skills.md` under a
    `4-process/` heading, `scripts/` inside a `5-machinery/` sentence — so a
    bare name is resolved if it exists anywhere in the repo or in atu-method.
    First run without this reported 48 'broken' pointers, mostly these."""
    if root not in _NAME_INDEX:
        import os
        names = set()
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in _INDEX_SKIP]
            names.update(d + "/" for d in dirnames)
            names.update(filenames)
        _NAME_INDEX[root] = names
    return _NAME_INDEX[root]


def reader_resolve(tok: str, source: Path, repo: Path):
    t = tok.rstrip(".,;:").replace("\\", "/")
    bare = t.rstrip("/").count("/") == 0
    if bare and not t.startswith("~") and (
            t in name_index(repo) or t in name_index(REPOS_DIR / "atu-method")):
        return repo
    cands = []
    if t.startswith("~/"):
        cands.append(HOME / t[2:])
    elif re.match(r"^[A-Za-z]:/", t):
        cands.append(Path(t))
    else:
        cands += [source.parent / t, repo / t, REPOS_DIR / t, HOME / t,
                  repo / "5-machinery" / "scripts" / t]
        if t.startswith("repos/"):
            cands.append(HOME / t)
    return next((c for c in cands if c.exists()), None)


HISTORY_START_RE = re.compile(r"^#{1,6}\s+update protocol", re.I)


def scan_reader_pointers(files_by_repo) -> list:
    broken = []
    for repo, files in files_by_repo:
        for f in files:
            in_fence = False
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                # Below an index's "Update protocol" heading sit dated, append-only
                # history blocks ("Never overwrite history — always append"); a
                # file name there records what existed THEN and is not a pointer.
                if HISTORY_START_RE.match(line):
                    break
                if FENCE_RE.match(line):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                for rx in (TICKED_RE, LINKED_RE):
                    for m in rx.finditer(line):
                        tok = m.group(1)
                        name = tok.rstrip(".,;:").replace("\\", "/").rstrip("/").split("/")[-1]
                        if name in SKIP_PATHS or name in RETIRED_DOCS:   # same retired list as the hub pass
                            continue
                        if looks_like_path(tok) and reader_resolve(tok, f, repo) is None:
                            broken.append((repo.name, f, i, tok.rstrip(".,;:")))
    return broken


def calibrate_reader_pass() -> bool:
    """Both poles, asserted every run. Refuse to report if either fails."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "readers-fake"
        repo.mkdir()
        f = repo / "CLAUDE.md"
        f.write_text("Canon: `~/repos/atu-method/docs/` and `atu-method/00-start-here.md`.\n",
                     encoding="utf-8")
        hits = {tok for _, _, _, tok in scan_reader_pointers([(repo, [f])])}
    must_find = "~/repos/atu-method/docs/" in hits
    must_pass = "atu-method/00-start-here.md" not in hits
    print(f"  [{'PASS' if must_find else 'FAIL'}] dead folder `~/repos/atu-method/docs/` is reported")
    print(f"  [{'PASS' if must_pass else 'FAIL'}] live `atu-method/00-start-here.md` resolves")
    return must_find and must_pass


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--json", metavar="OUT", help="also write every finding, keyed file+ref (no line numbers), for "
                                                  "the scheduled health run's new-vs-waived comparison (m21)")
    args = ap.parse_args()

    print("reader-pass calibration")
    if not calibrate_reader_pass():
        print("MISCALIBRATED — refusing to report")
        return 1
    reader_files = [(REPOS_DIR / r, [REPOS_DIR / r / x for x in READER_FILES
                                     if (REPOS_DIR / r / x).exists()])
                    for r in READERS if (REPOS_DIR / r).exists()]
    reader_broken = scan_reader_pointers(reader_files)

    files = scan_paths()
    broken_paths, broken_anchors, advisory, broken_wiki = [], [], [], []
    heading_cache = {}
    vault = build_vault_index()

    for path in files:
        in_fence = False
        for i, line in enumerate(path.read_text(encoding="utf-8",
                                                errors="replace").splitlines(), 1):
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            for m in PATH_RE.finditer(line):
                ref = m.group(1) or m.group(2) or m.group(3)
                if not ref or is_skip(ref):
                    continue
                if resolve(ref, path) is None:
                    # Code files named in canon prose are overwhelmingly
                    # reader-repo 5-machinery/scripts this hub cannot see; they are advisory,
                    # not failures, so the weekly signal stays actionable.
                    bucket = broken_paths if ref.endswith(".md") else advisory
                    bucket.append((path, i, ref, line.strip()[:110]))

            for m in WIKI_RE.finditer(line):
                tgt, frag = m.group(1).strip(), (m.group(2) or "").strip()
                # A bare slug with no "/" and no ".md" is a MEMORY-style soft
                # link. The memory spec makes those deliberately aspirational:
                # "a [[name]] that doesn't match an existing memory yet is fine;
                # it marks something worth writing later, not an error." So an
                # unresolved bare slug under memories/ is signal, not rot.
                # Anything naming a path or an extension is a file reference and
                # is always validated.
                is_file_ref = "/" in tgt or tgt.endswith(".md")
                in_memories = "memories" in path.relative_to(REPO_ROOT).parts
                base = tgt.split("/")[-1]
                if not base.endswith(".md"):
                    base += ".md"
                # A path-qualified target ("memories/operational/foo") is how
                # Obsidian disambiguates a duplicated basename, so resolve it as
                # a path FIRST — otherwise the only available fix for an
                # ambiguity would still report as ambiguous.
                if "/" in tgt:
                    rel = tgt if tgt.endswith(".md") else tgt + ".md"
                    exact = REPO_ROOT / rel
                    hits = [exact] if exact.exists() else []
                else:
                    hits = vault.get(base, [])
                if not hits:
                    if is_file_ref or not in_memories:
                        broken_wiki.append((path, i, m.group(0),
                                            "no such file in vault"))
                    continue
                if len(hits) > 1:
                    where = ", ".join(h.relative_to(REPO_ROOT).as_posix()
                                      for h in hits)
                    broken_wiki.append((path, i, m.group(0),
                                        f"ambiguous — {where}"))
                    continue
                if frag:
                    target = hits[0]
                    if target not in heading_cache:
                        heading_cache[target] = headings_of(target)
                    hs = heading_cache[target]
                    if hs and frag not in hs and slugify(frag) not in hs:
                        broken_wiki.append((path, i, m.group(0),
                                            "heading not found in target"))

            for m in LINK_RE.finditer(line):
                dest = m.group(1).strip("<>")
                if "#" not in dest or dest.startswith(("http", "mailto")):
                    continue
                fpart, _, frag = dest.partition("#")
                if not frag:
                    continue
                target = path if not fpart else resolve(fpart, path)
                if target is None:
                    continue  # already reported as a broken path
                if target not in heading_cache:
                    heading_cache[target] = headings_of(target)
                hs = heading_cache[target]
                if hs and frag not in hs and slugify(frag) not in hs:
                    broken_anchors.append((path, i, dest, line.strip()[:110]))

    print("=" * 72)
    print("atu-method pointer integrity")
    print("=" * 72)
    print(f"\nFiles scanned: {len(files)}")
    print(f"  broken doc paths: {len(broken_paths)}")
    print(f"  broken anchors:   {len(broken_anchors)}")
    print(f"  broken wikilinks: {len(broken_wiki)}")
    print(f"  advisory (non-.md, likely reader-repo): {len(advisory)}")

    if broken_wiki:
        print("\nBROKEN WIKILINKS")
        for path, line, ref, why in broken_wiki[:30]:
            print(f"  {path.relative_to(REPO_ROOT)}:{line}  {ref}")
            print(f"    {why}")
        if len(broken_wiki) > 30:
            print(f"  ... +{len(broken_wiki) - 30} more")

    for label, items in (("BROKEN DOC PATHS", broken_paths),
                         ("BROKEN ANCHORS", broken_anchors),
                         ("ADVISORY — unresolved non-.md references", advisory)):
        if not items:
            continue
        print(f"\n{label}")
        by_ref = {}
        for path, line, ref, ctx in items:
            by_ref.setdefault(ref, []).append((path, line, ctx))
        for ref, hits in sorted(by_ref.items(), key=lambda kv: -len(kv[1])):
            print(f"  {ref}  ({len(hits)}x)")
            for path, line, ctx in hits[:3 if not args.verbose else 99]:
                print(f"    {path.relative_to(REPO_ROOT)}:{line}")
                if args.verbose:
                    print(f"      {ctx}")
            if not args.verbose and len(hits) > 3:
                print(f"    ... +{len(hits) - 3} more")

    n_reader_files = sum(len(fs) for _, fs in reader_files)
    print(f"\nREADER ORIENTATION FILES — {n_reader_files} scanned "
          f"(CLAUDE.md + 3-project/00-index.md in {len(reader_files)} reader repos)")
    print(f"  broken reader pointers: {len(reader_broken)}")
    for repo_name, f, line, tok in reader_broken:
        print(f"  {repo_name}/{f.relative_to(REPOS_DIR / repo_name).as_posix()}:{line}  {tok}")

    if args.json:
        import json as _json
        rel = lambda p: p.relative_to(REPO_ROOT).as_posix()  # noqa: E731
        findings = {
            "hub_doc_paths": sorted({f"{rel(p)} -> {ref}" for p, _, ref, _ in broken_paths}),
            "hub_anchors": sorted({f"{rel(p)} -> {ref}" for p, _, ref, _ in broken_anchors}),
            "hub_wikilinks": sorted({f"{rel(p)} -> {ref}" for p, _, ref, _ in broken_wiki}),
            "reader_pointers": sorted({f"{r}/{f.relative_to(REPOS_DIR / r).as_posix()} -> {tok}"
                                       for r, f, _, tok in reader_broken}),
        }
        Path(args.json).write_text(_json.dumps(findings, indent=1, ensure_ascii=False), encoding="utf-8")

    if broken_paths or broken_anchors or broken_wiki or reader_broken:
        print("\nFix the pointer, or add a genuinely-external ref to SKIP_PATHS /"
              " SKIP_PREFIXES.")
        return 1
    print("\nAll pointers and anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
