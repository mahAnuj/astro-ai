"""Redesign, step 7: the other tools (tests/test_other_tools_new_look.py)."""

_T = "src/astro_ai/templates/"

MUTATIONS = [
    ("other tools look: the second house is the 2th again", "src/astro_ai/kundli_hi.py",
     "{1: 'st', 2: 'nd', 3: 'rd'}.get(house % 10, 'th')", "'th'", "test_a_house_is_said_the_way_people_say_it"),
    ("other tools look: the slow planets print the bare number", _T + "_gochar_panel.html",
     "n=house_word(g.house_from_moon, lang)", "n=g.house_from_moon", "test_the_slow_planets_say_their_houses_in_words"),
    ("other tools look: a transit does not say which house", "src/astro_ai/i18n.py",
     '"transiting your natal house {n}"', '"transiting your natal house"', "test_a_transit_names_the_house_it_is_in"),
    ("other tools look: a birth time has no label", _T + "muhurat_finder.html",
     '<label for="bride_time" class="block text-base text-bhagya-ink">Birth time</label>', "", "test_every_box_in_a_form_says_what_it_is_for"),
    ("other tools look: an email goes back to 12px", _T + "email/welcome.html",
     "font-size:36px", "font-size:12px", "test_an_email_is_large_enough_to_read"),
    ("other tools look: the long dasha reading goes back to 15px", _T + "dasha_deep_dive.html",
     'text-[18px] leading-[1.75]', 'text-[15px] leading-relaxed', "test_a_written_reading_is_set_in_reading_size"),
    ("other tools look: the daily reading prints the model's marks", _T + "today.html",
     "{{ body | linkify_learn(lang) }}", "{{ body }}", "test_a_reading_has_real_headings"),
    ("other tools look: bold marks stand in a reading as typed", "src/astro_ai/routes/deps.py",
     '_BOLD.sub(r"<strong>\\1</strong>", _POINT.sub("• ", escaped))', '_POINT.sub("• ", escaped)', "test_a_reading_shows_no_marks_of_the_model"),
]
