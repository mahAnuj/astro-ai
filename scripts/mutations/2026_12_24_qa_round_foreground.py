"""2026-12-24, PR #2148: a QA round that ended green with no verdict was dropped for good.
tests/test_cycle_queue.py."""

MUTATIONS = [
    ("queue: a QA round that wrote no verdict is dropped like an idle build cycle",
     "scripts/cycle_queue.py",
     '        if green_blank and e.kind != "pr":',
     "        if green_blank:",
     "test_a_QA_round_that_wrote_no_verdict_is_retried_twice_and_then_dropped"),
    ("agent-cycle: the QA round is no longer told to keep its qa agent in the foreground",
     ".claude/commands/agent-cycle.md",
     "- **Pass `run_in_background: false` on the `qa` `Agent` call**, and on every other.",
     "- Dispatch the `qa` agent.",
     "test_the_QA_round_instructions_run_the_qa_agent_in_the_foreground"),
]
