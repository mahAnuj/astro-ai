"""#2018: the Monitoring tab's failing-test line pluralises by count, and the Analytics chart label
names the number of days its total covers (read from the series, not typed).
tests/test_ops_failures.py, tests/test_ops_analytics_page.py."""

_F = "src/astro_ai/ops_failures.py"
_T = "src/astro_ai/templates/admin_ops.html"

MUTATIONS = [
    ("#2018 failures: the failing-test line says '1 failing tests across 1 red PRs' again",
     _F, """text=f"{n_tests} failing test{'' if n_tests == 1 else 's'} across \"""",
     """text=f"{n_tests} failing tests across \"""",
     "test_the_failing_test_line_is_singular_for_one_and_plural_otherwise"),
    ("#2018 failures: the red-unnamed line says '1 open PRs red' again",
     _F, """text=f"{n_red} open PR{'' if n_red == 1 else 's'} red; \"""",
     """text=f"{n_red} open PRs red; \"""",
     "test_the_red_unnamed_line_is_singular_for_one_open_pr"),
    ("#2018 ops: the chart label types '28-day total' whatever the file holds",
     _T, "'Search clicks · daily · ' ~ O.series.n ~ '-day total'",
     "'Search clicks · daily · 28-day total'",
     "test_the_chart_label_names_the_days_the_total_covers"),
]
