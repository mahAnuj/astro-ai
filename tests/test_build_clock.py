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
import prove_rows  # noqa: E402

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


SWEEP = "python scripts/mutate_behaviour_suite.py"


@pytest.mark.parametrize("cmd,early,late", [
    # What the engineer on #2179 ran, minute 24 to 91.
    (f"(timeout 1500 uv run {SWEEP} --changed-since HEAD > /tmp/m.out 2>&1; echo EXIT) &", False, False),
    (f"cd /x && uv run {SWEEP}", False, False),
    ('until grep -q "^EXIT" /tmp/m.out; do sleep 5; done; tail -25 /tmp/m.out', True, False),
    ('(uv run pytest -q 2>&1 | tail -4); git log -5', True, False),
    ("timeout 590 python -m pytest -q tests/", True, False),
    ("sleep 120; cat /tmp/m.out", True, False),
    # What a build still needs at any minute.
    (f"uv run {SWEEP} --preflight-only | tail -3", True, True),
    ("uv run python scripts/prove_rows.py scripts/mutations/a.py", True, True),
    ("uv run pytest -q tests/test_a.py", True, True),
    ("uv run pytest -q -k test_a", True, True),
    ("pkill -f mutate_behaviour_suite; ps aux | grep pytest; sleep 2; git status", True, True),
    (f"cat > /tmp/note.md <<'EOF'\nrun {SWEEP}\nEOF\ngit push", True, True),
    ("git commit -m 'x' && git push && gh pr create --fill", True, True),
])
def test_a_build_never_runs_the_sweep_and_never_waits_past_the_limit(cmd, early, late):
    event = {"tool_name": "Bash", "tool_input": {"command": cmd}}
    env = {bc.ENV: str(START)}
    for minute, allowed in ((10, early), (45, late)):
        rc, say = bc.hook(event, env, START + minute * 60)
        assert (rc == 0) is allowed, (minute, say)
        assert allowed or "GitHub runs" in say
    assert bc.hook(event, {}, START) == (0, "")       # no clock: a QA round, a fix run, a person


def test_prove_rows_tells_caught_from_missed_from_not_run(tmp_path, capsys):
    (tmp_path / "tests").mkdir()
    (tmp_path / "m.py").write_text("LIMIT = 45\nUNUSED = 1\n")
    (tmp_path / "tests/test_m.py").write_text(
        "import pathlib, sys\nsys.path.insert(0, str(pathlib.Path(__file__).parents[1]))\nimport m\n\n\n"
        "def test_limit():\n    assert m.LIMIT == 45\n\n\ndef test_red():\n    assert m.LIMIT == 1\n")
    def verdict(*row):
        return prove_rows.prove(tmp_path, ("x", *row))
    assert verdict("m.py", "LIMIT = 45", "LIMIT = 46", "test_limit") == "CAUGHT"
    assert verdict("m.py", "UNUSED = 1", "UNUSED = 2", "test_limit") == "MISSED"
    assert "does not pass on the code as it is" in verdict("m.py", "LIMIT = 45", "LIMIT = 46", "test_red")
    assert "anchor is in m.py 0 times" in verdict("m.py", "gone", "x", "test_limit")
    assert "not a test" in verdict("m.py", "LIMIT = 45", "LIMIT = 46", "test_nowhere")
    # A name defined in two files is proved against both (#2277): caught when either goes red.
    (tmp_path / "tests/test_m2.py").write_text("def test_limit():\n    assert True\n")
    assert verdict("m.py", "LIMIT = 45", "LIMIT = 46", "test_limit") == "CAUGHT"
    (tmp_path / "tests/test_m2.py").unlink()
    assert (tmp_path / "m.py").read_text().startswith("LIMIT = 45")
    (tmp_path / "rows.py").write_text(
        'MUTATIONS = [("a", "m.py", "LIMIT = 45", "LIMIT = 46", "test_limit"),\n'
        '             ("b", "m.py", "UNUSED = 1", "UNUSED = 2", "test_limit")]\n')
    assert prove_rows.main(["p", "rows.py"], tmp_path) == 1 and "1/2 caught" in capsys.readouterr().out
    assert prove_rows.main(["p", "rows.py", "a"], tmp_path) == 0
    assert prove_rows.main(["p", "rows.py", "zz"], tmp_path) == 2


def test_the_hook_is_wired_for_bash_too():
    hooks = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]["PreToolUse"]
    entry = next(h for h in hooks if "build_clock.py" in h["hooks"][0]["command"])
    assert {"Agent", "Task", "Bash"} <= set(entry["matcher"].split("|"))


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


# --- A QA round has a clock of its own (#2222) ---------------------------------------------------
# Run 51814695193 (PR #2200): the `qa` agent ran prove_rows.py over 14 files for ~85 minutes, the
# token died at minute 60, the verdict got HTTP 401 and the run ended green.

def _qa_env(tmp_path):
    return {bc.QA_LOG: str(tmp_path / "qa-verdicts.log")}


def _bash(cmd):
    return {"tool_name": "Bash", "tool_input": {"command": cmd}}


def _qa_clock(tmp_path, minute):
    """A QA round whose first hook call was at START, asked about at `minute`."""
    env = _qa_env(tmp_path)
    marker = tmp_path / "qa-verdicts.log.started"
    if not marker.exists():
        assert bc.hook(ENGINEER, env, START) == (0, "")        # the first call starts the clock
    return env, START + minute * 60


@pytest.mark.parametrize("minute,stopped", [(39, False), (40, True), (75, True)])
def test_a_qa_round_may_not_dispatch_qa_from_minute_40(tmp_path, minute, stopped):
    env, now = _qa_clock(tmp_path, minute)
    rc, say = bc.hook(QA, env, now)
    assert (rc == 2) is stopped
    assert ("Post the verdict NOW" in say) is stopped and (not stopped or "NOT RUN" in say)


