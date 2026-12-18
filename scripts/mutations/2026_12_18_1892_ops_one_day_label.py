"""#1892: a one-day App health window reads "last 1 day", never "last 1 days". Each row re-breaks
one of the two strings and names the test that must go red (tests/test_ops_failures.py). One area
file, a literal list (test_mutation_tables.py requires it)."""

_F = "src/astro_ai/ops_failures.py"

MUTATIONS = [
    ("#1892 failures: the App window text says days for a single day",
     _F, '    return _window_label(days) if _is_int(days) and days else "the selected window"',
     '    return f"last {days} days" if _is_int(days) and days else "the selected window"',
     "test_an_unavailable_app_row_names_the_selected_window"),
    ("#1892 failures: the App not-charted reason says days for a single day",
     _F, 'what = "the picked day" if picked else f"the {_window_label(days)}"',
     'what = "the picked day" if picked else f"{days} days"',
     "test_app_errors_are_not_charted_at_a_short_window"),
]
