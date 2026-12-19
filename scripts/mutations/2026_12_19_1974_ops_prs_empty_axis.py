"""#1974 (ops PRs panel): no Y-axis scale over a window with no loop runs.

A window where `ops_trends._bars` says state "empty" has an unknown PR count (#1133), so the
"0 to N" caption, the soft gridline and both tick labels are a scale for data that is not there.
Each row neutralises one of the two `{% if B.state == 'ok' %}` guards in a way that still parses
(always true, or always false), so a red test is red for the behaviour, not for a Jinja error."""

_TPL = "src/astro_ai/templates/admin_ops.html"

_EMPTY = "test_an_all_no_runs_window_draws_no_y_axis_scale"
_OK = "test_a_window_with_runs_keeps_its_y_axis_scale"

_CAPTION = "{% if B.state == 'ok' %}\n      <p class=\"sub\" id=\"prs-axis\">"
_SCALE = "{% if B.state == 'ok' %}\n        <line class=\"grid soft\" x1=\"{{ B.left }}\""

MUTATIONS = [
    ("#1974: the caption guard is always true, so an all-no-runs window prints 'Y axis: ... 0 to N' again",
     _TPL, _CAPTION, _CAPTION.replace("B.state == 'ok'", "B.state"), _EMPTY),
    ("#1974: the scale guard is always true, so an all-no-runs window draws the gridline and tick labels again",
     _TPL, _SCALE, _SCALE.replace("B.state == 'ok'", "B.state"), _EMPTY),
    ("#1974: the scale guard is always false, so a window with runs loses its gridline and tick labels",
     _TPL, _SCALE, _SCALE.replace("B.state == 'ok'", "false"), _OK),
]
