"""A nightly list longer than 20 still sets its timers (2027-01-02). tests/test_timers.py."""

_T = "scripts/timers.py"
_N = "test_from_file_sets_twenty_new_timers_a_night_soonest_first_and_skips_the_set_ones"

MUTATIONS = [
    ("timer lines: a repeated list over 20 sets nothing again", _T, "MAX_FILE_LINES = 100\n", "MAX_FILE_LINES = 20\n", _N),
    ("timer lines: no limit on new timers a run", _T,
     "        if wrote >= MAX_NEW_TIMERS:\n", "        if False:\n", _N),
    ("timer lines: a timer already set uses up the night's limit", _T,
     '        wrote += "POST" in args\n', "        wrote += 1\n", _N),
    ("timer lines: the soonest due is not set first", _T,
     "enumerate(sorted(wanted, key=lambda m: m.group(4)))", "enumerate(wanted)", _N),
]
