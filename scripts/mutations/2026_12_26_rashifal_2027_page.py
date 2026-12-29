"""Rashifal 2027 as its own Rashifal page, its header menu and the home page campaign (owner, 2026-12-26).

docs/decisions/2026-12-26-rashifal-2027-page.md. Each row breaks one promise of that change: the address, the one-hop
redirects, the order of the page, the menu (mouse, keyboard, phone), and a campaign that ends by itself."""

_LEARN = "src/astro_ai/routes/learn.py"
_RASHIFAL = "src/astro_ai/routes/rashifal.py"
_HINDI = "src/astro_ai/routes/hindi.py"
_HOME = "src/astro_ai/routes/home.py"
_REG = "src/astro_ai/learn_registry.py"
_DEPS = "src/astro_ai/routes/deps.py"
_NAV = "src/astro_ai/templates/_nav.html"
_I18N = "src/astro_ai/i18n.py"
_CAMPAIGN = "src/astro_ai/templates/_campaign_rashifal_2027.html"
_INDEX = "src/astro_ai/templates/index.html"
_HEAD = "src/astro_ai/templates/_rashifal_year_head.html"
_STORIES = "src/astro_ai/templates/_rashifal_year_stories.html"
_EN = "src/astro_ai/templates/learn/rashifal-2027.html"
_JS = "src/astro_ai/static/analytics.js"

_HOP = "test_hi_redirects_take_exactly_one_hop"
_MOUSE = "test_the_menu_with_a_mouse_and_with_a_keyboard"

