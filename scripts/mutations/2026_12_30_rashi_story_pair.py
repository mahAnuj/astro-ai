"""2026-12-30: Rahu and Ketu told as one pair, and each stretch of the year tied to the one it comes from or goes back to."""

_ENGINE = "src/astro_ai/rashi_story.py"
_WORDS = "src/astro_ai/rashi_story_text.py"
_PAIR = "test_rahu_and_ketu_are_told_as_one_pair_with_the_help_and_the_duty_the_sky_gives"
_LINK = "test_each_stretch_is_tied_to_the_one_it_comes_from_or_goes_back_to"

MUTATIONS = [
    ("rashi story pair: Jupiter's help is told while it looks at Ketu", _ENGINE,
     'and r in looks_at(p, w.house[p])) for p in MOVERS}', 'and k in looks_at(p, w.house[p])) for p in MOVERS}', _PAIR),
    ("rashi story pair: help and duty change places", _ENGINE,
     '(("Jupiter", "help"), ("Saturn", "duty"))', '(("Saturn", "help"), ("Jupiter", "duty"))', _PAIR),
    ("rashi story pair: only the first of two helped stretches is named", _ENGINE,
     "    for key in keys[1:]:\n", "    for key in []:\n", _PAIR),
    ("rashi story pair: Ketu's line comes without its place across from Rahu", _ENGINE,
     'Sentence(_say("opposite", {"line": words("Ketu", k, "line").text}), nodes)]', 'words("Ketu", k, "line")]', _PAIR),
    ("rashi story pair: a pair sentence loses its place in the shared words", _WORDS,
     '"{When}, new openings may find the best support', '"New openings may find the best support',
     "test_every_planet_has_words_for_every_house"),
    ("rashi story pair: a promise in the pair's words", _WORDS,
     "new openings may find the best support", "new openings will find the best support",
     "test_nothing_is_promised_and_nobody_is_frightened"),
    ("rashi story link: a stretch is no longer tied to another", _ENGINE,
     "        said += [link for planet in movers", "        [link for planet in movers", _LINK),
    ("rashi story link: the day of the return is the day of the move", _ENGINE,
     '"day": (_day(back.start, EN), _day(back.start, HI))', '"day": (_day(ws[i].start, EN), _day(ws[i].start, HI))', _LINK),
    ("rashi story link: a hard place is called only a pause", _ENGINE,
     '("_good" if good(planet, left) else "_both"', '("_good" if not good(planet, left) else "_both"', _LINK),
    ("rashi story link: a planet that is already back is told to come back", _ENGINE,
     "    if now in [w.house[planet] for w in ws[:i]]:\n", "    if False:\n", _LINK),
]
