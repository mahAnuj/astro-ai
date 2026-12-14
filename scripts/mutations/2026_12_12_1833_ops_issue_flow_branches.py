"""#1833: the Issue-flow panel's one skipped-days sentence prints in EVERY branch (the chart, the
empty window, the error), because a dropped day is what makes a window look empty. One copy only,
hoisted to the top of the panel body; a second copy would make the #1560 anchor count 2.
tests/test_ops_series_row_tolerance.py."""

_H = "src/astro_ai/templates/admin_ops.html"

_HOIST = '    <div class="body">\n    {% if F and F.skipped_days %}<p class="lbl"'

MUTATIONS = [
    ("#1833: the skipped-days line is pushed back into the chart branch, so an empty window with "
     "a dropped day is silent again",
     _H, _HOIST,
     '    <div class="body">\n    {% if F and F.skipped_days and not F.empty %}<p class="lbl"',
     "test_the_empty_window_still_names_a_dropped_day"),
]
