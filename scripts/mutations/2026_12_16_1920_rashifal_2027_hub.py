"""#1920: /learn/rashifal-2027/ -- the Moon-sign table and its 12 sections, and the links in.

Each row breaks one claim the hub or its wiring makes (a date moved off the ephemeris, a house or a
verdict changed, a Sade Sati phase renamed to an unsourced name, a promise word added, a link removed)
and names the test that must go red. The hub is read by no article-dates gate, so these rows are the
proof that tests/test_rashifal_2027_claims.py can fail, not an assumption that it can."""

_T = "src/astro_ai/templates/rashifal_2027_planets.html"
_G = "src/astro_ai/templates/learn/gochar-2027-planetary-transits.html"
_GRID = "src/astro_ai/templates/rashifal_grid.html"
_R = "src/astro_ai/learn_registry.py"
_HOME = "src/astro_ai/routes/home.py"
_HERO = "src/astro_ai/static/learn/rashifal-2027/hero.svg"

_PERIODS = "test_every_saturn_and_jupiter_period_matches_the_ephemeris"
_SECTIONS = "test_each_section_states_the_houses_verdicts_and_windows_the_ephemeris_gives"
_WORDING = "test_wording_no_unsourced_phrase_superlative_or_harm_promise_stem"
_WIRING = "test_convention_and_links_and_registry_wiring"
_FLAGS = "test_sade_sati_and_modern_flags_follow_saturns_house"
_PHASES = "test_each_section_names_the_sade_sati_phase_in_each_saturn_stretch"

