"""2026-12-26 (#2118): pins on the relay wiring that no row broke before."""

_STEWARD = ".github/workflows/agent-steward.yml"
_WORK = ".github/workflows/agent-work.yml"
_PRINTF = "printf '%s\\n' $VERDICTS > \"$RUNNER_TEMP/qa-verdicts.log\""
_PRINTF_NULL = "printf '%s\\n' $VERDICTS > /dev/null"
_LOGFLAG = '--verdict-log "$RUNNER_TEMP/qa-verdicts.log"'
_T_WORK = "test_agent_work_relays_only_for_a_dispatched_qa_round_after_the_agent"
_T_STEWARD = "test_steward_relays_after_chief_and_before_the_clearance_is_carried"
_T_AUTH = "test_the_relayed_publisher_pass_is_read_as_a_verdict"

MUTATIONS = [
    ("steward: the relay step only echoes instead of running relay_qa_pass.py",
     _STEWARD,
     f'python3 -I scripts/relay_qa_pass.py --since "$SINCE" {_LOGFLAG} --all-open',
     f'echo --since "$SINCE" {_LOGFLAG} --all-open',
     _T_STEWARD),
    ("agent-work: relay reads /dev/null instead of the verdict log",
     _WORK, _LOGFLAG, "--verdict-log /dev/null", _T_WORK),
    ("agent-steward: relay reads /dev/null instead of the verdict log",
     _STEWARD, _LOGFLAG, "--verdict-log /dev/null", _T_STEWARD),
    ("agent-work: the verdict URLs are written to /dev/null, not the log",
     _WORK, _PRINTF, _PRINTF_NULL, _T_WORK),
    ("agent-steward: the verdict URLs are written to /dev/null, not the log",
     _STEWARD, _PRINTF, _PRINTF_NULL, _T_STEWARD),
    ("detect_stalls: the bare shubhagya-publisher spelling is not a verdict author",
     "scripts/detect_stalls.py",
     '"shubhagya-publisher[bot]", "shubhagya-publisher"})',
     '"shubhagya-publisher[bot]"})',
     _T_AUTH),
    ("detect_stalls: the [bot] spelling of the publisher is not a verdict author",
     "scripts/detect_stalls.py",
     '"shubhagya-publisher[bot]", "shubhagya-publisher"})',
     '"shubhagya-publisher"})',
     _T_AUTH),
    ("relay: a closed PR is relayed",
     "scripts/relay_qa_pass.py",
     '    if data.get("state") != "open":',
     "    if False:",
     "test_a_pr_that_is_not_open_is_never_relayed"),
]
