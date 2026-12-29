"""2026-12-29 (#2287): a value GA4 already hid is not reported as a leak."""

_F = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("hidden values: a value GA4 replaced with (redacted) still counts as the question reaching GA4",
     _F,
     "            names.add(name + HIDDEN_BY_GA4)\n",
     "            names.add(name)\n",
     "test_a_value_ga4_hid_is_not_counted_as_a_leak"),
    ("hidden values: any value that mentions the marker is excused",
     _F,
     'unquote_plus(part.split("=", 1)[-1]) == GA4_REDACTED:',
     'GA4_REDACTED in unquote_plus(part.split("=", 1)[-1]):',
     "test_only_the_whole_marker_on_a_watched_parameter_counts_as_hidden"),
]
