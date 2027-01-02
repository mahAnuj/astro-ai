"""The site writes the chart facts of a dasha reading, and the model only what they mean (2027-01-01)."""

_F = "src/astro_ai/dasha_facts.py"
_L = "src/astro_ai/llm.py"
_R = "src/astro_ai/routes/dasha.py"
_T = "src/astro_ai/templates/dasha_deep_dive.html"
_OUT = "test_a_sentence_that_states_the_chart_is_taken_out"
_STAYS = "test_a_sentence_about_the_meaning_stays"
_WHERE = "test_the_page_says_where_each_running_planet_is_and_what_it_rules"
_DATES = "test_the_dates_and_what_comes_next_are_the_computed_ones"
_PAIR = "test_the_two_planets_are_read_together"
_LAST = "test_a_reading_that_names_the_wrong_next_period_is_caught"
_PAGE = "test_the_site_writes_the_chart_facts_of_a_dasha_reading"
_BUSY = "test_the_chart_facts_and_remedies_are_shown_when_the_model_cannot_write"
_REMEDIES = "test_the_dasha_remedies_come_from_our_sources"

MUTATIONS = [
    # What the page says.
    ("dasha page: houses are counted from Aries, not the Lagna", _F, "RASHI_LORDS[(lagna + n) % 12] == planet", "RASHI_LORDS[n] == planet",
     "test_every_house_gets_the_ruler_of_its_sign"),
    ("dasha page: Saturn aspects only its 7th", _F, '"Saturn": (3, 10)}', '"Saturn": ()}', _WHERE),
    ("dasha page: 'it' after a neighbour is named reads as the neighbour", _F, 'out.append(f"{_cap(_the(name))} aspects {seen}.")',
     'out.append(f"It aspects {seen}.")', _WHERE),
    ("dasha page: an exalted planet is said to be held back", _F, '("EXALTED", "It is exalted there', '("DEBILITATED", "It is exalted there',
     "test_dignity_is_said_as_the_source_has_it"),
    ("dasha page: a combust planet is not said to be", _F, 'if any(tag.startswith("COMBUST") for tag in tags):', "if False:",
     "test_dignity_is_said_as_the_source_has_it"),
    ("dasha page: a house is for something the source does not say", _F, '(("marriage", "partnerships")', '(("wedding", "partnerships")',
     "test_each_house_and_planet_stands_for_what_the_source_says"),
    ("dasha page: the model is given a meaning the source does not hold", _F, '"Saturn": "service, discipline, delays"',
     '"Saturn": "service, discipline, wealth"', "test_each_house_and_planet_stands_for_what_the_source_says"),
    ("dasha page: Rahu and Saturn are enemies", _F, '_NODE_FRIENDS: Final = ("Venus", "Saturn")', '_NODE_FRIENDS: Final = ("Venus",)',
     "test_every_friendship_is_the_one_in_the_source"),
    ("dasha page: both sides get the first one's view", _F, "_planet_relationship(b, a)", "_planet_relationship(a, b)",
     "test_every_friendship_is_the_one_in_the_source"),
    ("dasha page: one planet's aspect is given to the other", _F, "if looks[0] == a else (two, one)", "if looks[0] != a else (two, one)", _PAIR),
    ("dasha page: the Moon is written without its article", _F, "    one, two = (one, two) if hi else (_the(one), _the(two))\n", "",
     "test_every_friendship_is_the_one_in_the_source"),
    ("dasha page: the Hindi sentence repeats the label", _F, 'return f"{name} {chart_name(p.rashi, lang)} राशि में है',
     'return f"आपकी जन्म कुंडली में {name} {chart_name(p.rashi, lang)} राशि में है', _WHERE),
    ("dasha page: a planet that rules both periods is its own friend", _F, "    if a == b:\n        return f\"", "    if False:\n        return f\"", _PAIR),
    ("dasha page: the next period is the next Mahadasha", _F, "n = dasha.upcoming_antardashas[0]", "n = dasha.next_mahadasha", _DATES),
    ("dasha page: a birth period is said to begin at birth", _F, "bool(dasha.sequence) and dasha.active_index == 0", "False", _DATES),
    # What the model is sent and may say.
    ("dasha: the model is not told what the page says", _F, '        f"{shown}\\n\\n"\n', "", "test_the_model_is_given_what_the_page_says_and_no_more_of_the_chart"),
    ("dasha rule: a house number passes", _F, '    re.compile(r"\\d"),\n', "", _OUT),
    ("dasha rule: a sign passes", _F, "    _word(_SIGNS),\n", "", _OUT),
    ("dasha rule: a length of time passes", _F, "(?:years?|months?|weeks?|decades?)", "(?:decades?)", _OUT),
    ("dasha rule: a planet that is not running passes", _F, "    if named - lords_of_part(dasha, part):", "    if False:", _OUT),
    ("dasha rule: a strong Saturn passes", _F, "(?:strong|weak|powerful|afflicted|dignified)", "(?:dignified)", _OUT),
    ("dasha rule: a ruler of a career passes", _F, "|er of|ers of|ing) \\w+|rulers?|owns?", "|ing) \\w+|owns?", _OUT),
    ("dasha rule: friends and enemies pass", _F, "and _FRIENDS.search(sentence):", "and False:", _OUT),
    ("dasha rule: the two periods may be swapped", _F, "if any(p not in (dasha.mahadasha.lord, after) for p in named", "if any(False for p in named", _OUT),
    ("dasha rule: bold marks and narrow spaces hide a sentence", _F, "    sentence = sentence.translate(_AS_TYPED)\n", "", _OUT),
    ("dasha rule: Sunday counts as the Sun", _F, '(?:{names})(?![\\w\\u0900-\\u0963])", flags)', '(?:{names})", flags)', _STAYS),
    ("dasha rule: 'every aspect of your work' is an aspect", _F, "aspect(?:s|ed|ing)?(?= (?:on|", "aspect(?:s|ed|ing)?(?= (?:of|on|", _STAYS),
    ("dasha rule: the lord of a period is a house ruler", _F, "(?<!महादशा )(?<!अंतर्दशा )(?<!दशा )", "", _STAYS),
    ("dasha rule: the last part may not name the next planet", _F, "    if part == PARTS - 1:", "    if False:", _LAST),
    ("dasha rule: the next period may be given another planet", _F, "and coming not in named", "and False", _LAST),
    ("dasha: a sentence that states the chart is shown", _L, "any(says_a_chart_fact(s, dasha, part) for s in", "any(False for s in", _PAGE),
    ("dasha: the model's mantra is shown", _L,
     'reading_guard.without_mantras_or_gems(reading_guard.without_sade_sati(body, "dasha"), "dasha")',
     'reading_guard.without_sade_sati(body, "dasha")', _REMEDIES),
    ("dasha: remedies under a new title stand beside ours", _L, "if not _OWN_REMEDIES.search(title)][:PARTS]", "if not _OWN_REMEDIES.search(title)]",
     "test_a_reading_about_the_meaning_is_asked_for_once"),
    ("dasha: remedies written first push every meaning under the wrong facts", _L, " if not _OWN_REMEDIES.search(title)][:PARTS]", "][:PARTS]",
     "test_a_reading_about_the_meaning_is_asked_for_once"),
    ("dasha: meanings are shown though nothing says which part each is for", _L, "    if len(bodies) < PARTS:", "    if False:",
     "test_nothing_is_kept_when_two_tries_hold_too_little"),
    ("dasha: every reading costs a second call", _L, "        if enough(best) == PARTS:", "        if False:",
     "test_a_reading_about_the_meaning_is_asked_for_once"),
    ("dasha: the worse of two tries is kept", _L, "if enough(parts) >= enough(best):", "if True:", "test_the_better_of_two_tries_is_kept"),
    ("dasha: a reading with nothing left in it is saved", _L, "    if enough(best) < 3:", "    if False:",
     "test_nothing_is_kept_when_two_tries_hold_too_little"),
    # The page.
    ("dasha page: the facts are in English on the Hindi page", _R, "page_facts(natal, dasha, lang)", 'page_facts(natal, dasha, "en")', _PAGE),
    ("dasha page: no remedies are added", _R, "    if remedies:", "    if False:", _REMEDIES),
    ("dasha page: a busy model takes the facts away too", _R, "        unavailable = True\n", "        raise\n", _BUSY),
    ("dasha page: the facts are left out", _T, "      {% if facts %}", "      {% if false %}", _PAGE),
    ("dasha page: nothing says that the longer reading is missing", _T, "  {% if reading_unavailable %}", "  {% if false %}", _BUSY),
]
