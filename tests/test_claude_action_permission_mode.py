"""Every claude-code-action step runs with a strict tool list and a pinned action (#1172).

claude-code-action switched its default to AUTO mode on 2026-11-12 (its PR #2004,
"Run sessions in auto mode by default"). In auto mode a safety review may pass a
tool call that no --allowedTools rule covers, so every allow/deny list in the
loop became advisory -- including agent-research's Edit bans on the rule modules.
We used the floating `@v1` tag in all 13 references, so the change arrived with
no diff in this repo. Runs setting `allowed_bots` kept the old defaults; the
other seven workflows did not.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WFS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
STRICT = {"default", "acceptEdits"}
PINNED = re.compile(r"^anthropics/claude-code-action@[0-9a-f]{40}$")


def _claude_steps():
    for wf in WFS:
        doc = yaml.safe_load(wf.read_text())
        for job_name, job in (doc.get("jobs") or {}).items():
            for step in job.get("steps") or []:
                if "claude-code-action" in (step.get("uses") or ""):
                    yield wf.name, job_name, step


def test_there_are_claude_steps_to_check():
    assert len(list(_claude_steps())) >= 13


def test_every_claude_step_sets_a_strict_permission_mode():
    bad = []
    for wf, job, step in _claude_steps():
        args = (step.get("with") or {}).get("claude_args") or ""
        # The action drops every line whose first non-blank character is `#`
        # (base-action stripShellComments at the pinned SHA), so a commented-out
        # mode is NO mode. QA on #1174: `# --permission-mode default` passed the
        # raw-string check while the step fell back to auto.
        live = "\n".join(ln for ln in args.splitlines() if not ln.strip().startswith("#"))
        modes = re.findall(r"--permission-mode\s+(\S+)", live)
        if len(modes) != 1 or modes[0] not in STRICT:
            bad.append(f"{wf}:{job} -> {modes or 'none'}")
    assert not bad, "auto/bypass/missing permission mode: " + "; ".join(bad)


def test_every_claude_steps_arguments_open_with_a_flag():
    """2026-12-28: agent-design, -discover, -infra, -research and -sync opened `claude_args` with a
    comment, and their runs' own "SDK options" show no maxTurns, allowedTools or disallowedTools. The
    steps with `allowed_bots`, or with no comment, had them, and so did the same comment before the
    action made auto mode its default on 2026-11-12."""
    bad = [f"{wf}:{job}" for wf, job, step in _claude_steps()
           if not ((step.get("with") or {}).get("claude_args") or "").startswith("--")]
    assert not bad, "a comment on the first line swallows every flag: " + "; ".join(bad)


def test_every_claude_step_pins_the_action_to_a_commit():
    bad = [f"{wf}:{job} uses {step['uses']}" for wf, job, step in _claude_steps()
           if not PINNED.match(step["uses"].split()[0])]
    assert not bad, "a floating tag lets an upstream default change in silently: " + "; ".join(bad)
