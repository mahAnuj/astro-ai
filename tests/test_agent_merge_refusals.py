"""agent-merge's Merge step: the squash message, and a merge GitHub refuses (#975, #931, #391).

Both were silent. A closing word in the squash commit closed the issue in the second the PR
merged, before anything had looked at production; and a cleared, green PR that GitHub refuses
to merge for this token left one red run nobody read. The step is lifted out of the workflow
and run against a stub `gh`, as test_agent_merge_sweep.py does for the walk."""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

import pytest
import yaml

WF = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "agent-merge.yml"
SHA = "a" * 40
REFUSAL = ("GraphQL: refusing to allow a GitHub App to create or update workflow "
           "`.github/workflows/x.yml` without `workflows` permission (mergePullRequest)")

GH = r'''#!/usr/bin/env python3
import json, os, subprocess, sys
a = sys.argv[1:]
with open(os.environ["LOG"], "a") as f:
    f.write(json.dumps(a) + "\n")
if a[:2] == ["pr", "view"]:
    if os.environ.get("TITLE_FAIL"):
        sys.exit(1)
    print(json.dumps({"title": os.environ["TITLE"]}))
elif a[0] == "api" and "/commits" in " ".join(a):
    if os.environ.get("COMMITS_FAIL"):
        sys.exit(1)
    for m in json.loads(os.environ["COMMITS"]):
        print("* " + m)
elif a[0] == "api" and "/comments" in " ".join(a):
    # The real filter over a canned payload (#2151): printing ids whatever the filter
    # says would leave the login and the head it matches untested.
    subprocess.run(["jq", "-r", a[a.index("--jq") + 1]], input=os.environ.get("TOLD", "[]"), text=True, check=True)
elif a[:2] == ["pr", "merge"] and os.environ.get("REFUSE"):
    print(os.environ["REFUSE"], file=sys.stderr)
    sys.exit(1)
'''


def _steps() -> list[dict]:
    return yaml.safe_load(WF.read_text())["jobs"]["merge"]["steps"]


def _step(name: str) -> dict:
    return next(s for s in _steps() if s.get("name") == name)


def merge(tmp_path: Path, *, title="T", commits=("one",), branch="issue/12-x", **env):
    """Run the Merge step. Returns (process, gh calls, GITHUB_OUTPUT text)."""
    (tmp_path / "bin").mkdir(exist_ok=True)
    gh = tmp_path / "bin" / "gh"
    gh.write_text(GH)
    gh.chmod(0o755)
    log, out = tmp_path / "log", tmp_path / "out"
    log.write_text("")
    out.write_text("")
    # Two steps, one shell each in Actions; /tmp is redirected so runs do not share files.
    script = _step("Write the squash message")["run"] + "\n(" + _step("Merge")["run"] + "\n)"
    script = script.replace("/tmp/", f"{tmp_path}/")
    p = subprocess.run(["bash", "-e", "-c", script], capture_output=True, text=True,
                       env={"PATH": f"{tmp_path / 'bin'}:{os.environ['PATH']}", "LOG": str(log),
                            "GITHUB_OUTPUT": str(out), "GH_REPO": "o/r", "PR_NUMBER": "7",
                            "PR_BRANCH": branch, "PR_SHA": SHA, "TITLE": title,
                            "COMMITS": json.dumps(list(commits)), **env})
    return p, [json.loads(l) for l in log.read_text().splitlines()], out.read_text()


def _arg(call: list[str], flag: str) -> str:
    return call[call.index(flag) + 1]


def _merge_call(calls):
    return next(c for c in calls if c[:2] == ["pr", "merge"])


@pytest.mark.parametrize("word", ["closes #12", "Close #12", "fixes: #12", "Fixed #12", "resolves  #12",
                                  "RESOLVED #12", "closes o/r#12", "fix https://github.com/o/r/issues/12",
                                  "closes:#12"])