@pytest.mark.parametrize("cmd", [
    f"uv run {SWEEP}",
    "uv run pytest -q",
    'until grep -q "^EXIT" /tmp/m.out; do sleep 5; done',
    "uv run python scripts/prove_rows.py scripts/mutations/a.py scripts/mutations/b.py",
])
def test_a_qa_round_runs_nothing_slow_from_minute_40(tmp_path, cmd):
    env, early = _qa_clock(tmp_path, 39)
    assert bc.hook(_bash(cmd), env, early) == (0, "")           # before the limit nothing is refused
    rc, say = bc.hook(_bash(cmd), env, START + 40 * 60)
    assert rc == 2 and "Post the verdict NOW" in say


@pytest.mark.parametrize("cmd", [
    "scripts/qa_verdict.sh --pr 2200 --sha abc --verdict PASS",
    "gh pr comment 2200 --body 'QA: PASS'",
    "git push origin HEAD",
    "uv run pytest -q tests/test_build_clock.py",
    "uv run python scripts/prove_rows.py --help",
])
def test_a_qa_round_can_still_post_its_verdict_at_minute_55(tmp_path, cmd):
    env, late = _qa_clock(tmp_path, 55)
    assert bc.hook(_bash(cmd), env, late) == (0, "")


@pytest.mark.parametrize("cmd", [
    "scripts/qa_verdict.sh --pr 1 --verdict PASS --sha abc --note 'Full suite (pytest) NOT RUN'",
    "scripts/qa_verdict.sh --pr 1 --verdict PASS --sha abc --note 'NOT RUN: full `uv run pytest`, sweep'",
    './scripts/qa_verdict.sh --pr 1 --verdict PASS --note "NOT RUN: uv run pytest"',
    "bash scripts/qa_verdict.sh --pr 1 --verdict PASS --note 'prove_rows.py NOT RUN'",
    'gh pr comment 1 --body "NOT RUN: uv run pytest (full suite), mutate_behaviour_suite.py"',
    "gh pr comment 1 --body 'prove_rows.py NOT RUN: uv run python scripts/prove_rows.py a.py'",
    "gh issue comment 2222 --body 'while waiting I did not sleep 300'",
    "git commit -m 'uv run pytest -q was green'",
    "cd /tmp && gh pr comment 1 --body 'uv run pytest -q NOT RUN'",
])
def test_a_verdict_post_that_names_a_slow_command_is_never_refused(tmp_path, cmd):
    # QA FAIL on #2222: the verdict's own NOT RUN note was refused at minute 50.
    env, late = _qa_clock(tmp_path, 50)
    assert bc.hook(_bash(cmd), env, late) == (0, "")


@pytest.mark.parametrize("cmd", [
    "bash -c 'uv run python scripts/prove_rows.py a.py'",
    "cd x && uv run python scripts/prove_rows.py a.py",
    "uv run pytest -q",
])
def test_the_post_exemption_does_not_unblock_a_slow_command(tmp_path, cmd):
    env, late = _qa_clock(tmp_path, 50)
    assert bc.hook(_bash(cmd), env, late)[0] == 2


def test_the_qa_clock_starts_once(tmp_path):
    env = _qa_env(tmp_path)
    assert bc.qa_minutes(env, START) == (0, bc.QA_LOG)
    assert bc.qa_minutes(env, START + 600) == (10, bc.QA_LOG)   # the second call reads the first's start
    assert (tmp_path / "qa-verdicts.log.started").read_text() == str(START)


def test_a_marker_a_parallel_hook_has_not_written_yet_is_minute_zero(tmp_path):
    env = _qa_env(tmp_path)
    (tmp_path / "qa-verdicts.log.started").write_text("")
    assert bc.qa_minutes(env, START + 99 * 60) == (0, bc.QA_LOG)


def test_a_marker_that_cannot_be_written_never_blocks_the_round(tmp_path):
    env = {bc.QA_LOG: str(tmp_path / "no-such-dir" / "qa-verdicts.log")}
    assert bc.qa_minutes(env, START) == (0, "")
    assert bc.hook(_bash("uv run pytest -q"), env, START + 99 * 60) == (0, "")
    assert bc.hook(QA, env, START + 99 * 60) == (0, "")


def test_a_build_clock_wins_over_the_qa_clock(tmp_path):
    env = {**_qa_env(tmp_path), bc.ENV: str(START)}
    assert bc.qa_minutes(env, START) == (0, "")
    assert "build clock" in bc.status(env, START + 20 * 60)
    assert not (tmp_path / "qa-verdicts.log.started").exists()
    assert bc.hook(_bash("uv run python scripts/prove_rows.py scripts/mutations/a.py"), env, START + 99 * 60) == (0, "")


def test_the_qa_clock_is_on_the_status_line(tmp_path):
    env = _qa_env(tmp_path)
    assert "QA clock: 0 of 40 min" in bc.status(env, START)
    assert "QA clock: 41 min, past the 40-minute limit" in bc.status(env, START + 41 * 60)
    assert bc.status({}, START) == ""


def test_the_qa_steps_carry_the_clock_rule():
    qa = (ROOT / ".claude/agents/qa.md").read_text()
    cycle = (ROOT / ".claude/commands/agent-cycle.md").read_text()
    step0c = cycle.split("## Step 0c ")[1].split("## Step 0d ")[0]
    for text in (qa.split("## What makes a FAIL")[0], step0c):
        assert "40-minute clock, enforced by the hook" in text
        assert "NOT RUN" in text and "mutants" in text
