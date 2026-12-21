"""#2038: last-command and gnu-regex edge cases in scripts/verify_workflows.py.
Exercised by tests/test_verify_workflows_checks.py. One area file."""

_GATE = "scripts/verify_workflows.py"

MUTATIONS = [
    ("#2038: the here-string is read as a grep/sed argument again",
     _GATE,
     'toks = command_args(HERE_STRING.sub(" ", line[m.end():]))',
     "toks = command_args(line[m.end():])",
     "test_gnu_regex_here_string_is_data_not_the_pattern"),
    ("#2038: a sed cluster is read past its first `i` again (`-iE` taken as ERE)",
     _GATE,
     'return letters.split("i", 1)[0] if cmd == "sed" else letters',
     "return letters",
     "test_gnu_regex_sed_cluster_stops_at_in_place_flag"),
    ("#2038: a `||` is looked for in the text, quoted or not",
     _GATE,
     'if any(o[2] == "||" and ands[-1][0] < o[0] < end for o in ops):',
     'if "||" in line[ands[-1][0]:end]:',
     "test_last_command_reads_quotes_not_text_for_the_or"),
    ("#2038: a leading `!` hides the test again",
     _GATE,
     '    while words and words[0] == "!":\n        words.pop(0)\n',
     "",
     "test_last_command_reads_quotes_not_text_for_the_or"),
    ("#2038: a backgrounded `[ x ] && y &` is flagged again",
     _GATE,
     'return None   # backgrounded: the step\'s status is not this list\'s',
     "pass",
     "test_last_command_ignores_a_list_that_does_not_end_the_step"),
    ("#2038: the whole line is the last list, so `; echo done` is flagged again",
     _GATE,
     "    begin = seps[-1][1] if seps else 0\n",
     "    begin = 0\n",
     "test_last_command_ignores_a_list_that_does_not_end_the_step"),
]
