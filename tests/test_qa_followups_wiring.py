"""Workflow halves of four QA follow-ups the loop cannot author (session PR, 2026-11-26):
#1283 rename detection, #1290 qa-on-green's group, #1299 a failed compare, #1286 an unread
chief ruling. Each pins the shape a revert would undo."""
from __future__ import annotations

import subprocess
from pathlib import Path

import yaml

WF = Path(__file__).resolve().parents[1] / ".github" / "workflows"


def _doc(name):
    return yaml.safe_load((WF / name).read_text())


def _runs(name):
    doc = _doc(name)
    return "\n".join(s.get("run", "") for j in doc["jobs"].values() for s in j.get("steps", []))


def _git(repo, *args):
    return subprocess.run(
        ["git", "-c", "user.email=t@t", "-c", "user.name=t", "-c", "commit.gpgsign=false", *args],
        cwd=repo, check=True, capture_output=True, text=True).stdout.strip()


def test_the_scope_diff_lists_both_sides_of_a_rename(tmp_path):
    """#1283: rename detection prints only the new path, so src/ -> measurements/ read as
    measurements-only and the gates skipped while the merge deleted a shipped file.

    #1518 item 2: this ran no git, it only looked for `--no-renames` in the text. It now
    lifts each workflow's own `changed=$(` line, runs it with bash in a real repo holding a
    real rename, and reads what it printed. None of the workflow's logic is reimplemented."""
    repo = tmp_path / "repo"
    (repo / "src").mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    # Enough body that git's similarity score would call the move a rename.
    (repo / "src" / "app.py").write_text("print('shipped')\n" * 40)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")
    (repo / "measurements").mkdir()
    _git(repo, "mv", "src/app.py", "measurements/app.py")
    _git(repo, "commit", "-q", "-m", "move out of src")
    for wf in ("pr-gates.yml", "verify-build.yml"):
        line = next(l for l in _runs(wf).splitlines() if "changed=$(" in l and "git diff --name-only" in l)
        out = subprocess.run(["bash", "-c", f'base={base}; {line.strip()}; printf "%s\\n" "$changed"'],
                             cwd=repo, check=True, capture_output=True, text=True).stdout.splitlines()
        assert "src/app.py" in out and "measurements/app.py" in out, f"{wf}: {line.strip()} -> {out}"


def test_qa_on_green_serialises_per_branch_not_per_workflow():
    group = _doc("qa-on-green.yml")["concurrency"]["group"]
    assert group.startswith("qa-on-green-${{ github.event.workflow_run.head_branch }}-${{")
    assert "${{ github.event.workflow_run.name }}" not in group, "never the bare workflow name (#1290)"


def test_a_failed_compare_is_red_not_a_silent_skip():
    run = _runs("close-on-evidence.yml")
    i = run.index('if [ "$rel" = "error" ]; then')
    assert run.index("exit 1", i) < run.index('if [ "$rel" != "ahead" ]; then')


def test_an_unread_chief_ruling_keeps_the_label():
    """#1286: non-numeric counted as zero, and the step then removed `chief-cleared` as stale."""
    run = next(s["run"] for s in _doc("agent-merge.yml")["jobs"]["merge"]["steps"] if s.get("id") == "boundary")
    # Since 2026-12-23 the count reads REST and a failed read sets `unreadable` itself.
    assert "                ruled=unreadable\n" in run
    keep = run.index("keeping the hold and the label")
    assert run.index("exit 0", keep) < run.index('--remove-label "chief-cleared"')


def test_the_ask_audit_prompt_names_both_refusals_it_cannot_fix_by_editing():
    """#1384: an --issue refusal and the cap refusal were undescribed, so the agent retried them."""
    text = (WF / "agent-measure.yml").read_text()
    assert "REFUSED #<n> is not an issue this audit filed" in text
    assert "REFUSED cap reached" in text


def test_no_workflow_cites_the_moved_agent_cycle_step():
    """#1303: Step 4 lives in .claude/commands/agent-cycle/build.md since #1257."""
    for wf in ("agent-work.yml", "agent-merge.yml", "qa-on-green.yml"):
        assert "agent-cycle.md Step" not in (WF / wf).read_text(), wf
