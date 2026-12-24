"""The deploy gate must not wait for a commit production will never report (#341), and the weekly
run reads the Hindi pages (#423). The real wait step runs against a stub `gh` and `curl`."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
STEPS = yaml.safe_load((ROOT / ".github/workflows/verify-production.yml").read_text())["jobs"]["verify"]["steps"]
ME, OLD, NEW = "a" * 40, "b" * 40, "c" * 40
M = {"filename": "measurements/latest.md"}


def _step(name: str) -> dict:
    return next(s for s in STEPS if s.get("name") == name)


def wait(tmp_path: Path, serving: str, compare: dict | None):
    """Run the wait step with /health always reporting `serving`. `compare=None`: gh fails, with
    the error body on stdout, as `gh api` does."""
    b = tmp_path / "bin"
    b.mkdir()
    (b / "curl").write_text(
        '#!/bin/bash\necho x >> "$POLLS"\n'
        f'echo \'{{"revision": "rev-1", "build_sha": "{serving}"}}\' > "$HEALTH"\nprintf 200\n')
    (b / "gh").write_text(
        '#!/bin/bash\na="$*"; echo "${a%%--jq*}" >> "$CALLS"\n' + ("echo '{\"message\":\"Bad gateway\"}'; exit 1\n" if compare is None else
        'while [ $# -gt 0 ]; do if [ "$1" = --jq ]; then f="$2"; fi; shift; done\n'
        'printf "%s" "$COMPARE" | jq -r "$f"\n'))
    (b / "sleep").write_text("#!/bin/bash\n")
    for f in b.iterdir():
        f.chmod(0o755)
    env_file = tmp_path / "env"
    env_file.write_text("")
    (tmp_path / "calls").write_text("")
    r = subprocess.run(
        ["bash", "-e", "-c", _step("Wait for the deploy")["run"].replace("/tmp/health.json", str(tmp_path / "health"))],
        capture_output=True, text=True,
        env={"PATH": f"{b}:{os.environ['PATH']}", "SITE": "https://x", "GITHUB_SHA": ME, "GH_REPO": "o/r",
             "GITHUB_ENV": str(env_file), "HEALTH": str(tmp_path / "health"), "POLLS": str(tmp_path / "polls"),
             "CALLS": str(tmp_path / "calls"), "COMPARE": json.dumps(compare)})
    env = dict(l.split("=", 1) for l in env_file.read_text().splitlines())
    return r, env, (tmp_path / "calls").read_text().splitlines()


def test_the_exact_commit_still_passes_and_asks_github_nothing(tmp_path):
    r, env, calls = wait(tmp_path, ME, None)
    assert r.returncode == 0 and env["DEPLOY_GATE"] == "exact" and calls == []


def test_a_later_deploy_that_contains_this_commit_is_live_proof(tmp_path):
    """Run 42868967144: two merges 27s apart; the first was red after 48 tries with its code live."""
    r, env, calls = wait(tmp_path, NEW, {"status": "behind", "files": []})
    assert r.returncode == 0, r.stdout
    assert env["DEPLOY_GATE"] == "contains" and env["DEPLOY_SHA"] == NEW
    assert f"compare/{NEW}...{ME}" in calls[0]


def test_a_measurements_only_commit_does_not_wait_for_a_build_that_never_comes(tmp_path):
    """Run 38333011428: HEAD was a measurement, which the trigger ignores."""
    r, env, _ = wait(tmp_path, OLD, {"status": "ahead", "files": [M, M]})
    assert r.returncode == 0 and env["DEPLOY_GATE"] == "same-app" and env["DEPLOY_SHA"] == OLD


@pytest.mark.parametrize("compare", [
    {"status": "ahead", "files": [M, {"filename": "src/astro_ai/main.py"}]},
    {"status": "ahead", "files": [{"filename": "scripts/x.py"}]},          # Cloud Build does build this
    {"status": "ahead", "files": [{**M, "previous_filename": "src/astro_ai/x.json"}]},
    {"status": "ahead", "files": [M] * 300},                               # the API's cap: may be cut short
    {"status": "ahead", "files": []},
    {"status": "diverged", "files": [M]},
])
def test_anything_else_keeps_waiting_and_fails_closed(tmp_path, compare):
    r, env, calls = wait(tmp_path, OLD, compare)
    assert r.returncode == 1 and env["DEPLOY_GATE"] == "timeout"
    assert "::error::" in r.stdout and len(calls) == 1, "one question per serving commit"


def test_an_unreadable_comparison_is_never_a_pass(tmp_path):
    r, env, calls = wait(tmp_path, NEW, None)
    assert r.returncode == 1 and env["DEPLOY_GATE"] == "timeout" and len(calls) == 48


def test_the_verdict_names_a_commit_that_is_serving(tmp_path):
    """close-on-evidence refuses a commit /health does not contain, so a measurements-only HEAD
    would verify the merge below it and close nothing."""
    run = _step("Hand the verdict to close-on-evidence")["run"]
    b = tmp_path / "bin"
    b.mkdir()
    (b / "gh").write_text('#!/bin/bash\necho "$*"\n')
    (b / "gh").chmod(0o755)
    for gate, want in (("same-app", OLD), ("contains", ME), ("exact", ME)):
        r = subprocess.run(["bash", "-e", "-c", run], capture_output=True, text=True,
                           env={"PATH": f"{b}:{os.environ['PATH']}", "GH_REPO": "o/r", "GITHUB_SHA": ME,
                                "DEPLOY_GATE": gate, "DEPLOY_SHA": OLD})
        assert f"sha={want}" in r.stdout, gate


def test_the_hindi_pages_are_read_weekly_and_never_on_a_merge():
    s = _step("#124 the Hindi pages render Hindi (weekly)")
    assert "scripts/verify_hindi_surface.py --url" in s["run"] and "continue-on-error" not in s
    assert s["if"] == "github.event_name == 'schedule'", "a wording slip must not block closing"
    checkout = next(x for x in STEPS if x.get("uses", "").startswith("actions/checkout"))
    assert checkout["if"] == s["if"] and STEPS.index(checkout) < STEPS.index(s)


def test_the_hindi_gate_runs_with_the_project_installed():
    """QA FAIL on #2148: the step ran bare `python3` under a comment saying "stdlib only". The
    script imports astro_ai, which imports openai, so every Monday run would have died there."""
    s = _step("#124 the Hindi pages render Hindi (weekly)")
    assert s["run"].startswith("uv run python scripts/")
    before = STEPS[:STEPS.index(s)]
    checkout = next(i for i, x in enumerate(before) if x.get("uses", "").startswith("actions/checkout"))
    uv = next(i for i, x in enumerate(before) if x.get("uses", "").startswith("astral-sh/setup-uv"))
    sync = next(i for i, x in enumerate(before) if x.get("run", "").strip() == "uv sync")
    assert checkout < uv < sync and all(before[i]["if"] == s["if"] for i in (uv, sync))
    # Why: the bare interpreter this step used to call cannot import what the gate needs.
    p = subprocess.run(["python3", "-I", "-S", "-c", "import astro_ai.llm"], capture_output=True, text=True)
    assert "ModuleNotFoundError" in p.stderr


def test_every_verify_gate_runs_in_some_workflow():
    """#423: two gates were excluded from pr-gates for a move that was never made."""
    from test_pre_qa_check import _pr_gates_list
    live = (ROOT / ".github/workflows/verify-production.yml").read_text()
    for gate in _pr_gates_list("NEEDS_LIVE_LLM"):
        assert f"python scripts/{gate}.py --url" in live, f"{gate} is excluded from pr-gates and runs nowhere"


# --- the English gate, now in pr-gates ---------------------------------------

def _diff(was: dict, now: dict) -> list[str]:
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import verify_english_surface as ves
    return ves._compare({"/x": was}, {"/x": now})


BUSY, NOKEY = "High demand right now — Shubh Bhagya", "API key not configured — Shubh Bhagya"


def test_the_two_no_reading_titles_are_one_surface_only_on_a_503():
    assert _diff({"status": 503, "title": BUSY}, {"status": 503, "title": NOKEY}) == []
    assert _diff({"status": 200, "title": BUSY}, {"status": 200, "title": NOKEY})
    assert _diff({"status": 503, "title": BUSY}, {"status": 503, "title": "Aries — Shubh Bhagya"})
    assert _diff({"status": 503, "title": BUSY}, {"status": 200, "title": NOKEY})
    assert _diff({"status": 503, "title": BUSY, "canonical": "a"}, {"status": 503, "title": NOKEY, "canonical": "b"})
