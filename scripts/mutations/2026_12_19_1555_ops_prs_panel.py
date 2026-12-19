"""#1555 (items 1-3, ops PRs panel): the PRs-shipped bars of a window with no loop runs.

Each row undoes one part of the fix and names the test that must go red. The all-no-runs branch of
`ops_trends._bars` is forced off, so an empty window prints "0 PRs ... too few to read" again: an
unknown count shown as a measured zero."""

_TRENDS = "src/astro_ai/ops_trends.py"

_EMPTY = "test_the_bars_are_empty_not_zero_when_no_day_has_runs"
_TPL = "src/astro_ai/templates/admin_ops.html"
_STAMP = "test_a_pr_shipped_on_two_days_is_stamped_with_the_day_it_first_shipped"
_AGE = "test_the_prs_panel_says_how_old_the_cycle_data_is"
_AXIS = "test_the_y_axis_is_named_in_a_caption_above_the_chart"

MUTATIONS = [
    # ---- item 2: no day has runs, so the PR count is unknown, not 0 ---------------------------
    ("#1555: the all-no-runs branch of _bars never fires, so an empty window reads 0 PRs, too few to read",
     _TRENDS, "    if n_runs:\n        low = total < MIN_N", "    if True:\n        low = total < MIN_N", _EMPTY),
    # ---- item 3: a bar's drill stamps the row that first shipped the PR -----------------------
    ("#1555: the bar drill no longer filters rows to its own day, so a PR shipped twice is stamped with its newest row",
     _TPL, "      if (day && r.date_ist !== day) return false;\n", "", _STAMP),
    # ---- item 1: the panel says how old its data is, and what the Y axis counts ---------------
    ("#1555: the PRs panel's cycle-data age span is gone, so the bars carry no as-of",
     _TPL, "        {%- if kpis %} <span class=\"age {{ 'stale' if kpis.as_of.stale }}\">cycle data {{ kpis.as_of.text }}</span>{% endif %}",
     "", _AGE),
    ("#1555: the Y-axis caption above the bars is gone, so the 0 and the top tick carry no unit",
     _TPL, "      <p class=\"sub\" id=\"prs-axis\">Y axis: PRs shipped per IST day, 0 to {{ B.top }}</p>\n", "", _AXIS),
]
