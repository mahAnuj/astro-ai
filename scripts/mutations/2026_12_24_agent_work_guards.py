"""2026-12-24: a build cycle cannot route around a hold, and says when it stopped early (#633, #698, #413)."""

_WF = ".github/workflows/agent-work.yml"

MUTATIONS = [
    ("agent-work: the cycle may merge a held PR again", _WF,
     "Bash(gh pr merge:*),Bash(gh pr review:*),Bash(gh pr edit:*),Bash(gh pr close:*)",
     "Bash(gh pr review:*),Bash(gh pr edit:*),Bash(gh pr close:*)",
     "test_the_cycle_cannot_route_around_a_hold"),
    ("agent-work: the cycle may strip a hold label again", _WF,
     "Bash(gh pr review:*),Bash(gh pr edit:*),Bash(gh pr close:*)",
     "Bash(gh pr review:*),Bash(gh pr close:*)",
     "test_the_cycle_cannot_route_around_a_hold"),
    ("agent-work: the agent step does not know the repository (#698)", _WF,
     "          GH_REPO: ${{ github.repository }}\n          GA4_PROPERTY_ID",
     "          GA4_PROPERTY_ID",
     "test_the_agent_step_knows_the_repository"),
    ("agent-work: a PR with a verdict is called unverified", _WF,
     ' | select([.labels[].name] | (index("qa-pass") // index("qa-fail")) | not)', "",
     "test_a_verified_or_absent_pr_says_nothing"),
    ("agent-work: an unverified PR ends in silence again (#413)", _WF,
     '          echo "::warning::shipped but unverified: PR $left has no QA verdict.',
     '          echo "PR $left has no QA verdict.',
     "test_an_open_pr_with_no_verdict_is_named"),
]
