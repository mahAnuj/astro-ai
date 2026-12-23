"""prompteval must fire on a change to what the model RECEIVES, not only the .txt.

WHY THIS IS A TEST, given the charter in conftest.py.

`eval_prompts.py` exists because of the owner's 2026-11-13 instruction,
"ensuring every prompt change is properly evaluated". It runs base vs head over
8 fixture charts and has a judge gate the result. It works.

It was watching the wrong thing. MEASURED over the 30 days to 2026-12-23: 484
commits on `main`, **zero** touching `src/astro_ai/prompts/`, so the gate
evaluated nothing in a month. In the same window two commits changed `llm.py`
and both changed what the model is told — #2090 put a whole new
"what changed since yesterday" block into every rashifal message, #1447 rewrote
the Hindi register suffix — and neither was evaluated. PR #2108 makes three.

The failure mode is the expensive kind: the gate is green, the owner's
instruction appears satisfied, and the thing it was built to catch walks past
it. Nothing raises.

So these pin the path list itself. `src/astro_ai/prompts/` alone is the defect.
"""
from __future__ import annotations

import pathlib
import subprocess

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WF = ROOT / ".github" / "workflows" / "pr-gates.yml"
JOBS = yaml.safe_load(WF.read_text(encoding="utf-8"))["jobs"]


def _step():
    found = [s for j in JOBS.values() for s in j.get("steps", [])
             if s.get("name") == "Prompts changed?"]
    assert len(found) == 1, f"expected one 'Prompts changed?' step, got {len(found)}"
    return found[0]


STEP = _step()
SOURCES = [l.strip() for l in STEP["env"]["PROMPT_SOURCES"].splitlines() if l.strip()]


def test_the_prompt_files_are_still_watched():
    """Not relaxed. Widening the list must not drop what it already had."""
    assert "src/astro_ai/prompts/" in SOURCES


@pytest.mark.parametrize("builder", [
    "src/astro_ai/llm.py",            # assembles system + user messages
    "src/astro_ai/knowledge_lookup.py",  # renders knowledge blocks into them
])
def test_the_message_builders_are_watched(builder):
    """THE FIX. A change here alters what is sent as surely as editing the .txt."""
    assert builder in SOURCES, (
        f"{builder} renders text into the message the model receives, so a "
        f"change to it must re-run prompteval; today it would not"
    )


def _run(diff_rc: int, tmp_path) -> tuple[str, str]:
    """Drive the REAL step body with a fake `git`, returning (stdout, GITHUB_OUTPUT).

    Lifted from the YAML rather than reimplemented: a copy of the logic here
    would pass forever while the workflow shipped something else.
    """
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "git").write_text(
        "#!/bin/bash\n"
        f'if [ "$1" = diff ] && [ "$2" = --quiet ]; then exit {diff_rc}; fi\n'
        'if [ "$1" = diff ]; then echo "src/astro_ai/llm.py"; exit 0; fi\n'
        "exit 0\n"
    )
    (bin_dir / "git").chmod(0o755)
    out = tmp_path / "gh_out"
    out.write_text("")
    p = subprocess.run(
        ["bash", "-c", STEP["run"]],
        capture_output=True, text=True,
        env={"PATH": f"{bin_dir}:/usr/bin:/bin",
             "PROMPT_SOURCES": STEP["env"]["PROMPT_SOURCES"],
             "GITHUB_OUTPUT": str(out)},
    )
    assert p.returncode == 0, p.stderr
    return p.stdout, out.read_text()


def test_a_changed_builder_sets_changed_true(tmp_path):
    stdout, gh_out = _run(1, tmp_path)
    assert "changed=true" in gh_out, gh_out
    assert "src/astro_ai/llm.py" in stdout, (
        "the step must NAME what changed; a bare true leaves a reader of the "
        "log unable to tell which file triggered a 45-minute eval"
    )


def test_an_untouched_tree_sets_changed_false(tmp_path):
    _stdout, gh_out = _run(0, tmp_path)
    assert "changed=false" in gh_out, gh_out


def test_routes_are_deliberately_not_watched():
    """`routes/rashifal.py` passes blocks through and renders none itself.

    Pinned because the natural next move when this list is edited is to add
    every file that mentions a prompt, and a list that fires on everything is a
    gate nobody can afford to leave on: the eval costs ~45 min and judge calls.
    """
    assert "src/astro_ai/routes/rashifal.py" not in SOURCES
