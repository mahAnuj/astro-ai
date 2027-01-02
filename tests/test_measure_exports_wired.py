"""The five exports the scripts had and CI never ran (#1437, #1448, #1534, #953, #1364), and
/prioritise doing its own work instead of a background sub-agent (2026-12-08)."""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / ".github" / "workflows"
EXPORTS = {  # flag in the run line -> file the analyst reads
    "fetch_gsc.py --days 28 --by query-page": "gsc-query-page.json",
    "fetch_gsc.py --days 28 --page-daily": "gsc-page-daily.json",
    "fetch_ga4.py --days 28 --page-locations": "ga4-page-locations.json",
    "fetch_ga4.py --days 28 --journeys": "ga4-journeys.json",
    "fetch_ga4.py --days 28 --cohorts": "ga4-cohorts.json",
    "fetch_ga4.py --days 28 --cohorts --previous": "ga4-cohorts-prev.json",  # #2099
    "fetch_ga4.py --days 28 --leaving": "ga4-leaving.json",  # 2026-12-28
    "fetch_ga4.py --days 28 --funnels": "ga4-funnels.json",  # 2026-12-29
}


def _measure():
    return {s.get("name"): s for s in yaml.safe_load((WF / "agent-measure.yml").read_text())["jobs"]["measure"]["steps"]}


def test_each_export_runs_non_fatally_and_reaches_the_analyst_and_the_commit():
    steps = _measure()
    pull = steps["Pull the numbers"]["run"]
    allsteps = yaml.safe_load((WF / "agent-measure.yml").read_text())["jobs"]["measure"]["steps"]
    prompt = next(s["with"]["prompt"] for s in allsteps
                  if "claude-code-action" in str(s.get("uses", "")) and "Act as the `analyst` agent" in s["with"].get("prompt", ""))
    persist = steps["Persist the measurement"]["run"]
    for cmd, f in EXPORTS.items():
        line = next(l for l in pull.splitlines() if cmd in l)
        assert f"> /tmp/{f}" in line and line.rstrip().endswith("\\"), cmd
        assert f"rm -f /tmp/{f}" in pull, f"{f}: a failed export must leave no partial file"
        assert f"/tmp/{f}" in prompt, f"{f}: the analyst is never told it exists"
        assert f"/tmp/{f}" in persist, f"{f}: never reaches measurements/"


def test_every_wired_flag_exists_in_its_script():
    for cmd in EXPORTS:
        script, flag = cmd.split(" --days 28 ")
        assert flag.split()[-1] in (ROOT / "scripts" / script).read_text(), cmd


def test_fetch_ga4_docstring_does_not_claim_a_wired_export_is_unwired():
    """#1761: three docstrings said --journeys, --cohorts and --page-locations were not in CI
    after agent-measure.yml ran all three, sending the next reader to redo the wiring."""
    text = (ROOT / "scripts" / "fetch_ga4.py").read_text()
    for cmd in EXPORTS:
        script, flag = cmd.split(" --days 28 ")
        if script == "fetch_ga4.py":
            assert "NOT WIRED INTO CI" not in text, f"the docstring says {flag} is not wired but agent-measure.yml calls it"


def test_prioritise_does_its_own_work_and_cannot_background_a_sub_agent():
    """15, 22, 29 Nov and 6 Dec: 'the project-manager agent is running in the background ...
    no results yet', 2 turns, no report, and delivered issues stayed open for a week."""
    doc = yaml.safe_load((WF / "agent-prioritise.yml").read_text())
    rank = next(s for j in doc["jobs"].values() for s in j.get("steps", [])
                if "/prioritise" in str((s.get("with") or {}).get("prompt", "")))
    prompt = rank["with"]["prompt"]
    assert "`run_in_background: false`" in prompt and "Never end your turn while a" in prompt


def test_the_prompts_diff_lists_both_sides_of_a_rename():
    """#1518: the last rename-blind diff in a workflow (pr-gates.yml's prompts check).

    Asserts on `--no-renames`, which is what #1518 is about, and NOT on the
    paths that follow it. It used to pin the whole command including
    `-- src/astro_ai/prompts/`, so widening that check to the message builders
    (2026-12-23) failed this test for a reason that has nothing to do with
    renames. A test that breaks when something it does not test changes is
    reporting the wrong thing.
    """
    text = (WF / "pr-gates.yml").read_text()
    assert "git diff --name-only --no-renames origin/main...HEAD" in text, (
        "the prompts diff follows renames again; #1518 is the last one that did"
    )


def _woke_snippet() -> str:
    run = next(s["run"] for s in yaml.safe_load((WF / "agent-merge.yml").read_text())["jobs"]["merge"]["steps"]
               if "chief woken at" in s.get("run", ""))
    i = run.index("woke=$(")
    return run[i:run.index("case \"$woke\" in", i)]


def test_the_chief_woken_marker_is_counted_across_every_page(tmp_path):
    """#1288: one page of 100 comments hid the marker, so chief was woken again each run."""
    import os
    import subprocess
    snippet = _woke_snippet()
    assert "--paginate" in snippet
    for gh_body, want in (('printf "11\\n"; printf "12\\n"', "2"), ("exit 0", "0"), ("exit 1", "unreadable")):
        gh = tmp_path / "gh"
        gh.write_text(f"#!/bin/bash\n{gh_body}\n")
        gh.chmod(0o755)
        r = subprocess.run(["bash", "-e", "-c", snippet + '\necho "$woke"'], capture_output=True, text=True,
                           env={**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}",
                                "GH_REPO": "o/r", "PR_NUMBER": "1", "PR_SHA": "abc"})
        assert r.stdout.strip().splitlines()[-1] == want, (gh_body, r.stdout, r.stderr)
