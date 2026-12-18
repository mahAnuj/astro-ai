"""#1555: `-h`/`--help` prints usage and exits 0; an unknown flag exits 2. One area file, a literal
list. Each row removes one half of the guard; tests/test_mutation_harness_cli.py must go red
(its subprocess calls all carry --preflight-only, so a broken guard cannot start a real sweep)."""

H = "scripts/mutate_behaviour_suite.py"

MUTATIONS = [
    ("#1555: -h exits 1 instead of 0",
     H,
     "    print(_usage())\n    raise SystemExit(0)",
     "    print(_usage())\n    raise SystemExit(1)",
     "test_help_prints_usage_and_exits_zero_before_the_preflight"),
    ("#1555: the -h/--help check is dead, so help falls through to the sweep",
     H,
     'if "-h" in _tokens or "--help" in _tokens:',
     "if False:",
     "test_help_prints_usage_and_exits_zero_before_the_preflight"),
    ("#1555: an unknown flag exits 0 instead of 2",
     H,
     "        print(_usage(), file=sys.stderr)\n        raise SystemExit(2)",
     "        print(_usage(), file=sys.stderr)\n        raise SystemExit(0)",
     "test_an_unknown_or_incomplete_flag_exits_two_with_usage_on_stderr"),
    ("#1555: the unknown-flag check is dead, so a typo starts the sweep",
     H,
     "    if _tokens[_k] not in _FLAGS or (_FLAGS[_tokens[_k]][0] and _k + 1 >= len(_tokens)):",
     "    if False:",
     "test_an_unknown_or_incomplete_flag_exits_two_with_usage_on_stderr"),
]
