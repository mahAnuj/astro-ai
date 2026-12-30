"""2026-12-30: the home page and a finished kundli count where a reader goes next, and no page may lose what an event needs."""

_JS = "src/astro_ai/static/analytics.js"
_NEXT = "test_home_and_a_finished_kundli_count_a_link_to_any_other_page_of_ours"
_CONTROLS = "test_the_controls_of_every_page_are_on_it"

MUTATIONS = [
    ("onward clicks: a finished kundli is not counted", _JS,
     r"var ONWARD_PAGES = /^(\/hi)?(\/|\/kundli\/?)?$/;", r"var ONWARD_PAGES = /^(\/hi)?\/?$/;", _NEXT),
    ("onward clicks: every page that starts with /kundli counts", _JS,
     r"var ONWARD_PAGES = /^(\/hi)?(\/|\/kundli\/?)?$/;", r"var ONWARD_PAGES = /^(\/hi)?(\/|\/kundli.*)?$/;",
     "test_a_click_outside_learn_sends_nothing"),
    ("onward clicks: the snapshot link is a share and a move at once", _JS,
     "if (a.getAttribute && a.getAttribute('data-share-method')) return;", "",
     "test_the_snapshot_link_on_a_kundli_is_a_share_and_not_a_move"),
    ("every event: one is sent that no test holds", _JS,
     "track('kundli_generated',     p);", "track('kundli_generated',     p); track('kundli_made', p);",
     "test_every_event_we_send_names_the_test_that_holds_its_element"),
    ("every event: a field is moved out of its tool's form", "src/astro_ai/templates/matching.html",
     '    <button type="submit" form="matching-form"', '    <input name="g_note" form="matching-form"><button type="submit" form="matching-form"',
     "test_every_field_of_a_tool_sits_inside_its_form"),
    ("every event: the language menu stops sending its form", "src/astro_ai/templates/_lang_picker.html",
     'onchange="this.form.submit()"', "", _CONTROLS),
    ("every event: the sign-in button loses its mark", "src/astro_ai/templates/_nav.html",
     '<button type="button" data-signin-trigger', '<button type="button"', _CONTROLS),
    ("every event: the email box loses its Maybe later button", "src/astro_ai/templates/_subscribe_modal.html",
     'id="subscribe-modal-later"', 'id="subscribe-later"', _CONTROLS),
    ("every event: the home page's coins stop being links", "src/astro_ai/templates/_rashi_coins.html",
     '<a href="{{ _coin_prefix }}/rashifal/{{ slug }}"', '<a data-to="{{ _coin_prefix }}/rashifal/{{ slug }}"',
     "test_on_the_real_home_and_kundli_pages_every_link_onward_counts_once"),
    ("onward clicks: a tool's Hindi address is not a tool", _JS,
     r"path = path.replace(/^\/hi(?=\/|$)/, '') || '/';", "", "test_every_tool_the_articles_link_to_counts"),
    ("email box: it covers the kundli form at its Hindi address", "src/astro_ai/templates/_subscribe_modal.html",
     r"/^(\/hi)?\/kundli(\/|$)/,", r"/^\/kundli(\/|$)/,", "test_the_box_never_covers_a_tools_form_at_its_hindi_address"),
]
