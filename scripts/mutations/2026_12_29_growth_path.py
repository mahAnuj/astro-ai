"""The path from a search to a regular reader (2026-12-29). tests/test_growth_path.py."""

_PATH = "scripts/growth_path.py"

MUTATIONS = [
    ("growth path: automated visits dilute the returning share", _PATH,
     'of = (r.get("active_user_days") or 0) - bots', 'of = (r.get("active_user_days") or 0)',
     "test_automated_visits_do_not_read_as_readers_who_never_came_back"),
    ("growth path: bots of another window are subtracted", _PATH,
     'cohorts.get("window") != window', "False",
     "test_a_stage_it_cannot_read_says_so_and_is_never_guessed"),
    ("growth path: a cut-off event list reads as nobody signed up", _PATH,
     '(None if events.get("truncated") is not False else 0)', "0",
     "test_an_event_nobody_fired_is_zero_and_an_unread_one_is_not"),
    ("growth path: events and visits from different weeks are divided", _PATH,
     ' and events.get("window") == trend.get("window")', "",
     "test_a_stage_it_cannot_read_says_so_and_is_never_guessed"),
    ("growth path: no goal can be set on sign-ups", "scripts/growth_split.py",
     '"kundlis_28d", "email_signups_28d", "returning_share_28d",', '"kundlis_28d",',
     "test_a_goal_on_what_happens_after_the_visit_has_a_meter"),
    ("growth path: a goal on return visits has no meter", "scripts/growth_split.py",
     "    out |= growth_path.metrics(mdir)\n", "",
     "test_a_goal_on_what_happens_after_the_visit_has_a_meter"),
    ("growth path: chief is not shown it", "scripts/growth_split.py",
     '        "path": growth_path.stages(Path(a.measurements)),\n', "",
     "test_chief_reads_the_path_and_sets_one_goal_on_it"),
]
