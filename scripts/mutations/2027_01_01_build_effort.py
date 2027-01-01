"""The build effort trial must not reach the QA round or the agents that check a build.

tests/test_build_effort.py."""

MUTATIONS = [
    ("build effort: a QA round drops to medium with the builds", ".github/workflows/agent-work.yml",
     "--effort ${{ inputs.pr && 'high' || 'medium' }}",
     "--effort medium",
     "test_a_qa_round_stays_at_high_effort_and_a_build_does_not_decide_it"),
    ("build effort: qa inside a build inherits the build's effort", ".claude/agents/qa.md",
     "\neffort: high\n",
     "\n",
     "test_the_agents_that_check_a_build_do_not_inherit_its_effort"),
]