MUTATIONS = [
    # ---- the address ---------------------------------------------------------------------------
    ("rashifal page: the route is gone, so /rashifal/2027 is read as an unknown sign (404)", _RASHIFAL,
     '@router.get("/rashifal/2027", response_class=HTMLResponse)', '@router.get("/rashifal/2027x", response_class=HTMLResponse)',
     "test_the_signs_come_first_then_the_stories_then_the_detail"),
    ("rashifal page: the old address without its slash is not registered, so it takes two hops", _LEARN,
     'for _old in (f"/learn/{_article.slug}", f"/learn/{_article.slug}/"):', 'for _old in (f"/learn/{_article.slug}/",):', _HOP),
    ("rashifal page: ?lang=hi on the old address goes through the English page", _LEARN,
     'if ("lang", "hi") in params and hindi_pages.hindi_url(target):', "if False:", _HOP),
    ("rashifal page: the redirect drops the campaign tags", _LEARN,
     'RedirectResponse(f"{to}?{urlencode(params)}" if params else to, status_code=301)', "RedirectResponse(to, status_code=301)", _HOP),
    ("rashifal page: the old Hindi address sends a Hindi reader to the English page", _HINDI,
     '@router.get("/hi/learn/rashifal-2027")\n@router.get("/hi/learn/rashifal-2027/")\n', '@router.get("/hi/learn/rashifal-2027x")\n', _HOP),
    ("rashifal page: it is back in the Learn index", _REG,
     "return tuple(a for a in ARTICLES if not a.path)", "return ARTICLES", "test_it_is_not_a_learn_page_any_more"),
    ("rashifal page: links and the sitemap use the old address", _REG,
     'return self.path or f"/learn/{self.slug}/"', 'return f"/learn/{self.slug}/"',
     "test_nothing_on_the_site_links_the_old_address"),
    ("rashifal page: the breadcrumb puts it under Learn again", _EN,
     "{% set breadcrumbs = [('Home', '/'), ('Rashifal', '/rashifal'), ('Rashifal 2027', article.url)] %}",
     "{% set breadcrumbs = [('Home', '/'), ('Learn', '/learn/'), ('Rashifal 2027', article.url)] %}",
     "test_it_is_not_a_learn_page_any_more"),
    # ---- the header menu -----------------------------------------------------------------------
    ("rashifal menu: the year is missing from it", _NAV,
     "          {{ dlink(_ry.href,  t(lang, 'nav_rashifal_year', year=_ry.year), _ry_key) }}\n", "",
     "test_rashifal_in_the_header_opens_to_daily_and_the_year"),
    ("rashifal menu: a Hindi reader's Daily entry opens the English page", _NAV,
     "{%- set _daily = lang_prefix_for(lang, request.url.path) ~ '/rashifal' %}", "{%- set _daily = '/rashifal' %}",
     "test_rashifal_in_the_header_opens_to_daily_and_the_year"),
    ("rashifal menu: the year is listed twice in the Menu panel", _NAV,
     "{% if not public_yearly(request, lang) -%}", "{% if true -%}", "test_the_year_is_listed_once_in_the_header"),
    ("rashifal menu: a reader with a saved chart does not get it", _DEPS,
     'templates.env.globals["rashifal_year"] = _rashifal_year', 'templates.env.globals["rashifal_year"] = lambda lang="en": None',
     "test_a_visitor_with_a_chart_keeps_the_personal_yearly_link"),
    ("header menu: the panel has no ground of its own, so its links run into the page", _NAV,
     'class="hidden absolute top-full inset-x-0 bg-bhagya-cream', 'class="hidden absolute top-full inset-x-0',
     "test_the_menu_entries_can_be_read_on_a_phone"),
    ("header menu: an entry's text turns turmeric on the white panel, 1.7 to 1 where 4.5 is the floor", _NAV,
     "text-bhagya-ink hover:text-bhagya-sindoor hover:underline", "text-bhagya-saffron hover:text-bhagya-sindoor hover:underline",
     "test_the_menu_entries_can_be_read_on_a_phone"),
    ("header words: the Hindi Menu button is worded differently from the menu it opens", _I18N,
     '    "nav_menu":                "सूची",', '    "nav_menu":                "मेनू",',
     "test_the_header_words_are_the_same_in_each_language"),
    ("header menu: a tap on the page leaves it open", _NAV,
     "if (menuIsOpen() && !menu.contains(e.target) && !btn.contains(e.target)) setMenu(false);", "",
     "test_the_menu_panel_opens_and_closes"),
    ("header menu: the tap that opens it closes it at once", _NAV,
     " && !btn.contains(e.target)) setMenu(false);", ") setMenu(false);", "test_the_menu_panel_opens_and_closes"),
    ("header menu: Muhurat is missing, so a phone cannot reach it", _NAV,
     "        {{ dlink(\"/muhurat\",  t(lang, 'nav_tool_muhurat'),  'muhurat') }}\n", "",
     "test_the_menu_panel_holds_every_page_the_header_links"),
    ("rashifal menu: hover does not open it", _NAV,
     "if (canHover() && !isOpen()) { hovered = true; open(); }", "", _MOUSE),
    ("rashifal menu: it shuts at once when the pointer crosses the gap to the entries", _NAV,
     "        wrap.addEventListener('mouseenter', function () {\n          clearTimeout(leaving);\n",
     "        wrap.addEventListener('mouseenter', function () {\n", _MOUSE),
    ("rashifal menu: a click straight after hovering shuts it", _NAV,
     "        if (hovered) { hovered = false; return; }\n", "", _MOUSE),
    ("rashifal menu: it stays open over the page after the keyboard has left it", _NAV,
     "if (e.relatedTarget && !wrap.contains(e.relatedTarget)) close();", "", _MOUSE),
    ("rashifal menu: Escape drops the keyboard's place", _NAV,
     "        if (panel.contains(document.activeElement)) trigger.focus();\n", "",
     "test_escape_closes_the_menu_and_gives_the_focus_back"),
    ("rashifal menu: a tap on a wide touch screen opens it as if it were hover", _NAV,
     "return window.matchMedia('(hover: hover)').matches;", "return true;",
     "test_on_a_phone_the_menu_opens_and_closes_by_tap_and_never_by_hover"),
    # ---- the campaign --------------------------------------------------------------------------
    ("campaign: it never ends", _HOME,
     "campaign_2027 = reading_today() <= RASHIFAL_2027_CAMPAIGN_LAST_DAY", "campaign_2027 = True",
     "test_the_campaign_stops_by_itself_after_its_last_day_in_india"),
    ("campaign: its last day is the server's, not India's", _HOME,
     "campaign_2027 = reading_today() <= RASHIFAL_2027_CAMPAIGN_LAST_DAY",
     "campaign_2027 = (reading_today() - __import__('datetime').timedelta(days=1)) <= RASHIFAL_2027_CAMPAIGN_LAST_DAY",
     "test_the_last_day_is_counted_in_indian_time"),
    ("campaign: it moves above the birth-details form", _INDEX,
     '    <div class="md:order-2 min-w-0">\n',
     '    {% if campaign_2027 %}{% include "_campaign_rashifal_2027.html" %}{% endif %}<div class="md:order-2 min-w-0">\n',
     "test_the_campaign_sits_under_the_form_and_loads_nothing"),
    ("campaign: a sign opens the page but not its story", _CAMPAIGN,
     '{{ _year }}#{{ slug }}"', '{{ _year }}"', "test_the_campaign_opens_each_sign_on_its_own_story"),
    ("campaign: the Coming up row repeats it", _HOME,
     "if coming_up and not campaign_2027 and reading_today().year <= 2027:", "if coming_up and reading_today().year <= 2027:",
     "test_the_home_page_says_it_once_while_the_campaign_runs"),
    ("campaign: its taps are not counted", _JS,
     "var marked = !!(a.getAttribute && a.getAttribute('data-cta'));", "var marked = false;",
     "test_a_link_marked_data_cta_counts_from_the_home_page_with_paths_only"),
    ("campaign: the year page left the count of tool links when it left /learn/", _JS,
     r"var RASHIFAL_PAGES = /^(\/hi)?\/rashifal(\/|$)/;", r"var RASHIFAL_PAGES = /^(\/hi)?\/rashifal$/;",
     "test_the_rashifal_year_page_still_counts_after_it_left_learn"),
    ("rashifal page: Libra keeps the size of the picture with the stray mark", _HEAD,
     "'libra': (128, 109)", "'libra': (121, 128)", "test_every_sign_tile_has_its_own_small_picture_with_its_real_size"),
    # ---- the stories first, one at a time --------------------------------------------------------
    ("rashifal page: a tile lands with the sign's heading hidden under the header", _STORIES,
     "scroll-margin-top: 4.5rem;", "scroll-margin-top: 0;",
     "test_a_story_opens_below_its_heading_and_its_paragraphs_do_not_run_together"),
    ("rashifal page: a story's paragraphs run together", _STORIES,
     ".rashi-story > p { margin: 0 0 1rem; }", "",
     "test_a_story_opens_below_its_heading_and_its_paragraphs_do_not_run_together"),
    ("rashifal page: an introduction comes back above the signs", _HEAD,
     "<h1 class", "<p>Rashifal is a reading by Moon sign, and this page is the 2027 sky counted for each of the twelve.</p><h1 class",
     "test_the_signs_come_first_then_the_stories_then_the_detail"),
    ("rashifal page: the other eleven stories stay open", _STORIES,
     ".rashi-year:has(:target) > .rashi-sign:not(:target, :has(:target)) { display: none; }", "",
     "test_one_story_shows_at_a_time_and_all_twelve_are_in_the_html"),
    ("rashifal page: a browser without :has() hides the stories", _STORIES,
     "  .rashi-year .rashi-sign h3 { margin: 0 0 0.25rem; }", "  .rashi-year .rashi-sign h3 { margin: 0 0 0.25rem; }\n  .rashi-after { display: none; }",
     "test_one_story_shows_at_a_time_and_all_twelve_are_in_the_html"),
    ("rashifal page: Saturn enters Aries a month late in the dates", _EN,
     "'3 June: Saturn enters Aries.'", "'3 July: Saturn enters Aries.'",
     "test_the_dates_in_the_fold_are_the_ephemeris_moves"),
    ("rashifal page: the Hindi dates send Jupiter to Virgo in June", "src/astro_ai/templates/hi/rashifal-2027.html",
     "'26 जून: गुरु फिर सिंह राशि में आता है।'", "'26 जून: गुरु कन्या राशि में आता है।'",
     "test_the_dates_in_the_fold_are_the_ephemeris_moves"),
    ("rashifal page: the positions page asks to be indexed beside the stories", "src/astro_ai/templates/rashifal_2027_planets.html",
     "{% block meta_robots %}noindex, follow{% endblock %}", "",
     "test_the_positions_and_sources_have_their_own_page_that_search_engines_skip"),
    ("rashifal page: the Hindi positions page is not registered", _HINDI,
     '@router.get("/hi/rashifal/2027/planets", response_class=HTMLResponse)', '@router.get("/hi/rashifal/2027/planets-x", response_class=HTMLResponse)',
     "test_the_positions_and_sources_have_their_own_page_that_search_engines_skip"),
    # ---- why the dates are the same ------------------------------------------------------------
    ("rashifal page: no word on why all 12 signs show the same dates", _STORIES,
     '<p class="mb-4 text-sm text-bhagya-muted">{{ year_page.same_dates }}</p>\n', "",
     "test_the_page_says_why_every_sign_has_the_same_dates_and_it_is_true"),
    ("rashifal page: the line stands above the signs and pushes them down", _HEAD,
     '{{ year_page.tap }} {{ year_page.unsure }}</p>', '{{ year_page.tap }} {{ year_page.unsure }}</p><p>{{ year_page.same_dates }}</p>',
     "test_the_signs_come_first_then_the_stories_then_the_detail"),
    ("rashifal page: one sign's story carries another date than the line promises", "src/astro_ai/templates/rashi_story/2027/leo.en.html",
     "<strong>3 June to 26 June", "<strong>4 June to 26 June", "test_the_page_says_why_every_sign_has_the_same_dates_and_it_is_true"),
]
