"""Redesign, step 5: the kundli result (tests/test_kundli_new_look.py)."""

_V = "src/astro_ai/chart_view.py"
_R = "src/astro_ai/templates/result.html"
_S = "src/astro_ai/templates/_kundli_sky.html"
_J = "src/astro_ai/static/js/kundli.js"

MUTATIONS = [
    ("kundli look: houses are counted from Aries, not from the Lagna", _V,
     "sign = (first + n - 1) % 12", "sign = (n - 1) % 12",
     "test_each_house_names_its_sign_its_planets_and_its_ruler"),
    ("kundli look: a planet at the end of a sign is drawn in the next one", _V,
     "return int((_sign(rashi) * 30 + degrees % 30) * 10) / 10", "return round(_sign(rashi) * 30 + degrees % 30 + 0.9)",
     "test_the_folding_sky_holds_the_same_signs_as_the_chart"),
    ("kundli look: Rahu and Ketu are marked retrograde on every chart", _V,
     'if p.retrograde and p.name not in ("Rahu", "Ketu"):', "if p.retrograde:",
     "test_the_marks_beside_a_planet_are_the_ones_the_reading_is_given"),
    ("kundli look: a house is described with a frightening word", _V,
     '("Change", "sudden turns,', '("Death", "sudden turns,',
     "test_no_house_is_described_with_a_frightening_word"),
    ("kundli look: two cells of the chart are the same", _V,
     '"200,398 299,299 398,398"', '"2,398 101,299 200,398"',
     "test_every_house_can_be_pressed_on_the_chart_and_under_it"),
    ("kundli look: the sky is printed as an empty box", _S,
     'lg:mt-0 no-print" data-kundli-sky', 'lg:mt-0" data-kundli-sky',
     "test_the_sky_says_what_it_shows_and_is_left_out_of_print"),
    ("kundli look: the fold ignores a visitor who asked for less motion", _J,
     "if (calm.matches || !length)", "if (!length)",
     "test_a_visitor_who_asked_for_less_motion_gets_the_kundli_at_once_and_others_see_it_fold"),
    ("kundli look: a link in the row points at nothing", _R,
     '<section id="planets" class="scroll-mt-20">', '<section class="scroll-mt-20">',
     "test_the_row_of_links_only_points_at_what_is_on_the_page"),
    ("kundli look: the sky is hidden from everyone who has just sent the birth form", _S,
     "<style>@media (scripting:none){[data-kundli-sky]{display:none}}</style>", "<noscript><style>[data-kundli-sky]{display:none}</style></noscript>",
     "test_no_template_hides_anything_with_a_style_inside_noscript"),
]
