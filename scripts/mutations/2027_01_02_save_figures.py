"""The figures are saved without a report, and a missed night is an alarm (2027-01-02).

docs/decisions/2027-01-02-figures-without-a-report.md. tests/test_save_figures.py."""

_S = "scripts/save_figures.py"
_D = "scripts/detect_ops_regressions.py"
_W = ".github/workflows/agent-measure.yml"

MUTATIONS = [
    ("save figures: a cut-off file replaces a good one", _S,
     "        if _object(p) is None:\n", "        if False:\n", "test_a_cut_off_file_never_replaces_a_good_one"),
    ("save figures: an empty report counts as written", _S,
     "    if report.is_file() and report.stat().st_size:\n", "    if report.is_file():\n",
     "test_a_written_report_is_dated_and_an_empty_one_is_not"),
    ("save figures: a missing report looks fresh", _S,
     "    if report.is_file() and report.stat().st_size:\n", "    if True:\n",
     "test_figures_are_saved_on_a_night_with_no_report"),
    ("save figures: the weekly audit is called late every night", _S,
     "        if p.name not in WEEKLY:\n", "        if True:\n",
     "test_the_weekly_audit_is_saved_but_never_counted_as_late"),
    ("save figures: an ordinary late run is an alarm", _D,
     "if t is None or (now - t) > timedelta(hours=STALE_HOURS))\n", "if t is None or (now - t) > timedelta(hours=24))\n",
     "test_an_ordinary_late_night_is_not"),
    ("save figures: a record with no readable date is skipped", _D,
     "if t is None or (now - t) > timedelta(hours=STALE_HOURS))\n",
     "if t is not None and (now - t) > timedelta(hours=STALE_HOURS))\n",
     "test_a_missed_night_is_an_alarm_that_names_the_files"),
    ("save figures: the nightly job stops saving them", _W,
     "          python3 scripts/save_figures.py --src /tmp/measure --out measurements \\\n", "          true \\\n",
     "test_agent_measure_saves_them_first_and_without_asking_for_a_report"),
    ("save figures: the analyst leaves the report to its last turn", _W,
     "               START IT EARLY: write the file", "               Write the file",
     "test_the_analyst_writes_its_report_from_the_start"),
]
