"""What a build cycle may not do, and what it must say when it stops early (#633, #698, #413).

All three live in strings nothing type-checks: a deny list inside `claude_args`, an `env:` key,
and a shell step. Each was missing and nothing went red."""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CYCLE = yaml.safe_load((ROOT / ".github/workflows/agent-work.yml").read_text())["jobs"]["cycle"]["steps"]


def _agent() -> dict:
    return next(s for s in CYCLE if "claude-code-action" in s.get("uses", ""))


def _denied() -> set[str]:
    line = next(l for l in _agent()["with"]["claude_args"].splitlines()
                if l.strip().startswith("--disallowedTools"))
    return set(re.findall(r"Bash\(([^)]*):\*\)", line))


@pytest.mark.parametrize("verb", ["gh pr merge", "gh pr review", "gh pr edit", "gh pr close"])
def test_the_cycle_cannot_route_around_a_hold(verb):
    """#633: chief and the steward were denied these and the cycle was not, so it could merge a
    held PR or strip the label."""
    assert verb in _denied()


def test_what_the_cycle_legitimately_runs_is_still_allowed():
    """`gh pr ready` un-drafts its own PR; step 0 closes an issue that does not reproduce."""
    for verb in ("gh pr ready", "gh pr create", "gh pr comment", "gh issue close", "gh issue comment"):
        assert not any(verb.startswith(d) for d in _denied()), verb


def test_no_command_the_cycle_reads_tells_it_to_run_a_denied_verb():
    pages = [ROOT / ".claude/commands/agent-cycle.md", *(ROOT / ".claude/commands/agent-cycle").glob("*.md"),
             *(ROOT / ".claude/agents" / f"{n}.md" for n in ("backend-engineer", "frontend-engineer", "qa", "dev-lead"))]
    for page in pages:
        for verb in ("gh pr merge", "gh pr review", "gh pr edit", "gh pr close"):
            assert not re.search(rf"^\s*{verb}\b", page.read_text(), re.M), f"{page.name}: {verb}"


def test_the_agent_step_knows_the_repository():
    """#698: without it the agent asks `gh repo view`, which the deny list refuses."""
    assert _agent()["env"]["GH_REPO"] == "${{ github.repository }}"
    assert "gh repo" in _denied()


# --- shipped but unverified -------------------------------------------------

STEP = next(s for s in CYCLE if s.get("name") == "Say when a cycle leaves work nobody verified")


def _say(tmp_path: Path, prs: list[dict] | None, branch: str | None = "issue/12-x"):
    """Run the step in a scratch repo. `prs=None` makes `gh` fail."""
    git = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, check=True, capture_output=True)  # noqa: E731
    git("init", "-q", "-b", "main")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x")
    if branch:
        git("branch", branch)
    (tmp_path / "bin").mkdir()
    gh = tmp_path / "bin" / "gh"
    # The real --jq program runs, on the real jq.
    gh.write_text("#!/bin/bash\n" + ("exit 1\n" if prs is None else
                  'while [ $# -gt 0 ]; do if [ "$1" = --jq ]; then f="$2"; fi; shift; done\n'
                  'printf "%s" "$PRS" | jq -r "$f"\n'))
    gh.chmod(0o755)
    summary = tmp_path / "summary"
    summary.write_text("")
    r = subprocess.run(["bash", "-e", "-c", STEP["run"]], cwd=tmp_path, capture_output=True, text=True,
                       env={"PATH": f"{tmp_path / 'bin'}:{os.environ['PATH']}", "GH_REPO": "o/r",
                            "PRS": json.dumps(prs), "GITHUB_STEP_SUMMARY": str(summary)})
    assert r.returncode == 0, r.stderr      # never fails the run: chain_cycle needs a success
    return r.stdout, summary.read_text()


def _pr(*labels, draft=True):
    return {"number": 410, "isDraft": draft, "labels": [{"name": n} for n in labels]}


def test_an_open_pr_with_no_verdict_is_named(tmp_path):
    """Run 39019457404: a commit, a draft PR, no verdict, and a green run that said nothing."""
    out, summary = _say(tmp_path, [_pr()])
    assert "::warning::shipped but unverified: PR #410, still a draft" in out
    assert "### Shipped but unverified" in summary


@pytest.mark.parametrize("prs", [[_pr("qa-pass", draft=False)], [_pr("qa-fail")], []])
def test_a_verified_or_absent_pr_says_nothing(tmp_path, prs):
    out, summary = _say(tmp_path, prs)
    assert "::warning::" not in out and summary == ""


def test_a_run_that_never_branched_says_nothing(tmp_path):
    out, summary = _say(tmp_path, [_pr()], branch=None)
    assert "::warning::" not in out and summary == ""


def test_an_unreadable_pr_is_not_called_verified(tmp_path):
    out, _ = _say(tmp_path, None)
    assert "::warning::could not read the PR" in out


def test_it_runs_after_a_green_agent_step_too():
    assert STEP["if"].startswith("always()")
    names = [s.get("name") for s in CYCLE]
    assert names.index("Push the branch and open the PR") < names.index(STEP["name"])
