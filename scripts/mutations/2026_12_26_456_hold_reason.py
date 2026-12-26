"""A `needs-human-review` hold the loop applied with no stated reason is a stall.

#456: a hold nobody explained cannot be ruled on. The finding must come only from a
LOOP-applied, NEWEST label application with no trusted, nearby comment naming it, and
a failed read must never be reported as a missing reason."""

MUTATIONS = [
    ("detect_stalls: any commenter naming the label counts as the hold's reason",
     "scripts/detect_stalls.py",
     '        if c.get("u") not in _VERDICT_AUTHORS and c.get("u") != owner:\n            continue\n',
     '        if False:\n            continue\n',
     "test_an_outsider_comment_naming_the_label_is_not_a_reason"),
    ("detect_stalls: a comment of any age explains the hold (window lower bound dropped)",
     "scripts/detect_stalls.py",
     "        if when is not None and when >= applied - _REASON_SLACK:\n",
     "        if when is not None:\n",
     "test_a_comment_two_days_older_than_the_label_is_not_its_reason"),
    ("detect_stalls: a label a person applied is judged as the loop's (applier filter dropped)",
     "scripts/detect_stalls.py",
     "    if event is None or event[0] not in _HOLD_APPLIERS:\n",
     "    if event is None:\n",
     "test_a_label_applied_by_a_person_is_theirs_to_explain"),
    ("detect_stalls: a comments read failure is reported as 'no reason'",
     "scripts/detect_stalls.py",
     "    if _hold_reason_exists(pr, event[1]):\n        return None\n",
     "    try:\n        if _hold_reason_exists(pr, event[1]):\n            return None\n"
     "    except RuntimeError:\n        pass\n",
     "test_a_comments_read_error_asserts_nothing"),
    ("detect_stalls: the OLDEST label application is judged, not the newest",
     "scripts/detect_stalls.py",
     "    _, actor, t = max(found)\n",
     "    _, actor, t = min(found)\n",
     "test_a_reapplied_label_with_only_the_old_comment_is_a_finding"),
    ("detect_stalls: hold-without-reason wakes chief (added to OBLIGED_RULING_KINDS)",
     "scripts/detect_stalls.py",
     'OBLIGED_RULING_KINDS = frozenset({"boundary-hold-clearable"})\n',
     'OBLIGED_RULING_KINDS = frozenset({"boundary-hold-clearable", "hold-without-reason"})\n',
     "test_the_kind_is_not_obliged"),
]
