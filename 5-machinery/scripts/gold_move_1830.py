"""Move Stan's frozen line marks onto the 1830 words (w346 (a), Stan 2026-12-19): which verses move, which go back to them.

A verse goes back when a changed word stands directly before or after one of their breaks, or a word came or went exactly at
the break. It also goes back when the words beside a break could be matched in two equally good ways. Every other changed verse
moves without asking. A spelling difference (marvelous / marvellous) is not a changed word, but only word for word and only for
a pair classed as spelling in 2-evidence/align-1830/classified.tsv. Verses whose words are the same are counted and not listed.

Reads the frozen copies of the development chapters and of test chapters that have had their one score; a sealed chapter is
never opened (w304). A place marked unsure is not a break: it never sends a verse back, and its position is carried in its
own columns (the site follows the engine there). Writes two private
files beside the 1830 text, never inside a repository, and prints totals only:
  gold-move.tsv          the verses to act on
  gold-move-pending.tsv  the same list for verses awaiting a blind retest: not to be shown or named until it is done (w323)
Line starts are word numbers within the verse, counted from 1 (column n of words.tsv). "?" marks a start with no single
answer in the 1830 words; only returned verses have one.

Stan's answers on returned verses are read from answers-w346-wiki.tsv beside the text (atu-nlp-wiki writes it): an answered
verse becomes moved, with the line starts of the answer. "keep" must match the starts worked out here, except at a "?".

Usage: py -3 -I -X utf8 5-machinery/scripts/gold_move_1830.py --base DIR [--public]
--public names the files gold-move-public.tsv and gold-move-public-pending.tsv, for the text the site will show (w366).
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import align_1830 as A  # noqa: E402
from gold_challenges import load_words  # noqa: E402
from gold_snapshot import frozen_payload, local_config, retest_pending, scored  # noqa: E402

BOOKS = {"1 Ne": "1 Nephi", "2 Ne": "2 Nephi", "3 Ne": "3 Nephi", "4 Ne": "4 Nephi", "Hel": "Helaman", "Morm": "Mormon",
         "Moro": "Moroni"}


def place(gap, ops):
    """The 1830 gap for a gap in the old words, or None when a change leaves no single answer. Gap g is before word g."""
    shift = 0
    for _, i1, i2, j1, j2 in ops:
        if gap < i1:
            break
        if gap > i2:
            shift = j2 - i2
            continue
        if i1 == i2:
            return None if gap == i1 else gap + shift
        if gap == i1:
            return j1
        if gap == i2:
            return j2
        return j1 + gap - i1 if i2 - i1 == j2 - j1 else None
    return gap + shift


def matched(old, new, same):
    """({old word: new word} matched in every best alignment, {old words matched differently in different ones}).
    The method of certain() in atu-nlp-wiki's admin/edu-test/score1830.py."""
    n, m = len(old), len(new)
    f, g = [[0] * (m + 1) for _ in range(n + 1)], [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            f[i + 1][j + 1] = f[i][j] + 1 if same(old[i], new[j]) else max(f[i][j + 1], f[i + 1][j])
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            g[i][j] = g[i + 1][j + 1] + 1 if same(old[i], new[j]) else max(g[i + 1][j], g[i][j + 1])
    rank = {}
    for i in range(n):
        for j in range(m):
            if same(old[i], new[j]) and f[i][j] + 1 + g[i + 1][j + 1] == f[n][m]:
                rank.setdefault(f[i][j], []).append((i, j))
    return dict(x[0] for x in rank.values() if len(x) == 1), {i for x in rank.values() if len(x) > 1 for i, _ in x}


def move(old, new, breaks, spelling=frozenset()):
    """(status, changes, changes at a break, new gaps) for one verse; status is same, moved or returned. A break moves without
    asking only when the words on both sides of it are matched with certainty and still stand together."""
    if old == new:
        return "same", [], [], list(breaks)
    ops = A.diff(old, new)
    show = [f"{' '.join(old[i1:i2]) or '(none)'} > {' '.join(new[j1:j2]) or '(none)'}" for _, i1, i2, j1, j2 in ops]
    sure, doubt = matched(old, new, lambda a, b: a == b or (a, b) in spelling)
    at, to = [], []
    for g in breaks:
        if g - 1 in sure and g in sure and sure[g] == sure[g - 1] + 1:
            to.append(sure[g])
            continue
        near = [s for s, o in zip(show, ops) if o[1] <= g <= o[2]]
        unclear = {g - 1, g} & doubt
        at += [s for s in near if s not in at] + (["two ways to match the words here"] if unclear and not near else [])
        to.append(None if unclear else place(g, ops))
    return ("returned" if at or None in to else "moved"), show, at, to


def answered(answer, starts, own, size):
    """The 1830 line starts (counted from 1) of an answered verse; stops on an answer that cannot be right."""
    got = [int(x) for x in starts.split()]
    ok = got == sorted(set(got)) and all(1 < x <= size for x in got)
    if answer == "keep":
        ok = ok and len(got) == len(own) and all(o is None or o + 1 == g for o, g in zip(own, got))
    if not ok:
        raise SystemExit("refused: an answer in answers-w346-wiki.tsv does not fit its verse")
    return got


def calibrate():
    assert answered("keep", "4 9", [3, None], 12) == [4, 9]
    for bad in (("keep", "5 9", [3, None], 12), ("keep", "4", [3, 8], 12), ("change", "9 4", [3, 8], 12), ("change", "4 13", [3], 12)):
        try:
            answered(*bad)
        except SystemExit:
            continue
        raise AssertionError(f"a wrong answer was accepted: {bad}")
    old = "and he went up and they who saw him were glad".split()
    sp = {("glad", "gladde")}
    new = "and he went up and they which saw him were gladde".split()
    assert move(old, old, [4], sp) == ("same", [], [], [4])
    assert move(old, new, [4], sp)[0] == "moved", "a change away from the break must move"
    assert move(old, new, [6], sp)[0] == move(old, new, [7], sp)[0] == "returned", "a changed word beside the break"
    assert move(old, new, [10], sp)[0] == "moved" and move(old, new, [10])[0] == "returned", "only a listed spelling is no change"
    ins = "and it came to pass that he went up and they who saw him were glad".split()
    assert move(old, ins, [4, 5], sp)[::3] == ("moved", [9, 10])
    assert move(old, "and he went up and that they who saw him were glad".split(), [5], sp)[3] == [None]
    assert move(old, "and he up and they who saw him were glad".split(), [4], sp)[3] == [3]
    # CodAM 2026-12-19: either "go" may be the one that went or came; and "an ice box" is not a spelling of "a nice box"
    assert move("we go go home".split(), "we go home".split(), [1])[0] == "returned"
    assert move("we go home".split(), "we go go home".split(), [1])[0] == "returned"
    assert move("an ice box".split(), "a nice box".split(), [1])[0] == "returned"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--public", action="store_true")
    args = ap.parse_args()
    base, stem = Path(args.base).resolve(), "gold-move-public" if args.public else "gold-move"
    calibrate()
    if any((p / ".git").exists() for p in [base, *base.parents]):
        raise SystemExit("refused: the folder is inside a repository (frozen verses are private)")
    raw = (base / "words.tsv").read_bytes()
    man = (base / "manifest.json").read_bytes()
    if json.loads(man)["sha256"]["words.tsv"] != hashlib.sha256(raw).hexdigest():
        raise SystemExit("refused: words.tsv does not match the manifest")
    new = {}
    for r in csv.DictReader(raw.decode("utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
        new.setdefault(f"{r['book']} {r['verse']}", []).extend(A.words(r["form"]))
    spelling = set()
    with (A.HUB / "2-evidence/align-1830/classified.tsv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            a, b = r["2020"].split(), r["1830"].split()
            if r["class"] == "spelling" and len(a) == len(b) == 1:
                spelling.add((a[0], b[0]))

    cfg = local_config()
    S = json.loads((Path(cfg["gold"]) / "gold-study-state.json").read_text(encoding="utf-8"))
    pending, lists, tot = retest_pending(S), {False: [], True: []}, Counter()
    published = {}
    for e in sorted(json.loads((A.HUB.parent / "readers-bofm/data/gold/gold.json").read_text(encoding="utf-8"))["entries"],
                    key=lambda e: e["version"]):
        published[e["chapter"]] = e["verses"]
    sealed, checked = 0, 0
    af, answers = base / "answers-w346-wiki.tsv", {}
    if af.exists():
        with af.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["verse"] in answers:
                    raise SystemExit("refused: a verse is answered twice")
                answers[r["verse"]] = (r["answer"], r["line starts 1830"])
    for ch, sec in (S.get("sections") or {}).items():
        if S["split"].get(ch) != "dev" and not scored(cfg["gold"], ch):
            sealed += 1
            continue
        body, fname, _ = frozen_payload(cfg["gold"], ch, sec)
        if body is None:
            raise SystemExit(f"refused: {ch} has no readable frozen copy")
        words, book = load_words(cfg["data"], fname.split("-v")[0]), ch.rsplit(" ", 1)[0]
        for ref, marks in json.loads(body)["gold"].items():
            old, starts, unsure_at = [], [], []
            for k, w in enumerate(words[ref]):
                if k and marks.get(str(k)) in ("b", "u"):
                    (starts if marks[str(k)] == "b" else unsure_at).append(len(old))
                old += A.words(w)
            cv = ref.rsplit(" ", 1)[1]
            status, show, at, to = move(old, new[f"{BOOKS.get(book, book)} {cv}"], starts, spelling)
            wait, note = ref in pending, ""
            if ref in answers:
                if wait or status != "returned":
                    raise SystemExit("refused: an answer is for a verse that was not returned")
                note, starts_new = answers.pop(ref)
                to = [g - 1 for g in answered(note, starts_new, to, len(new[f"{BOOKS.get(book, book)} {cv}"]))]
                status = "moved"
                tot["answered", note] += 1
            tot["pending" if wait else "gold", status] += 1
            shown = (published.get(ch) or {}).get(ref)
            if shown is not None:
                n, p = 0, []
                for line in shown:
                    p.append(n)
                    n += len(A.words(line))
                if n != len(old) or not set(p[1:]) ^ set(starts) <= set(unsure_at):
                    raise SystemExit(f"refused: a verse of {ch} has other breaks in the published gold")
                checked += 1
            if status != "same":
                at1 = lambda gs: " ".join("?" if g is None else str(g + 1) for g in gs)  # noqa: E731
                lists[wait].append((ref, status, "; ".join(show), "; ".join(at), at1(starts), at1(to),
                                    at1(unsure_at), at1(place(g, A.diff(old, new[f"{BOOKS.get(book, book)} {cv}"])) for g in unsure_at), note))
    if answers:
        raise SystemExit(f"refused: {len(answers)} answers match no frozen verse")
    head = ("verse\tstatus\tchanges (today > 1830)\tchanges at a break\tline starts today\tline starts 1830\t"
            "unsure today\tunsure 1830\tStan's answer\n")
    for wait, fn in ((False, f"{stem}.tsv"), (True, f"{stem}-pending.tsv")):
        (base / fn).write_text(head + "".join("\t".join(r) + "\n" for r in lists[wait]), encoding="utf-8", newline="\n")
    print("text manifest", hashlib.sha256(man).hexdigest()[:12])
    print({f"{a} {b}": n for (a, b), n in sorted(tot.items())}, "| sealed chapters not read:", sealed)
    print("checked against the published gold:", checked)


if __name__ == "__main__":
    main()
