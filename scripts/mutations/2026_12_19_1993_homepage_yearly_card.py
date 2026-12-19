"""#1993: the homepage Yearly card links the public Rashifal hub for a no-chart visitor.

One literal table for this issue, per the one-file-per-area rule."""

MUTATIONS = [
    ("#1993: the homepage Yearly card ignores public_yearly and links the gated URL again",
     "src/astro_ai/templates/index.html",
     'feature_card(_py.href if _py else "/yearly",',
     'feature_card("/yearly",',
     "test_no_chart_homepage_yearly_card_links_the_english_hub_in_december_2026"),
    ("#1993: the homepage Yearly card title shows the calendar year, not the hub's year",
     "src/astro_ai/templates/index.html",
     '(_py.year if _py else current_year())',
     'current_year()',
     "test_no_chart_homepage_yearly_card_links_the_english_hub_in_december_2026"),
    ("#1993: public_yearly stops rolling to next year in December",
     "src/astro_ai/routes/deps.py",
     "today.year + 1 if today.month == 12 else today.year",
     "today.year",
     "test_no_chart_homepage_yearly_card_links_the_english_hub_in_december_2026"),
    ("#1993: the homepage card hard-wires the hub instead of asking public_yearly (no fallback)",
     "src/astro_ai/templates/index.html",
     "{%- set _py = public_yearly(request) %}",
     '{%- set _py = {"year": 2027, "href": "/learn/rashifal-2027/"} %}',
     "test_homepage_yearly_card_falls_back_to_the_gated_link_when_no_hub_exists"),
]
