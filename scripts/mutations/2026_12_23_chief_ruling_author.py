"""2026-12-23: agent-merge counts only chief's own `chief-cleared` ruling (REST login claude[bot])."""

MUTATIONS = [
    ("agent-merge: anyone's chief-cleared comment releases the boundary hold again",
     ".github/workflows/agent-merge.yml",
     '                        --jq ".[] | select(.user.login == \\"claude[bot]\\")\n',
     '                        --jq ".[] | select(.user.login != \\"nobody\\")\n',
     "test_a_ruling_posted_by_anyone_but_chief_does_not_release"),
]
