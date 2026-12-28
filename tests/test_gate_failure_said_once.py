"""agent-merge says "pr-gates failed" on the issue once per commit, however often the gates re-run."""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SHA = "3981af506fd01678d01af4289a39005b106df631"
SAID = f"`pr-gates` failed on PR #2219 (`{SHA}`), conclusion: failure."


def _step():
    jobs = yaml.safe_load((ROOT / ".github" / "workflows" / "agent-merge.yml").read_text())["jobs"]
    return next(s for j in jobs.values() for s in j["steps"] if s.get("name") == "Report a failure onto the issue")


@pytest.mark.parametrize("before, posts", [
    (SAID, False),                                       # the gates re-ran on the same head
    (SAID.replace(SHA, "1a920d94" * 5), True),           # another commit
    (SAID.replace("#2219", "#221"), True),               # another PR
    ("", True),
    (None, True),                                        # the comments could not be read
])
def test_a_failure_is_said_once_per_commit(before, posts, tmp_path):
    (tmp_path / "said").write_text(before or "")
    (tmp_path / "gh").write_text(f"""#!/bin/sh
if [ "$1" = api ]; then {"cat " + str(tmp_path / "said") if before is not None else "exit 1"}; exit; fi
echo "$@" >> {tmp_path}/posted
""")
    (tmp_path / "gh").chmod(0o755)
    env = {"PATH": f"{tmp_path}:/usr/bin:/bin", "GH_REPO": "o/r", "PR_BRANCH": "partial/2048-tulsi-vivah",
           "PR_NUMBER": "2219", "PR_SHA": SHA, "RUN_CONCLUSION": "failure", "RUN_URL": "u"}
    subprocess.run(["bash", "-eo", "pipefail", "-c", _step()["run"]], env=env, check=True, capture_output=True)
    said = tmp_path / "posted"
    assert said.exists() is posts
    if posts:
        assert f"issue comment 2048 --repo o/r --body `pr-gates` failed on PR #2219 (`{SHA}`)" in said.read_text()


def test_only_the_loops_own_comment_counts():
    assert 'select(.user.login == "github-actions[bot]")' in _step()["run"]
