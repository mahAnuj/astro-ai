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
    ("#2228: the manual page_view reads location.href, not the one sanitiser",
     _JS,
     "    p.page_location = gaLocation();\n    window.gtag('event', 'page_view', p);",
     "    p.page_location = location.href;\n    window.gtag('event', 'page_view', p);",
     "test_history_page_view_is_sent_with_clean_location_and_native_is_disabled"),
]
