"""#2228 -- `fetch_ga4.py --page-locations` `watch_events`: which GA4 event carried each
watched parameter, so the carrier of a `q=` that survives analytics.js can be named.

Each row re-breaks one guard and names the test (tests/test_ga4_page_locations_export.py)
that must go red. None touches GA4."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#2228: the fourth request drops the eventName dimension, so no event can be named",
     _GA,
     '        "dimensions": [{"name": "eventName"}, {"name": "pageLocation"}],\n',
     '        "dimensions": [{"name": "pageLocation"}],\n',
     "test_two_requests_with_the_declared_dimension_metric_filter_and_window"),
    ("#2228: a watched param is matched as a substring of the shape, so `qq` counts for q",
     _GA,
     "            if p in names:\n                seen[p][event] = seen[p].get(event, 0) + events\n",
     "            if any(p in n for n in names):\n                seen[p][event] = seen[p].get(event, 0) + events\n",
     "test_watch_events_name_the_event_per_watched_param"),
]
