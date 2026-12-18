"""#1896: the /admin Recent activity feed is allow-listed to the types its template renders.
Exercised by tests/test_admin_dashboard_feed.py. One area file, a literal list
(test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("#1896 admin feed: the types filter is dropped, so signin and snapshot counters fill the feed",
     "src/astro_ai/routes/admin.py",
     'events.recent(types=_FEED_TYPES, days=days, limit=10)',
     'events.recent(days=days, limit=10)',
     "test_counters_do_not_displace_or_pollute_the_real_rows"),
    ("#1896 admin feed: form_ask leaves the allow-list, so Q&A rows vanish from the feed",
     "src/astro_ai/routes/admin.py",
     '_FEED_TYPES = ("form_kundli", "form_ask", "form_matching", "error")',
     '_FEED_TYPES = ("form_kundli", "form_matching", "error")',
     "test_counters_do_not_displace_or_pollute_the_real_rows"),
    ("#1896 admin feed: error leaves the allow-list, so failures vanish from the feed",
     "src/astro_ai/routes/admin.py",
     '_FEED_TYPES = ("form_kundli", "form_ask", "form_matching", "error")',
     '_FEED_TYPES = ("form_kundli", "form_ask", "form_matching")',
     "test_counters_do_not_displace_or_pollute_the_real_rows"),
]
