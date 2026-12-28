"""A run whose agent wrote nothing ends red and names the tools it was refused (2026-12-28)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import agent_left_nothing as aln  # noqa: E402


def _log(tmp_path, *calls):
    f = tmp_path / "log.json"
    f.write_text(json.dumps([{"type": "system"}, {"type": "result", "permission_denials": [
        {"tool_name": n, "tool_input": i} for n, i in calls]}]))
    return str(f)


def test_a_written_file_passes_and_an_empty_or_missing_one_fails(tmp_path, capsys):
    good, empty = tmp_path / "a.md", tmp_path / "b.md"
    good.write_text("report"), empty.write_text(" \n")
    log = _log(tmp_path)
    assert aln.main(["x", "--log", log, str(good)]) == 0
    assert aln.main(["x", "--log", log, str(empty)]) == 1
    assert aln.main(["x", "--log", log, str(good), str(tmp_path / "no.md")]) == 1
    out = capsys.readouterr().out
    assert "::error::" in out and "no.md" in out and "no tool call was refused" in out


def test_it_names_what_was_refused_and_never_prints_the_command(tmp_path, capsys):
    log = _log(tmp_path, ("Bash", {"command": "gh issue view 7 --json body  # visitor@example.com"}),
               ("Bash", {"command": "gh api x"}), ("Bash", {"command": "TOKEN=abc123 curl y"}),
               ("Bash", {"command": "ghp_lowercase1 --x"}), ("Bash", "not a dict"),
               ("Write", {"file_path": "/tmp/report.md", "content": "private words"}))
    assert aln.main(["x", "--log", log, str(tmp_path / "no.md")]) == 1
    out = capsys.readouterr().out
    assert "Bash (gh) x2" in out and "Bash x3" in out and "Write x1" in out
    for secret in ("visitor", "abc123", "private", "issue view", "ghp_", "not a dict"):
        assert secret not in out


@pytest.mark.parametrize("text", [None, "not json", '{"type": "result"}', '[{"type": "result"}]'])
def test_a_log_it_cannot_read_still_fails_the_run(text, tmp_path, capsys):
    log = tmp_path / "log.json"
    if text:
        log.write_text(text)
    assert aln.main(["x", "--log", str(log), str(tmp_path / "no.md")]) == 1
    assert "unknown" in capsys.readouterr().out


# (workflow, job, the agent step, the check after it, the file)
CHECKS = [("agent-design", "design", "agent", "Check the report was written", "/tmp/report.md"),
          ("agent-infra", "infra", "agent", "Check the report was written", "/tmp/report.md"),
          ("agent-research", "research", "agent", "Check the report was written", "/tmp/report.md"),
          ("agent-sync", "sync", "sync", "Check the sync record was written", "/tmp/report.md"),
          ("agent-sync", "sync", "chief", "Check the review wrote what this run is for", "/tmp/chief-guidance.md")]


@pytest.mark.parametrize("wf, job, agent, name, written", CHECKS)
def test_each_run_checks_its_own_agents_file(wf, job, agent, name, written):
    steps = yaml.safe_load((ROOT / ".github" / "workflows" / f"{wf}.yml").read_text())["jobs"][job]["steps"]
    at = next(i for i, s in enumerate(steps) if s.get("id") == agent)
    assert "claude-code-action" in steps[at]["uses"]
    check = steps[at + 1]
    assert check["name"] == name, "right after the agent: a second one overwrites the log"
    assert "always()" in check["if"] and "continue-on-error" not in check
    assert check["env"]["LOG"] == f"${{{{ steps.{agent}.outputs.execution_file }}}}"
    assert "agent_left_nothing.py" in check["run"] and written in check["run"]
    # What was written is still kept when the check is red.
    assert all("always()" in str(s.get("if")) for s in steps[at + 2:])


def test_chiefs_own_rules_agree_with_the_run_on_a_week_with_no_goals():
    """#2324: its definition said "write no goals files" on the Tuesday run asked to write them."""
    rules = " ".join((ROOT / ".claude" / "agents" / "chief.md").read_text().split())
    assert "write no goals files" not in rules
    assert "`current` means this week has no goals, so write `/tmp/weekly-goals.md`" in rules


@pytest.mark.parametrize("goals_for, wants_goals", [("none", False), ("current", True), ("next", True)])
def test_a_review_that_sets_goals_must_write_them(goals_for, wants_goals, tmp_path):
    steps = yaml.safe_load((ROOT / ".github" / "workflows" / "agent-sync.yml").read_text())["jobs"]["sync"]["steps"]
    run = next(s["run"] for s in steps if s.get("name") == "Check the review wrote what this run is for")
    (tmp_path / "python3").write_text('#!/bin/sh\necho "$@"\n')
    (tmp_path / "python3").chmod(0o755)
    said = subprocess.run(["bash", "-eo", "pipefail", "-c", run], capture_output=True, text=True, check=True,
                          env={"PATH": f"{tmp_path}:/usr/bin:/bin", "LOG": "l", "GOALS_FOR": goals_for}).stdout
    assert "/tmp/chief-guidance.md" in said and ("/tmp/weekly-goals.md" in said) is wants_goals
