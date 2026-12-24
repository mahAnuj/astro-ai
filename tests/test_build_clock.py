"""A build opens its PR by minute 45 and leaves the judging to its own QA round (#821)."""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_clock as bc  # noqa: E402
import pre_qa_check as pqc  # noqa: E402

START = 1_800_000_000
QA = {"tool_name": "Agent", "tool_input": {"subagent_type": "qa", "prompt": "judge it"}}
ENGINEER = {"tool_name": "Agent", "tool_input": {"subagent_type": "backend-engineer", "prompt": "fix it"}}


@pytest.mark.parametrize("minute,event,stopped", [
    (44, QA, False),
    (45, QA, True),
    (110, QA, True),
    (110, ENGINEER, False),        # a fix in hand is still finished
])
def test_only_a_late_qa_dispatch_is_stopped(minute, event, stopped):
    rc, say = bc.hook(event, {bc.ENV: str(START)}, START + minute * 60)
    assert (rc == 2) is stopped
    assert ("push the branch, open the PR" in say) is stopped


def test_an_event_of_another_shape_is_let_through():
    assert bc.hook({"tool_name": "Agent", "tool_input": "qa"}, {bc.ENV: "1"}, START) == (0, "")


def test_a_qa_round_a_fix_run_and_a_persons_session_have_no_clock():
    assert bc.hook(QA, {}, START) == (0, "") and bc.status({}, START) == ""
    steps = yaml.safe_load((ROOT / ".github/workflows/agent-work.yml").read_text())["jobs"]["cycle"]["steps"]
    clock = next(i for i, s in enumerate(steps) if bc.ENV in str(s.get("run")))
    agent = next(i for i, s in enumerate(steps) if "claude-code-action" in str(s.get("uses")))
    assert clock < agent
    assert steps[clock]["if"] == "github.event.inputs.pr == '' && github.event.inputs.fix_pr == ''"


def test_the_clock_says_what_to_do_on_both_sides_of_the_limit():
    env = {bc.ENV: str(START)}
    assert "`qa` may be dispatched" in bc.status(env, START + 20 * 60)
    late = bc.status(env, START + 50 * 60)
    assert "Do not dispatch `qa`" in late and "end the run" in late


def test_the_pre_qa_check_prints_the_clock_and_keeps_its_verdict_last(monkeypatch, capsys):
    monkeypatch.setenv(bc.ENV, str(int(time.time()) - 50 * 60))
    monkeypatch.setattr(pqc, "changed_files", lambda: None)
    pqc.main(())
    lines = capsys.readouterr().out.strip().splitlines()
    assert "past the 45-minute limit" in lines[-2] and lines[-1].startswith("pre-QA check:")


def test_the_hook_is_wired_and_a_branch_without_the_script_is_not_stopped():
    entry = next(h for h in json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]["PreToolUse"]
                 if "Agent" in h["matcher"])

    def run(project):
        return subprocess.run(["bash", "-c", entry["hooks"][0]["command"]], input=json.dumps(QA), text=True,
                              capture_output=True, env={"PATH": "/usr/bin:/bin", bc.ENV: "1000",
                                                        "CLAUDE_PROJECT_DIR": str(project)}).returncode
    assert run(ROOT) == 2
    assert run(ROOT / "docs") == 0


def test_the_build_step_carries_the_rule():
    build = (ROOT / ".claude/commands/agent-cycle/build.md").read_text()
    step3 = build.split("## Step 3 ")[1].split("## Step 3.6")[0]
    assert "By minute 45, push, open the PR and stop" in step3
