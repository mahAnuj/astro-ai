"""The biggest loss inside a tool or a sign-up becomes one task (2026-12-29). tests/test_growth_funnels.py."""

_PATH = "scripts/growth_path.py"

MUTATIONS = [
    ("growth funnels: a small loss is picked over a big one", _PATH,
     '(r["stage"] in before, r["lost"], r["stage"])', '(r["stage"] in before, -r["lost"], r["stage"])',
     "test_the_step_that_loses_the_most_sessions_is_the_one_asked_about"),
    ("growth funnels: days before the field existed are counted", _PATH,
     'filter(None, [(doc.get("window") or [None])[0], f.get("since")])', 'filter(None, [(doc.get("window") or [None])[0]])',
     "test_the_step_that_loses_the_most_sessions_is_the_one_asked_about"),
    ("growth funnels: two changes in one funnel at once", _PATH,
     ' and r["funnel"] not in busy]', "]",
     "test_a_funnel_being_changed_is_left_alone_and_the_next_one_is_asked"),
    ("growth funnels: a few days of figures are enough", _PATH,
     "and _days(window) >= MIN_FUNNEL_DAYS}", "and True}",
     "test_a_step_with_too_little_behind_it_is_never_asked_about"),
    ("growth funnels: a handful of people is enough", _PATH,
     '"enough_data": of >= MIN_SESSIONS and', '"enough_data": of >= 1 and',
     "test_a_step_with_too_little_behind_it_is_never_asked_about"),
    ("growth funnels: every unasked step reads as overdue", _PATH,
     '        if not r["asked"]:\n            r["unowned_since"] = None\n', "",
     "test_only_the_step_asked_about_can_be_overdue_and_it_stays_asked"),
    ("growth funnels: the discovery run is not asked", _PATH,
     '            rows += [r for r in steps if r["asked"]]\n', "            rows += []\n",
     "test_the_run_must_answer_it_by_its_full_name"),
    ("growth funnels: a fix has no number to be scored on", "scripts/growth_split.py",
     'doc |= {"path": path, "funnels": funnels}', 'doc |= {"path": path}',
     "test_every_step_is_kept_where_its_fix_is_scored"),
]
