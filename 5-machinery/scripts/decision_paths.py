"""Where each repo's decision files live (Stan 2026-12-12: the file name says whose log it is).

Names: <repo>-decision-log.md and <repo>-pending-decisions.md, with repo one of wiki / method / bofm.
Transition shim: until all three repos have renamed, the old names (Decision-Log.md,
Pending-Decisions.md) still resolve. Remove OLD_FALLBACK once the three repos have moved.
"""
from pathlib import Path

NEW = {"decision": "{p}-decision-log.md", "pending": "{p}-pending-decisions.md"}
OLD = {"decision": "Decision-Log.md", "pending": "Pending-Decisions.md"}
OLD_FALLBACK = True


def decision_file(root, prefix, kind="decision"):
    """root: the repo folder; prefix: wiki | method | bofm; kind: decision | pending.
    Returns the new-name path if it exists, else the old-name path if that exists
    (fallback), else the new-name path (so a missing file is reported by its new name)."""
    root = Path(root)
    new = root / NEW[kind].format(p=prefix)
    if new.exists() or not OLD_FALLBACK:
        return new
    old = root / OLD[kind]
    return old if old.exists() else new


def _selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        assert decision_file(d, "method").name == "method-decision-log.md"          # nothing there: new name
        (d / "Decision-Log.md").write_text("x")
        assert decision_file(d, "method").name == "Decision-Log.md"                  # old only: fallback
        (d / "method-decision-log.md").write_text("x")
        assert decision_file(d, "method").name == "method-decision-log.md"          # both: new wins
        assert decision_file(d, "bofm", "pending").name == "bofm-pending-decisions.md"
    print("decision_paths selftest ok")


if __name__ == "__main__":
    _selftest()
