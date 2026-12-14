"""#1638 -- `fetch_ga4.py --journeys` declares GA4's enhanced-measurement `scroll` event,
dated null (its start date on this property is not verified), and the null-since note names
every undated event from the data instead of a hardcoded one.

Each row re-breaks one guard and names the test (tests/test_ga4_journeys_export.py) that
must go red."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#1638: scroll is dropped from JOURNEY_SINCE (the journeys report stops asking for it)",
     _GA,
     '    "cta_click": CTA_SINCE,\n    "scroll": None,\n}',
     '    "cta_click": CTA_SINCE,\n}',
     "test_scroll_is_a_declared_journey_event_with_an_unknown_since"),
    ("#1638: scroll is given an invented since-date instead of null",
     _GA,
     '    "scroll": None,\n',
     '    "scroll": "2026-11-03",\n',
     "test_scroll_is_a_declared_journey_event_with_an_unknown_since"),
    ("#1638: the null-since note names only tool_submitted again",
     _GA,
     '        undated = ", ".join(e for e, v in since_note.items() if v["since"] is None)\n',
     '        undated = "tool_submitted"\n',
     "test_the_unknown_since_note_names_every_undated_event"),
]
