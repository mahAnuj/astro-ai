"""#390: the sweep walk's non-greedy `done` match must not silently truncate."""

MUTATIONS = [
    ("sweep walk: the inner 'done  # asks' loses its comment and the lifted loop is truncated",
     ".github/workflows/agent-merge.yml",
     "              done  # asks\n",
     "              done\n",
     "test_unknown_is_not_treated_as_mergeable"),
]
