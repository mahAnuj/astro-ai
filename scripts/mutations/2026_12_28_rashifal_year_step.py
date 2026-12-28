"""Today's reading leads on to the same sign's 2027 story (docs/decisions/2026-12-28-today-to-2027-step.md)."""

_STEP = "src/astro_ai/templates/_rashifal_year_step.html"
_SINGLE = "src/astro_ai/templates/rashifal_single.html"
_GRID = "src/astro_ai/templates/rashifal_grid.html"
_YEAR = "test_the_reading_carries_the_signs_own_year"

MUTATIONS = [
    ("year step: the sign page loses the 2027 link above the reading",
     _SINGLE, """{% with step = 'switch' %}{% include "_rashifal_year_step.html" %}{% endwith %}""", "", _YEAR),
    ("year step: the headline is the story's second paragraph, not its first line",
     _STEP, "_story.split('</p>')[0]", "_story.split('</p>')[1]", _YEAR),
    ("year step: every sign on the hub opens Aries",
     _GRID, '<a href="{{ lang_prefix }}/rashifal/{{ slug }}"', '<a href="{{ lang_prefix }}/rashifal/aries"',
     "test_a_tap_opens_the_signs_page"),
]
