"""#2228 slice 2 -- analytics.js sends page_view itself because GA4's history-change
page_view ignores `set page_location` and read the raw /ask?q= and /panchang?city= URL.

Each row re-breaks one guard and names the test (tests/test_analytics_ask_location.py)
that must go red. None touches GA4."""

_JS = "src/astro_ai/static/analytics.js"

MUTATIONS = [
    ("#2228: send_page_view:false is dropped, so GA4 sends its own history page_view again",
     _JS,
     "var gaCfg = { anonymize_ip: true, send_page_view: false };",
     "var gaCfg = { anonymize_ip: true };",
     "test_history_page_view_is_sent_with_clean_location_and_native_is_disabled"),
    ("#2228: the captured page_location is the raw location.href, not the one sanitiser",
     _JS,
     "var pv = { loc: gaLocation(), extra: {}, timer: null };",
     "var pv = { loc: location.href, extra: {}, timer: null };",
     "test_history_page_view_is_sent_with_clean_location_and_native_is_disabled"),
    ("#2228: the title is not read at send time, so a boosted hit is titled by the previous page",
     _JS,
     "        if (document.title) pv.extra.page_title = document.title;\n",
     "",
     "test_the_title_sent_is_the_one_read_at_send_time_not_at_the_event"),
    ("#2228: a new navigation no longer flushes the pending page_view, so the first hit is dropped",
     _JS,
     "        flushPageView();\n        syncLocation();\n        var pv =",
     "        syncLocation();\n        var pv =",
     "test_a_second_navigation_flushes_the_first_with_its_own_location"),
]
