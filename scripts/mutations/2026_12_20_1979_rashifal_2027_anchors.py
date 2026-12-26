"""#1979 slice 4: the per-sign anchors on both yearly hubs, the English jump list, the Hindi FAQ, and the link
from each daily sign page to its own sign's anchor.

Each row breaks one claim and names the test that must go red. The sweep runs the WHOLE suite per row, so the
named test is the one that was designed to catch it, not the only one that may. Rows that could not be made
red were dropped rather than kept green."""

_EN = "src/astro_ai/templates/learn/rashifal-2027.html"
_HI = "src/astro_ai/templates/hi/rashifal-2027.html"
_SINGLE = "src/astro_ai/templates/rashifal_single.html"

_A = "tests/test_rashifal_2027_anchors_1979.py"
_H = "tests/test_rashifal_2027_hi_claims.py"

_IDS = "test_english_h3_ids_are_the_twelve_slugs_in_order_each_on_its_own_sign"
_UNIQUE = "test_every_id_on_the_english_hub_is_unique"
_JUMP = "test_jump_list_links_each_sign_once_in_order_and_every_target_resolves"
_HEADINGS = "test_no_heading_or_title_text_was_edited"
_HI_ROWS = "test_hindi_row_ids_are_the_twelve_slugs_each_on_its_own_row"
_LINK = "test_sign_page_links_its_own_sign_in_its_own_language"
_ALIAS = "test_alias_url_links_the_canonical_fragment"
_LANGS = "test_each_language_links_only_its_own_hub_fragment"
_FAQ_LD = "test_hindi_faq_is_three_entries_and_the_json_ld_says_exactly_the_visible_text"
_FAQ_Q1 = "test_hindi_faq_q1_says_the_computed_sade_sati_signs"
_FAQ_Q3 = "test_hindi_faq_q3_signs_are_the_ephemeris_signs_and_it_carries_no_date"
_FAQ_DATES = "test_hindi_faq_dates_are_the_two_saturn_ingresses"
_FAQ_SUBSET = "test_hindi_faq_is_a_subset_of_the_english_faq"

_HEAD = "src/astro_ai/templates/_rashifal_year_head.html"
_SIGN_LINK = ('href="{{ hindi_url(\'/rashifal/2027\') if lang == \'hi\' else \'/rashifal/2027\' }}'
              '#{{ rashi_slug }}{{ \'-2027\' if lang == \'hi\' }}"')

MUTATIONS = [
    ("#1979: Aries's section id is the Sanskrit name, not the canonical slug the daily page links to",
     _EN, '<h3 id="aries" class="scroll-mt-20">Aries', '<h3 id="mesha" class="scroll-mt-20">Aries', _IDS),
    ("#1979: Taurus's section takes Gemini's id (a duplicate id, and Taurus loses its own)",
     _EN, '<h3 id="taurus"', '<h3 id="gemini"', _IDS),
    ("#1979: Aries's section loses the sticky-nav offset, so the jump lands under the nav",
     _EN, '<h3 id="aries" class="scroll-mt-20">', '<h3 id="aries">', _IDS),
    ("#1979: the sign grid drops the Pisces link",
     _HEAD, "              'pisces': 'Meena'} %}", "              } %}", _JUMP),
    ("#1979: a grid link points at an id that does not exist",
     _HEAD, '<a href="#{{ slug }}{{ year_head.anchor }}"', '<a href="#{{ sa | lower }}{{ year_head.anchor }}"', _JUMP),
    ("#1979: the sign grid is no longer a labelled jump list",
     _EN, """'jump': "Jump to a Moon sign's 2027 section",""", "'jump': None,", _JUMP),
    ("#1979: an h2 is 'tidied' while anchors were added (the #1072-#1075 pattern)",
     _EN, "<h2>The 12 Moon signs at a glance</h2>", "<h2>Moon signs at a glance</h2>", _HEADINGS),
    ("#1979: Hindi row for Taurus takes the Sanskrit name as its id",
     _HI, '<tr id="taurus"', '<tr id="vrishabha"', _HI_ROWS),
    ("#1979: Hindi row for Aries loses the sticky-nav offset",
     _HI, '<tr id="aries" class="border-t border-bhagya-line align-top scroll-mt-20">',
     '<tr id="aries" class="border-t border-bhagya-line align-top">', _HI_ROWS),
    ("#1979: the daily sign page links the hub without its own sign's fragment",
     _SINGLE, _SIGN_LINK, _SIGN_LINK.replace("#{{ rashi_slug }}{{ '-2027' if lang == 'hi' }}", ""), _LINK),
    ("#1979: every daily sign page links Aries's fragment",
     _SINGLE, _SIGN_LINK, _SIGN_LINK.replace("{{ rashi_slug }}", "aries"), _LINK),
    ("#1979: the Hindi daily page links the English hub",
     _SINGLE, "hindi_url('/rashifal/2027') if lang == 'hi' else", "'/rashifal/2027' if lang == 'hi' else", _LANGS),
    ("#1979: the sign-page link is boosted again (htmx may not scroll to the fragment)",
     _SINGLE, 'hx-boost="false" class="text-bhagya-sindoor hover:underline">{{ t(lang, \'rashifal_single_year_link\'',
     'class="text-bhagya-sindoor hover:underline">{{ t(lang, \'rashifal_single_year_link\'', _LINK),
    ("#1979: the alias URL links the alias's own name instead of the canonical slug",
     _SINGLE, "#{{ rashi_slug }}", "#{{ rashi_sa|lower }}", _ALIAS),
    ("#1979: Hindi FAQ Q1 drops Pisces from the Sade Sati list",
     _HI, '"a": "2027 में 4 चंद्र राशियाँ किसी न किसी समय साढ़े साती में हैं: मेष, कुम्भ और मीन, तथा',
     '"a": "2027 में 4 चंद्र राशियाँ किसी न किसी समय साढ़े साती में हैं: मेष और कुम्भ, तथा', _FAQ_Q1),
    ("#1979: Hindi FAQ Q3 puts Rahu in Cancer too",
     _HI, 'राहु " ~ t(lang, "rashi_name_capricorn")', 'राहु " ~ t(lang, "rashi_name_cancer")', _FAQ_Q3),
    ("#1979: the Hindi FAQ JSON-LD stops being a FAQPage",
     _HI, '"@type": "FAQPage"', '"@type": "WebPage"', _FAQ_LD),
    ("#1979: the Hindi FAQ JSON-LD answer is no longer the visible answer",
     _HI, '"acceptedAnswer": {"@type": "Answer", "text": {{ faq.a | tojson }}}',
     '"acceptedAnswer": {"@type": "Answer", "text": {{ faq.q | tojson }}}', _FAQ_LD),
    ("#1979: Hindi FAQ Q3 carries an English-only date the Hindi tests have no oracle for",
     _HI, "(true node, जो इस साइट की कुंडलियों में लिया जाता है)।\"",
     "(true node, जो इस साइट की कुंडलियों में लिया जाता है)। 25 नवंबर 2026 को राहु मकर में आया।\"", _FAQ_SUBSET),
    ("#1979: Hindi FAQ Q1 names a Saturn ingress on a day that is not one",
     _HI, "3 जून और 20 अक्टूबर को शनि के राशि बदलने से तय होता है कि साढ़े साती में कौन है।\"},",
     "3 जून और 21 अक्टूबर को शनि के राशि बदलने से तय होता है कि साढ़े साती में कौन है।\"},", _FAQ_DATES),
]
