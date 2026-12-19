"""#1555 (items 1-3, ops PRs panel): the PRs-shipped bars of a window with no loop runs.

Each row undoes one part of the fix and names the test that must go red. The all-no-runs branch of
`ops_trends._bars` is forced off, so an empty window prints "0 PRs ... too few to read" again: an
unknown count shown as a measured zero."""

_TRENDS = "src/astro_ai/ops_trends.py"

_EMPTY = "test_the_bars_are_empty_not_zero_when_no_day_has_runs"

MUTATIONS = [
    # ---- item 2: no day has runs, so the PR count is unknown, not 0 ---------------------------
    ("#1555: the all-no-runs branch of _bars never fires, so an empty window reads 0 PRs, too few to read",
     _TRENDS, "    if n_runs:\n        low = total < MIN_N", "    if True:\n        low = total < MIN_N", _EMPTY),
]
