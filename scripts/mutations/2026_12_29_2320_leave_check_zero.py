"""A zero in the leaving export must end the weekly leave check with its warning, not a traceback (#2320).

tests/test_leave_check.py."""

MUTATIONS = [
    ("leave check: a zero in the export crashes the run instead of warning", "scripts/leave_check.py",
     "except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:",
     "except (OSError, ValueError, KeyError, TypeError) as exc:",
     "test_a_zero_in_the_export_ends_the_check_with_its_own_warning_and_exit_2"),
]
