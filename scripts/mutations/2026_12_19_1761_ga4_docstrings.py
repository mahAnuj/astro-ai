"""#1761: fetch_ga4.py's docstrings said --journeys, --cohorts and --page-locations were not
wired into CI after agent-measure.yml ran all three. Exercised by
tests/test_measure_exports_wired.py. One area file."""

MUTATIONS = [
    ("#1761: fetch_ga4.py says the cohort export is not wired into CI again",
     "scripts/fetch_ga4.py",
     "WIRED INTO CI: `agent-measure.yml` runs `--days 28 --cohorts > /tmp/ga4-cohorts.json`\n",
     "NOT WIRED INTO CI: `agent-measure.yml` runs `--days 28 --cohorts > /tmp/ga4-cohorts.json`\n",
     "test_fetch_ga4_docstring_does_not_claim_a_wired_export_is_unwired"),
]
