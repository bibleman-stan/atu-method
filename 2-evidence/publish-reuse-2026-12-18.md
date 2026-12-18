# BoFM publish reuse review, 2026-12-18

The m214 byte comparison remains open. The saved pinned run cannot
supply the cache for the planned unpinned test. Keep the cache check.

## Observations

- Reader main at `5355f08`. Compared all 15 books in each local v5
  edition with that commit by verse key. Only Mosiah 18:13 changed in
  each. Whitespace-separated words agree and the new lines match the
  retained `ce4b624` dry run at that verse. The real publish log records
  a passing v5 recheck and TF label rebuild. This covers local files only.
- In the reader's private m204 build records under
  `parallel-publish-2026-12-18/logs-fastpath`, `s1full.log.json` reports
  exit 0 and 7,009.1 seconds wall time. `s1full.log` attributes 5,717
  seconds to the engine (82%). The remaining 1,292 seconds include
  other stages. They do not measure a cache hit.
- `s0full.log.err` records Git exit 3221225794 during the snapshot
  after 5,620 engine seconds. Repeating `git rev-parse "HEAD^{tree}"`
  in the same worktree succeeded. Cause unresolved. The partial run
  cannot establish determinism.
- With the reader virtual environment, loaded `engine_state` at
  `1b904cf` and called `reuse_cached(cache, state["env"], list(state["env"]), state["args"])`
  with the saved `110536c` manifest state. Rejected on the scripts
  import directory. Comparing its recorded importable names with
  the target folder identified one addition, `publish_timings.py`.
  The two revisions also differ in implementation. A full fallback
  could compare equal without testing reuse.
- In the staged reader patch both gold and engine-reuse publications
  write `kind=post-engine`. Ran the wiki's `admin/ud_status.py`
  function `fast_publish()` at `f5dfcaf` against a temporary timing
  file. A two-minute full run left the check open. A 45-minute
  post-engine row left it open. Appending a two-minute post-engine row
  with a chapter aggregate closed it. The check cannot distinguish a
  gold publication from the one-verse pin benchmark.

## Acceptance for the next reader run

1. Use a matched pair. In this checkout `git diff --name-only 1b904cf 6b12ac1`
   returns only the final pins file. Reconfirm revisions, clean inputs,
   available resources and the absence of another publisher before running.
2. Capture full references with and without the pin on the same code.
   Test cache reuse in both directions. Require an explicit hit in each
   reuse log before comparing bytes. Treat fallback as a failed benchmark.
   Keep the full recheck until the m215 conditions are met.
3. Compare both v5 editions against the corresponding full run and retain
   timings and gate results. Keep cache-hit duration separate from total
   time to a verified site change.
4. Have the reader record publisher, reuse mode and numeric changed-verse
   count independently of redacted verse labels. The wiki can then require
   a one-verse pin change on the edition publisher with confirmed reuse
   and elapsed time at most 30 minutes. Gold-only and indeterminate
   records should leave this check open.
