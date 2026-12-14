# The liveness run dispatches the agent-merge sweep 1h after a QA PASS, not 6h

- **Date:** 2026-12-12
- **PR / issue:** #1828 (cause of the wait: #1687; the dispatch itself: #1759)

## Why, measured

A `qa-pass` PR with a `QA: PASS` on its head, green gates and no hold waited about 6h for a
merge sweep. The `labeled` leg of `agent-merge.yml` is a `startup_failure` with no job and no log
(#1687, 97 runs since 2026-12-03, cause unknown), the `*/30` cron last fired 2026-12-11 21:48Z,
and `scripts/liveness.py` dispatched the recovery sweep only once a PR was `READY_STALE` (6h) past
its PASS. #1823, #1819 and #1826 were MERGEABLE/CLEAN with nine green checks while they waited;
#1816 and #1817 waited 6-8h the same way.

Two thresholds, on purpose:

- `SWEEP_AFTER = timedelta(hours=1)`: when the hourly run dispatches one `agent-merge` sweep. A
  sweep re-reads every merge condition, is idempotent, and costs one workflow run.
- `READY_STALE = timedelta(hours=6)`: when the red `ready-unmerged` [OPS] finding files an issue.
  Unchanged. A finding at 1h would open an issue for every PR in its first hour.

`find()` fills a `due` list from the one place the readiness conditions are written (green gates,
`qa-pass`, no `qa-fail`, a trusted `QA: PASS` naming the head, no hold or a SHA-bound
`chief-cleared`), and `main()` dispatches when `due` is non-empty. A dispatch can therefore happen
with exit code 0 and no finding. The `PENDING` guard (never dispatch over a waiting run), the
one-write-only rule and `dispatch_merge=False` by default are unchanged.

## Rejected

- **Lower `READY_STALE` to 1h.** One threshold would file an issue per PR within its first hour.
- **Dispatch whenever any `qa-pass` PR is open.** Sweeps would go out for PRs with red gates, a
  stale PASS or a hold, which the sweep refuses anyway: a run per hour for nothing.
- **A second readiness pass in `main()`.** Two copies of the conditions drift; this is the
  failure the CLAUDE.md "grep for every copy" rule names.
- **Return `(findings, due)` from `find()`.** It breaks every caller and test that reads the list;
  an optional out-parameter does not.
- **Fix the `labeled` leg.** Authoring a file under `.github/workflows/` is owner act #1, and the
  cause is unobtainable (#1687 stays open for it).
- **A threshold under 1h.** The run is hourly, so it would gain nothing.

## Residue

A PR that agent-merge refuses for a reason liveness cannot see (size, say) draws a no-op sweep
every hour from hour 1, instead of from hour 6. That is cheap and visible in
`gh run list --workflow agent-merge.yml`. The `dispatch_merge_sweep` docstring and its warning
text still say `ready-unmerged` and are slightly stale; a follow-up after #1819, which edits the
same function, merges.

## What would overturn it

The `labeled` leg recovering (#1687), or the `*/30` cron running on time. Either makes the
earlier dispatch redundant and `SWEEP_AFTER` can go back to `READY_STALE`.