MUTATIONS = [
    # ---- the table -----------------------------------------------------------------------------
    ("#1920: Aries Saturn enters Aries on 3 July in the table, a month off the ephemeris",
     _T,
     "1st unfavourable from 3 Jun, Sade Sati peak phase",
     "1st unfavourable from 3 Jul, Sade Sati peak phase",
     _PERIODS),
    ("#1920: Aries Jupiter's Cancer stretch is counted as the 3rd house, not the 4th",
     _T,
     '<td class="py-2 pr-3">5th favourable<br>4th unfavourable from 25 Jan',
     '<td class="py-2 pr-3">5th favourable<br>3rd unfavourable from 25 Jan',
     _PERIODS),
    ("#1920: Leo's Rahu is counted unfavourable in the 6th, which the table counts favourable",
     _T,
     "Rahu 6th favourable",
     "Rahu 6th unfavourable",
     "test_rahu_ketu_cells_are_capricorn_and_cancer_houses_with_table_verdicts"),
    ("#1920: Taurus's Hindi name is swapped for Scorpio's",
     _T,
     "Vrishabha · वृषभ</span>",
     "Vrishabha · वृश्चिक</span>",
     "test_table_has_twelve_rows_in_zodiac_order_with_the_i18n_names"),
    ("#1920: a Sade Sati phase is given the unsourced name Arambha",
     _T,
     "12th unfavourable from 3 Jun, Sade Sati rising phase",
     "12th unfavourable from 3 Jun, Sade Sati Arambha phase",
     _FLAGS),
    ("#1920: Leo's Ashtama Shani flag loses its 'modern usage' label",
     _T,
     "8th unfavourable, modern usage: Ashtama Shani<br>9th unfavourable from 3 Jun",
     "8th unfavourable, Ashtama Shani<br>9th unfavourable from 3 Jun",
     _FLAGS),
    # ---- the sections --------------------------------------------------------------------------
    ("#1920: Aries's peak phase is called the setting phase in its section",
     _T,
     # `<p>For Aries Moons, ` anchors the section's own paragraph: since #2073 the "Your 2027" summary repeats the sentence
     "<p>For Aries Moons, Saturn is in the rising phase of Sade Sati until 3 June, in the peak phase of Sade Sati from 3 "
     "June to 20 October, and in the rising phase of Sade Sati from 20 October",
     "<p>For Aries Moons, Saturn is in the rising phase of Sade Sati until 3 June, in the setting phase of Sade Sati from "
     "3 June to 20 October, and in the rising phase of Sade Sati from 20 October",
     _PHASES),
    ("#1920: Gemini's favourable Saturn window is cut to 26 June, a real date but the wrong one",
     _T,
     "and favourable in the 11th house (from 3 June to 20 October)",
     "and favourable in the 11th house (from 3 June to 26 June)",
     _SECTIONS),
    ("#1920: Leo's section counts Rahu unfavourable where the table counts it favourable",
     _T,
     "Ketu in Cancer, the 12th, all year (true node); the same table counts Rahu as favourable and Ketu as unfavourable.",
     "Ketu in Cancer, the 12th, all year (true node); the same table counts Rahu as unfavourable and Ketu as unfavourable.",
     _SECTIONS),
    # ---- wording and conventions ---------------------------------------------------------------
    ("#1920: the closing line promises a lucky year",
     _T,
     "The sky is the same for everyone.",
     "The sky is the same for everyone, and 2027 is a lucky year for some.",
     _WORDING),
    ("#1920: the hub drops its link to the personal 12-month outlook (the conversion path)",
     _T,
     '''see your <a href="{{ chart_href(request, '/yearly') }}">12-month outlook</a>''',
     "see your 12-month outlook",
     _WIRING),
    ("#1920: the intro drops its link to the Gochar 2027 guide",
     _T,
     '<a href="/learn/gochar-2027-planetary-transits/">Gochar 2027 guide</a>',
     "Gochar 2027 guide",
     _WIRING),
    ("#1920: the hub states no Lahiri (sidereal) convention",
     _T,
     "on the Lahiri (sidereal) reckoning",
     "by the usual reckoning",
     _WIRING),
    # ---- the registry --------------------------------------------------------------------------
    ("#1920: the hub entry gains an llm_summary (opens the natal prompt path)",
     _R,
     '        related=("gochar-2027-planetary-transits", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),\n        last_updated="2026-12",',
     '        related=("gochar-2027-planetary-transits", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),\n        llm_summary="Keypoints:\\n- Rashifal 2027",\n        last_updated="2026-12",',
     _WIRING),
    ("#1920: the hub FAQ drops the window in which Taurus Moons are in Sade Sati",
     _R,
     "and Taurus Moons from 3 June to 20 October. Aquarius Moons",
     "and Taurus Moons. Aquarius Moons",
     "test_faq_sade_sati_answer_lists_exactly_the_computed_signs"),
    ("#1920: gochar-2027 stops listing the hub under Related reading",
     _R,
     '"guru-jupiter-in-vedic-astrology", "shani-saturn", "rashifal-2027"),',
     '"guru-jupiter-in-vedic-astrology", "shani-saturn"),',
     "test_gochar_2027_page_and_registry_link_the_hub"),
    # ---- inbound links -------------------------------------------------------------------------
    ("#1920: the gochar-2027 'Where to go next' list drops its sentence about the hub",
     _G,
     '<li><strong><a href="/rashifal/2027">Rashifal 2027 by Moon sign</a></strong>',
     '<li><strong>Rashifal 2027 by Moon sign</strong>',
     "test_gochar_2027_page_and_registry_link_the_hub"),
    ("#1920: the English /rashifal grid drops its link to the hub",
     _GRID,
     """<a href="{{ hindi_url('/rashifal/2027') if lang == 'hi' else '/rashifal/2027' }}" class="text-bhagya-sindoor hover:underline">{{ t(lang, 'rashifal_grid_year_link') }}</a>""",
     "{{ t(lang, 'rashifal_grid_year_link') }}",
     "test_rashifal_grid_links_the_hub_in_english_only"),
    ("#1920: the homepage Coming-up strip drops the hub row",
     _HOME,
     "if coming_up and not campaign_2027 and reading_today().year <= 2027:",
     "if False:",
     "test_home_strip_carries_the_rashifal_2027_hub_row_with_its_date_and_name"),
    ("#1920: the homepage hub row is still there in 2028",
     _HOME,
     "if coming_up and not campaign_2027 and reading_today().year <= 2027:",
     "if coming_up and not campaign_2027 and reading_today().year <= 2099:",
     "test_home_strip_hub_row_is_there_through_2027_and_gone_in_2028"),
    # ---- the hero ------------------------------------------------------------------------------
    ("#1920: the hub hero reuses the Makar Sankranti hero's gradient id",
     _HERO,
     'id="aura-r27"',
     'id="aura-ms27"',
     "test_the_hero_gradient_ids_are_not_shared_with_a_sibling_hero"),
]