def test_no_closing_word_reaches_the_squash_commit(tmp_path, word):
    p, calls, _ = merge(tmp_path, title=f"Do it, {word}", commits=(f"Do it\n\n{word}", f"More ({word})"))
    assert p.returncode == 0, p.stderr
    m = _merge_call(calls)
    text = _arg(m, "--subject") + "\n" + Path(_arg(m, "--body-file")).read_text()
    assert not re.search(r"(?i)\b(close[sd]?|fix(e[sd])?|resolve[sd]?)(:\s*|\s+)(\S*#\d+|https://)", text), text
    assert text.lower().count("refs") == 3 and text.count("12") >= 3, "the number must survive as a reference"


def test_the_rest_of_the_message_is_kept(tmp_path):
    _, calls, _ = merge(tmp_path, title="Prefix fixes 3 dates", commits=(
        "Subject\n\nfixes the #1 page; closes the door.\n\nCo-Authored-By: A <a@b.c>",))
    m = _merge_call(calls)
    assert _arg(m, "--subject") == "Prefix fixes 3 dates (#7)"
    assert Path(_arg(m, "--body-file")).read_text().strip() == ("* Subject\n\nfixes the #1 page; closes the door.\n\n"
                                 "Co-Authored-By: A <a@b.c>")
    assert "--squash" in m and "--delete-branch" in m


def test_unreadable_commits_merge_with_a_plain_body_not_githubs_default(tmp_path):
    p, calls, _ = merge(tmp_path, commits=("closes #12",), COMMITS_FAIL="1")
    assert p.returncode == 0 and Path(_arg(_merge_call(calls), "--body-file")).read_text().strip() == "See PR #7."


def test_an_unreadable_title_stops_before_the_merge(tmp_path):
    p, calls, _ = merge(tmp_path, TITLE_FAIL="1")
    assert p.returncode != 0 and not any(c[:2] == ["pr", "merge"] for c in calls)


def test_a_merge_is_recorded_and_the_follow_ups_need_it(tmp_path):
    p, calls, out = merge(tmp_path)
    assert p.returncode == 0 and "merged=true" in out
    assert any(c[:2] == ["issue", "comment"] for c in calls)
    for name in ("Verify production after the merge", "Gate the merge result on main"):
        assert "steps.merge.outputs.merged == 'true'" in _step(name)["if"], name


def test_a_workflows_refusal_is_said_on_the_pr_and_does_not_read_as_a_merge(tmp_path):
    p, calls, out = merge(tmp_path, REFUSE=REFUSAL)
    assert p.returncode == 0, p.stderr
    said = [c for c in calls if c[:2] == ["pr", "comment"]]
    assert len(said) == 1 and _arg(said[0], "--body").startswith(
        f"agent-merge: GitHub refused the merge at {SHA}")
    assert "merged=true" not in out and not any(c[:2] == ["issue", "comment"] for c in calls)


def _told(login="github-actions[bot]", sha=SHA):
    return json.dumps([{"id": 991, "user": {"login": login}, "body": f"agent-merge: GitHub refused the merge at {sha}\n\nWhy"}])


def test_the_refusal_is_said_once_per_head(tmp_path):
    p, calls, _ = merge(tmp_path, REFUSE=REFUSAL, TOLD=_told())
    assert p.returncode == 0 and not any(c[:2] == ["pr", "comment"] for c in calls)


@pytest.mark.parametrize("told", [_told(login="stranger"), _told(sha="b" * 40)])
def test_an_outsiders_or_an_older_heads_comment_does_not_silence_the_refusal(tmp_path, told):
    p, calls, _ = merge(tmp_path, REFUSE=REFUSAL, TOLD=told)
    assert p.returncode == 0 and sum(c[:2] == ["pr", "comment"] for c in calls) == 1


def test_a_title_that_already_names_the_pr_is_not_given_the_number_twice(tmp_path):
    _, calls, _ = merge(tmp_path, title="Do it (#7)")
    assert _arg(_merge_call(calls), "--subject") == "Do it (#7)"


