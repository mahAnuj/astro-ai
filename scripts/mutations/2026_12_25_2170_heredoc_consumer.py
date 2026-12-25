"""2026-12-25 (#2170): a heredoc body is hidden only when a known printer takes it."""

_OG = "scripts/outside_guard.py"

MUTATIONS = [
    ("outside guard: a heredoc body is hidden whatever consumes it", _OG,
     "_PRINTS.search(line[:opened.start()])", "True",
     "test_a_thread_an_outsider_wrote_on_is_not_read_raw"),
    ("outside guard: a runner after the heredoc marker is not seen", _OG,
     "not _RUNS.search(line)", "not _RUNS.search(line[:opened.start()])",
     "test_a_thread_an_outsider_wrote_on_is_not_read_raw"),
    ("outside guard: a heredoc piped on to another command is hidden", _OG,
     ''' and "|" not in line[opened.end():]''', "",
     "test_a_thread_an_outsider_wrote_on_is_not_read_raw"),
    ("outside guard: no command counts as a printer, so every body is read", _OG,
     '_PRINTS = re.compile(r"(?<![\\w./-])', '_PRINTS = re.compile(r"(?!x)x(?<![\\w./-])',
     "test_everything_else_costs_no_lookup"),
]
