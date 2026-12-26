"""#2230 -- `small_cohort_engaged_sessions` on every channel row of `fetch_ga4.py --cohorts`.

Each row re-breaks one guard and names the test (tests/test_ga4_cohorts_export.py) that
must go red. They guard the sum being taken over the unjudged cohorts only, and the key
carrying that sum rather than a constant."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#2230: small-cohort engaged sessions are summed over every cohort, not just the small ones",
     _GA,
     '        small_engaged = sum(r["engaged_sessions"] for r in mine\n'
     '                            if r["sessions"] < min_sessions)\n',
     '        small_engaged = sum(r["engaged_sessions"] for r in mine)\n',
     "test_headline_counts_only_cohorts_at_the_boundary_with_zero_engaged"),
    ("#2230: the channel row reports 0 small-cohort engaged sessions whatever the cohorts say",
     _GA,
     '"small_cohort_engaged_sessions": small_engaged,',
     '"small_cohort_engaged_sessions": 0,',
     "test_headline_counts_only_cohorts_at_the_boundary_with_zero_engaged"),
]
