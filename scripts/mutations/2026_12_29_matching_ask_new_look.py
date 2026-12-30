"""Redesign, step 6: the matching result and the Ask page (tests/test_matching_ask_new_look.py)."""

_V = "src/astro_ai/match_view.py"
_T = "src/astro_ai/templates/matching_result.html"
_A = "src/astro_ai/templates/ask.html"

MUTATIONS = [
    ("matching look: half a point is drawn as a whole bead", _V,
     '"half" if n < awarded', '"full" if n < awarded', "test_the_beads_are_worth_the_points"),
    ("matching look: the beads are closer together than they are wide", _V,
     '_CENTRE, _RADIUS = 200.0, 168.0', '_CENTRE, _RADIUS = 200.0, 128.0', "test_no_two_beads_on_the_string_touch"),
    ("matching look: a half bead is drawn as an empty one", _T,
     "{%- if state == 'half' %}", "{%- if state == 'some' %}", "test_the_page_draws_the_beads_it_was_given"),
    ("matching look: a check with nothing is left out of the head", _V,
     '"none": [k for k in guna.kootas if k.awarded == 0]', '"none": []', "test_the_head_names_the_checks_with_all_or_no_points"),
    ("matching look: the wrong band is marked", _T,
     "{%- set _on = guna.overall_verdict == verdict %}", "{%- set _on = verdict == 'Uttam' %}", "test_only_the_band_of_the_total_is_marked"),
    ("matching look: the coin shows the rising sign, not the Moon's", _V,
     'if p.name == "Moon")\n    english', 'if p.name == "Sun")\n    english', "test_the_moon_of_each_person_is_the_charts_own"),
    ("ask look: the Hindi page keeps an English button", _A,
     "{% if _hi %}मेरा उत्तर पाएँ{% else %}", "{% if False %}मेरा उत्तर पाएँ{% else %}", "test_the_hindi_ask_page_has_no_english_left_in_it"),
    ("ask look: a refused question is answered in English to a Hindi reader", "src/astro_ai/routes/ask.py",
     '"error": ("कम से कम कुछ शब्दों का प्रश्न लिखिए।" if lang == "hi"', '"error": ("कम से कम कुछ शब्दों का प्रश्न लिखिए।" if lang == "xx"',
     "test_a_refused_question_is_refused_in_the_readers_language"),
    ("matching form: the heart moves again, and off the gap", "src/astro_ai/templates/matching.html",
     "w-10 h-10 rounded-full bg-white", "w-10 h-10 animate-breathe rounded-full bg-white",
     "test_the_heart_between_the_two_people_covers_nobodys_boxes"),
]
