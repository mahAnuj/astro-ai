"""#1783 (#1764 slice 5) + #1794 item 1: makar-sankranti and pongal stop prescribing a time and a rite,
nag-panchami and sharad-purnima notes stop repeating the festival's name, and one /learn sentence stops
calling a reckoning a window.

Each row restores one pre-fix wording and names the test that must go red. The two notes are the only text
here the rashifal prompt reads (llm.py `Today is {name} -- {note}`), so those rows cover the LLM path."""

_REG = "src/astro_ai/festival_registry.py"
_MAKAR_PAGE = "src/astro_ai/templates/learn/makar-sankranti-2027.html"
_SHIV_PAGE = "src/astro_ai/templates/learn/maha-shivratri-2027.html"
_BANNED = "test_banned_phrases_are_absent"
_MAKAR = "test_makar_sankranti_bath_is_labelled_a_tradition"
_PONGAL = "test_pongal_first_serving_is_labelled_a_household_custom"
_NOTES = "test_the_two_notes_are_the_rulings_exact_copy_and_labelled"
_NAME = "test_the_note_does_not_repeat_the_festival_name"
_MAKAR_TPL = "test_the_makar_sankranti_template_has_no_sunrise_bath"
_SHIV = "test_maha_shivratri_page_calls_the_window_a_reckoning_in_one_sentence"

MUTATIONS = [
    ("#1783: Makar Sankranti observance prescribes 'Bathe early ... arghya ... at sunrise' again",
     _REG,
     '"Traditionally the day begins with an early bath, at a river where one can be reached, and an offering of water to the Sun. "',
     '"Bathe early, at a river if you can reach one, and offer arghya to the Sun at sunrise. "',
     _BANNED),
    ("#1783: Makar Sankranti observance drops the 'Traditionally' label",
     _REG,
     '"Traditionally the day begins with an early bath,',
     '"The day begins with an early bath,',
     _MAKAR),
    # #1953 removed the Pongal custom lines these four rows anchored on (no source in knowledge/*.md), so each is
    # re-anchored on the disclosure sentence that replaced them and still restores the wording its test bans.
    ("#1783: Pongal first serving is an unlabelled rule again (#1953 re-anchor)",
     _REG,
     '"This site\'s corpus has no statement of how Pongal is kept, so no custom is given "',
     '"The first serving goes to Surya on a banana leaf "',
     _PONGAL),
    ("#1783: Pongal pot is set outdoors 'at sunrise' again (#1953 re-anchor)",
     _REG,
     '"here; a Tamil almanac or temple is the place to read one."',
     '"here; a Tamil almanac or temple is the place to read one. The pot is set outdoors at sunrise."',
     _BANNED),
    ("#1783: Pongal significance thanks 'Surya, to the rain' again (#1953 re-anchor)",
     _REG,
     '"festivals drift."',
     '"festivals drift. The festival is a thanksgiving to Surya, to the rain."',
     _BANNED),
    ("#1783: Pongal observance says 'the boiling over is the point' again (#1953 re-anchor)",
     _REG,
     '"here; a Tamil almanac or temple is the place to read one."',
     '"here; a Tamil almanac or temple is the place to read one. The boiling over is the point."',
     _BANNED),
    ("#1783: Nag Panchami note repeats the festival name again (#1794 item 1)",
     _REG,
     'note_en="Kept as the worship of the Nagas;',
     'note_en="Naga Panchami — Kept as the worship of the Nagas;',
     _NAME),
    ("#1783: Nag Panchami note loses its 'by custom' label",
     _REG,
     "by custom, milk is offered at a Naga image or an anthill.",
     "milk is offered at a Naga image or an anthill.",
     _NOTES),
    ("#1783: Sharad Purnima note repeats the festival name again (#1794 item 1)",
     _REG,
     'note_en="The Ashwina full moon night; by custom kheer',
     'note_en="Sharad Purnima — The Ashwina full moon night; by custom kheer',
     _NAME),
    ("#1783: Sharad Purnima Hindi note loses its 'प्रथा के अनुसार' label",
     _REG,
     "आश्विन पूर्णिमा की रात; प्रथा के अनुसार खीर",
     "आश्विन पूर्णिमा की रात; खीर",
     _NOTES),
    ("#1783: Makar Sankranti page bath bullet says 'at sunrise' again",
     _MAKAR_PAGE,
     "and an offering of water to the Sun.</li>",
     "and an offering of water to the Sun at sunrise.</li>",
     _MAKAR_TPL),
    ("#1783: Maha Shivratri page says the table 'names the observance window' nishita again",
     _SHIV_PAGE,
     "festival table gives the almanac reckoning for the night as nishita (midnight);",
     "festival table names the observance window nishita (midnight);",
     _SHIV),
]
