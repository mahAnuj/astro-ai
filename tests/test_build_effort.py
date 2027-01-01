"""Builds run at medium effort; whoever checks the work stays at high (2027-01-01).

`agent-work.yml` runs two jobs through one step: a build (or a fix), and a judge-only QA round
(`pr=`). The effort trial covers the first only. A subagent takes the session's effort unless its
own file sets one, so the agents that check a change inside a build pin `high` themselves.

docs/decisions/2027-01-01-builds-at-medium-effort.md
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WFS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))


def _efforts(wf: Path) -> list[str]:
    found = []
    for job in (yaml.safe_load(wf.read_text()).get("jobs") or {}).values():
        for step in job.get("steps") or []:
            if "claude-code-action" in (step.get("uses") or ""):
                args = (step.get("with") or {}).get("claude_args") or ""
                live = "\n".join(ln for ln in args.splitlines() if not ln.strip().startswith("#"))
                found += re.findall(r"--effort\s+(\$\{\{.*?\}\}|\S+)", live)
    return found


def test_a_qa_round_stays_at_high_effort_and_a_build_does_not_decide_it():
    (effort,) = _efforts(ROOT / ".github" / "workflows" / "agent-work.yml")
    # The same test the concurrency group uses to tell the two lanes apart.
    assert re.fullmatch(r"\$\{\{ inputs\.pr && 'high' \|\| '(medium|high)' \}\}", effort), effort


def test_every_other_agent_step_stays_at_high_effort():
    others = {wf.name: _efforts(wf) for wf in WFS if wf.name != "agent-work.yml"}
    assert sum(len(v) for v in others.values()) >= 12
    assert not {k: v for k, v in others.items() if set(v) - {"high"}}


@pytest.mark.parametrize("agent", ["qa", "astro-auditor", "numerologist"])
def test_the_agents_that_check_a_build_do_not_inherit_its_effort(agent):
    front = (ROOT / ".claude" / "agents" / f"{agent}.md").read_text().split("---")[1]
    assert "\neffort: high\n" in front
