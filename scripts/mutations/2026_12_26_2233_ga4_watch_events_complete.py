"""#2233 -- `fetch_ga4.py --page-locations` `watch_events_complete`: the eventName request (D)
can be truncated or hide rows in (other), so its counts are then a lower bound, said in
`coverage_note` rather than read as a clean zero.

Each row re-breaks one guard and names the test (tests/test_ga4_page_locations_export.py)
that must go red. None touches GA4."""

_GA = "scripts/fetch_ga4.py"
_T = "test_an_incomplete_event_request_is_a_lower_bound_never_a_clean_zero"

MUTATIONS = [
    ("#2233: the event request's truncation is not compared, so a short list reads complete",
     _GA,
     '    event_truncated = len(event_rows) < event_data.get("rowCount", len(event_rows))\n',
     "    event_truncated = False\n",
     _T),
    ("#2233: dataLossFromOtherRow on the event request is ignored",
     _GA,
     '    event_loss = bool((event_data.get("metadata") or {}).get("dataLossFromOtherRow", False))\n',
     "    event_loss = False\n",
     _T),
    ("#2233: the lower-bound part is not added to coverage_note",
     _GA,
     "    if not watch_events_complete:\n",
     "    if False:\n",
     _T),
    ("#2233: the flag is always True",
     _GA,
     "    watch_events_complete = not event_truncated and not event_loss\n",
     "    watch_events_complete = True\n",
     _T),
]
