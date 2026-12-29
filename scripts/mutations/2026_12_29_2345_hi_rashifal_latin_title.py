"""#2345: the Hindi rashifal hub's title and description each carry one Latin form,
"Aaj Ka Rashifal". tests/test_rashifal_grid_readings.py."""

_T = "test_hi_title_and_meta_carry_the_latin_name_once_en_does_not"
_F = "src/astro_ai/templates/rashifal_grid.html"

MUTATIONS = [
    ("#2345: the Hindi title loses its Latin form",
     _F,
     "{% if lang == 'hi' %} (Aaj Ka Rashifal){% endif %}",
     "",
     _T),
    ("#2345: the Hindi description (no readings yet) loses its Latin form",
     _F,
     "आज का राशिफल (Aaj Ka Rashifal) — {{ today_pretty }}। अपनी राशि",
     "आज का राशिफल — {{ today_pretty }}। अपनी राशि",
     _T),
    ("#2345: the Hindi description (readings present) loses its Latin form",
     _F,
     "आज का राशिफल (Aaj Ka Rashifal) — {{ today_pretty }}। सभी",
     "आज का राशिफल — {{ today_pretty }}। सभी",
     _T),
]
