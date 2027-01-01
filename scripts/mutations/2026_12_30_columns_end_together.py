"""2026-12-30: the two columns of the home page's first section end together."""

_I = "src/astro_ai/templates/index.html"

MUTATIONS = [
    ("columns: the 2027 card stands under the saved charts again, beside an empty half", _I,
     "{% with campaign_wide = has_charts %}", "{% with campaign_wide = false %}",
     "test_with_a_saved_chart_the_2027_card_is_a_band_under_both_columns"),
    ("columns: a new visitor's form stands alone and the 2027 card is a band", _I,
     "{% with campaign_wide = has_charts %}", "{% with campaign_wide = true %}",
     "test_without_a_chart_the_2027_card_fills_the_column_under_the_short_form"),
    ("columns: after the campaign the space under the form stays empty", _I,
     "{% set intro_under_form = not has_charts and not campaign_2027 %}", "{% set intro_under_form = false %}",
     "test_the_introduction_moves_under_the_form_only_when_nothing_else_stands_there"),
    ("columns: the introduction is said twice", _I,
     "{% if not intro_under_form %}{{ introduction }}{% endif %}", "{{ introduction }}",
     "test_the_introduction_moves_under_the_form_only_when_nothing_else_stands_there"),
    ("columns: the browser check no longer minds an empty column", "scripts/verify_empty_columns.py",
     'if f["empty"] > LIMIT]', 'if f["empty"] > LIMIT + 900]',
     "test_the_browser_check_can_fail_and_looks_as_every_kind_of_visitor"),
    ("columns: the browser check measures while a page's parts are still fading in", "scripts/verify_empty_columns.py",
     "page.evaluate(STAND_STILL)", "pass",
     "test_the_browser_check_measures_a_page_that_stands_still"),
]
