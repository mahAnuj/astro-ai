"""A cleared alarm that still holds needs-human-review leaves chief's queue (2026-12-28, #2328).

docs/decisions/2026-12-28-alert-age.md. tests/test_file_ops_findings.py."""

_F = "scripts/file_ops_findings.py"
_CALL = "            _leave_chiefs_queue(gh, repo, cur)       # also for an alarm that cleared before #2327 (#2328)\n"

MUTATIONS = [
    ("cleared hold: an alarm already cleared keeps the hold", _F,
     _CALL, "",
     "test_an_alarm_already_cleared_leaves_chiefs_queue"),
    ("cleared hold: a hold that is not an escalation is taken off", _F,
     "    if not firing_since(gh, repo, cur)[1]:\n        return\n", "",
     "test_a_cleared_alarm_whose_hold_is_not_an_escalation_keeps_it"),
    ("cleared hold: every run deletes the label again", _F,
     '    if HOLD not in (cur.get("labels") or []):\n        return\n', "",
     "test_a_second_run_does_not_touch_the_label_again"),
    ("cleared hold: the hold waits for a readable source, so an unreadable run never drops it", _F,
     _CALL + "            when = now_dt or datetime.now(timezone.utc)\n"
     '            since = None if unreadable else quiet_since(gh, repo, cur["number"])\n',
     "            when = now_dt or datetime.now(timezone.utc)\n"
     '            since = None if unreadable else quiet_since(gh, repo, cur["number"])\n'
     "            if since:\n                _leave_chiefs_queue(gh, repo, cur)\n",
     "test_the_hold_is_dropped_even_when_the_alarm_cannot_close"),
    ("cleared hold: the warning carries the raw multi-line error", _F,
     'msg = " ".join(str(exc).split())', "msg = str(exc)",
     "test_a_failed_removal_warning_is_one_line_whatever_the_error_says"),
]
