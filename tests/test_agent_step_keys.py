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


ENABLE = "bash scripts/enable_subprocess_scrub.sh"


@pytest.mark.parametrize("wf, job, steps", [j for j in _agent_jobs() if j[0] in SCRUBBED],
                         ids=lambda v: v if isinstance(v, str) else "")
def test_the_scrub_is_enabled_before_every_agent_step_and_never_forced(wf, job, steps):
    """The scrub is exported only by scripts/enable_subprocess_scrub.sh, after it has
    installed bubblewrap + socat and seen bwrap start. A step-level
    CLAUDE_CODE_SUBPROCESS_ENV_SCRUB: "1" would force it on with no sandbox, and the
    agent's Bash would not start (independent QA on #2114, run 50698711549)."""
    runs = [i for i, s in enumerate(steps) if s.get("run", "").strip() == ENABLE]
    agents = [i for i, s in enumerate(steps) if AGENT in str(s.get("uses", ""))]
    assert runs and runs[0] < agents[0], f"{wf}:{job}"
    enable = steps[runs[0]]
    assert enable.get("continue-on-error") is True, "a failed install must not stop the loop"
    first_if = steps[agents[0]].get("if")
    assert enable.get("if") in (None, first_if) and all(
        enable.get("if") is None or steps[a].get("if") in (first_if, "steps.acted.outputs.ok == 'false'")
        for a in agents), f"{wf}:{job}: some agent step can run without the enable step"
    for a in agents:
        assert "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB" not in (steps[a].get("env") or {}), f"{wf}:{job}"


def test_the_enable_script_exports_the_scrub_only_when_the_sandbox_works():
    text = (ROOT / "scripts" / "enable_subprocess_scrub.sh").read_text()
    guard = text.index("command -v socat")
    export = text.index('echo "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1" >> "$GITHUB_ENV"')
    assert guard < export and "bwrap --ro-bind / /" in text[guard:export]
    assert text.rstrip().endswith("exit 0"), "the step must never fail the job"


def test_the_ask_audit_gets_its_sandbox_installed_first():
    wf = yaml.safe_load((WF / "agent-measure.yml").read_text())
    steps = wf["jobs"]["measure"]["steps"]
    names = [s.get("name") for s in steps]
    assert names.index("Install the subprocess isolation the audit's scrub needs") < names.index("Audit the /ask answers")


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