@pytest.mark.parametrize("merged,says", [("true", "merged #7"), ("", "GitHub refused #7")])
def test_the_next_sweep_does_not_call_a_refusal_a_merge(tmp_path, merged, says):
    """#2151: a refused merge ends green, so this step ran and announced "merged #N"."""
    step = _step("Sweep again after a merge")
    assert step["env"]["MERGED"] == "${{ steps.merge.outputs.merged }}"
    p = subprocess.run(["bash", "-e", "-c", "gh() { :; }\n" + step["run"]], capture_output=True, text=True,
                       env={"PATH": os.environ["PATH"], "MERGED": merged, "PR_NUMBER": "7", "GH_REPO": "o/r"})
    assert p.returncode == 0 and p.stdout.startswith(f"::notice::{says}; dispatched another sweep"), p.stdout


def test_any_other_merge_failure_stays_red(tmp_path):
    p, calls, out = merge(tmp_path, REFUSE="GraphQL: Pull request is in draft state")
    assert p.returncode != 0 and "draft state" in p.stderr
    assert not any(c[:2] == ["pr", "comment"] for c in calls) and "merged=true" not in out


# --- the walk --------------------------------------------------------------

def _walk_with(tmp_path, shortlist, answers: str):
    """The sweep's walk with a `gh` whose behaviour is given as shell `case` arms."""
    run = _step("Find the pull request")["run"]
    loop = re.search(r'(\n\s*n=""\n\s*for cand in \$candidates; do.*?\n\s*done\n)', run, re.S).group(1)
    (tmp_path / "bin").mkdir(exist_ok=True)
    gh = tmp_path / "bin" / "gh"
    gh.write_text(f'#!/bin/bash\ncase " $* " in\n{answers}\nesac\n')
    gh.chmod(0o755)
    script = (f'candidates="{shortlist}"\nGH_REPO=o/r\nhead_checks() {{ echo "gates=completed:success"; }}\n'
              f'{loop}\nprintf "PICKED=%s\\n" "$n"\n')
    r = subprocess.run(["bash", "-e", "-c", script], capture_output=True, text=True,
                       env={"PATH": f"{tmp_path / 'bin'}:/usr/bin:/bin", "MERGEABLE_WAIT": "0"})
    return re.search(r"PICKED=(\d*)", r.stdout).group(1), r.stdout + r.stderr


def test_a_gh_that_prints_and_then_fails_is_unreadable(tmp_path):
    """#391: `$(gh ... || echo "")` keeps what a failing gh already printed."""
    picked, out = _walk_with(tmp_path, "352 356", '''
*" 352 "*mergeable*) printf MERGEABLE; exit 1;;
*mergeable*) printf MERGEABLE;;
*headRefOid*) printf abc;;''')
    assert picked == "356", out
    assert "skipping #352 — mergeable=unreadable" in out


def test_a_head_that_prints_and_then_fails_is_not_checked(tmp_path):
    picked, out = _walk_with(tmp_path, "352", '''
*mergeable*) printf MERGEABLE;;
*headRefOid*) printf abc; exit 1;;''')
    assert picked == "" and "checks not green: unreadable" in out


def test_a_head_github_refused_is_skipped_for_the_next_one(tmp_path):
    picked, out = _walk_with(tmp_path, "352 356", '''
*mergeable*) printf MERGEABLE;;
*headRefOid*) printf abc;;
*issues/352/comments*) echo 991;;''')
    assert picked == "356", out
    assert "skipping #352 — GitHub refused to merge" in out


def test_an_unreadable_comment_list_is_not_a_refusal(tmp_path):
    picked, out = _walk_with(tmp_path, "352", '''
*mergeable*) printf MERGEABLE;;
*headRefOid*) printf abc;;
*) exit 1;;''')
    assert picked == "352", out


def test_the_walk_reads_the_marker_the_merge_step_writes():
    marker = "agent-merge: GitHub refused the merge at $"
    assert _step("Find the pull request")["run"].count(marker + "csha") == 1
    assert _step("Merge")["run"].count(marker + "PR_SHA") == 2
