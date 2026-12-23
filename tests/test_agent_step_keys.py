"""Agent steps cannot read the job's keys (2026-12-23).

Every Claude step has Bash, and most have WebFetch, so anything readable from
the step's files or environment could be printed or sent out.
"""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / ".github" / "workflows"
AGENT = "anthropics/claude-code-action"

# Jobs where no Google credentials are live while the agent runs, so the scrub
# breaks nothing. The other five agent jobs (discover, infra, research, measure,
# work) hand the agent Google credentials on purpose; see the PR for why they
# are not scrubbed yet.
SCRUBBED = {"agent-design.yml", "agent-prioritise.yml", "agent-sync.yml",
            "rashifal-generate.yml", "agent-steward.yml"}


def _agent_jobs():
    for p in sorted(WF.glob("*.yml")):
        for name, job in (yaml.safe_load(p.read_text())["jobs"] or {}).items():
            steps = job.get("steps", [])
            if any(AGENT in str(s.get("uses", "")) for s in steps):
                yield p.name, name, steps


@pytest.mark.parametrize("wf, job, steps", list(_agent_jobs()), ids=lambda v: v if isinstance(v, str) else "")
def test_no_checkout_in_an_agent_job_persists_the_github_token(wf, job, steps):
    for s in steps:
        if str(s.get("uses", "")).startswith("actions/checkout"):
            assert (s.get("with") or {}).get("persist-credentials") is False, f"{wf}:{job}"


@pytest.mark.parametrize("wf, job, steps", [j for j in _agent_jobs() if j[0] in SCRUBBED],
                         ids=lambda v: v if isinstance(v, str) else "")
def test_agent_steps_scrub_secrets_from_tool_subprocesses(wf, job, steps):
    for s in steps:
        if AGENT in str(s.get("uses", "")):
            assert (s.get("env") or {}).get("CLAUDE_CODE_SUBPROCESS_ENV_SCRUB") == "1", f"{wf}:{job}"


def test_the_scrubbed_jobs_hold_no_live_google_credentials_during_the_agent():
    """The scrub drops GOOGLE_APPLICATION_CREDENTIALS. Safe only where no Google
    auth step runs before an agent step, or where its files are removed first."""
    for wf, job, steps in _agent_jobs():
        if wf not in SCRUBBED:
            continue
        live = False
        for s in steps:
            if "google-github-actions/auth" in str(s.get("uses", "")):
                live = True
            if live and "credentials" in (s.get("name") or "").lower() and "remove" in (s.get("name") or "").lower():
                live = False
            if AGENT in str(s.get("uses", "")):
                assert not live, f"{wf}:{job} has Google credentials live during an agent step"
