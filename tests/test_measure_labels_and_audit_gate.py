"""agent-measure, agent-discover and agent-design: what the agents are told, and when the /ask
audit's sandbox is installed (#291, #733, #1895, #2099, #2121, 2026-12-24)."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / ".github" / "workflows"
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_ga4  # noqa: E402
import verify_issue_evidence  # noqa: E402


def _steps(wf: str, job: str) -> list[dict]:
    return yaml.safe_load((WF / wf).read_text())["jobs"][job]["steps"]


def _named(name: str) -> dict:
    return next(s for s in _steps("agent-measure.yml", "measure") if s.get("name") == name)


def test_no_page_keyed_export_is_called_queries_and_no_row_count_landing_pages():
    """#291: gsc-band and gsc-all are one row per PAGE; ga4.json is landing x channel, 229 rows
    for 157 landings on 2026-12-24, and the summary printed the 229 as landing pages."""
    for wf in ("agent-measure.yml", "agent-discover.yml"):
        assert not re.findall(r"queries|landing pages", (WF / wf).read_text()), wf


def test_the_run_summary_counts_landings_not_rows(tmp_path):
    line = next(l for l in _named("Pull the numbers")["run"].splitlines() if "- landings" in l)
    f = tmp_path / "ga4.json"
    f.write_text(json.dumps({"landing_count": 2, "rows": [1, 2, 3]}))
    out = subprocess.run(["bash", "-c", line.replace("/tmp/ga4.json", str(f))], capture_output=True, text=True)
    assert out.stdout.strip().endswith(": 2"), out


def test_the_server_sign_ins_are_collected_where_the_commit_job_finds_them():
    """#1895: the log keeps 30 days, so every day nothing runs the collector is lost."""
    step = _named("Count server-side sign-ins")
    assert "scripts/collect_signins.py --out /tmp/measure/signins.json" in step["run"]
    assert step["continue-on-error"] is True and "|| echo" in step["run"], "a failed read must not cost the analyst's run"
    assert step["env"] == _named("Count fresh kundli submissions")["env"]
    names = [s.get("name") for s in _steps("agent-measure.yml", "measure")]
    assert names.index("Count server-side sign-ins") < names.index("Remove the bucket credentials before the audit agent runs")


@pytest.mark.parametrize("flags,want", [
    (["--cohorts"], ["2026-11-24", "2026-12-21"]),
    (["--cohorts", "--previous"], ["2026-10-27", "2026-11-23"]),
])
def test_previous_reads_the_28_days_before(monkeypatch, capsys, flags, want):
    """#2099: the two windows must touch and not overlap, or the change in points means nothing."""
    asked = []
    monkeypatch.setattr(fetch_ga4, "window", lambda d: ("2026-11-24", "2026-12-21"))
    monkeypatch.setattr(fetch_ga4, "token", lambda: "t")
    monkeypatch.setattr(fetch_ga4, "post", lambda url, body, b: asked.append(body["dateRanges"][0]) or {"rows": []})
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "1", *flags])
    assert fetch_ga4.main() == 0
    assert json.loads(capsys.readouterr().out)["window"] == want
    assert asked == [{"startDate": want[0], "endDate": want[1]}] * 2


def test_previous_is_refused_without_cohorts(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "1", "--previous"])
    with pytest.raises(SystemExit, match="--previous applies to --cohorts only"):
        fetch_ga4.main()


INSTALL = "Install the subprocess isolation the audit's scrub needs"
SKIPPED = "Say when the audit has no sandbox to run in"


def _runs(name: str, *, due: str, scrub: str, creds: str = "success") -> bool:
    """Evaluate the step's `if` for one state. Only the operators these conditions use."""
    expr = _named(name)["if"]
    for k, v in {"steps.ask_creds_gone.outcome": creds, "steps.ask_due.outputs.due": due,
                 "steps.ask_sample.outcome": "success", "steps.ask_sample.outputs.n": "9",
                 "env.CLAUDE_CODE_SUBPROCESS_ENV_SCRUB": scrub}.items():
        expr = expr.replace(k, repr(v))
    expr = expr.replace("!cancelled()", "True").replace("&&", "and")
    assert not re.search(r"steps\.|env\.|\|\|", expr), expr
    return bool(eval(expr))  # noqa: S307 -- our own workflow text, constants only


def test_the_sandbox_is_installed_only_on_the_run_that_audits():
    """#2121: an apt install every day, for an audit that is weekly. (The issue says about 8 a day;
    the other runs that day skip this job.)"""
    assert _runs(INSTALL, due="true", scrub="")
    assert not _runs(INSTALL, due="false", scrub="")


def test_no_sandbox_means_no_audit_and_a_warning():
    """Forced on with no bubblewrap, the scrub stops the audit's Bash and it grades nothing."""
    assert _runs("Audit the /ask answers", due="true", scrub="1") and not _runs(SKIPPED, due="true", scrub="1")
    assert not _runs("Audit the /ask answers", due="true", scrub="") and _runs(SKIPPED, due="true", scrub="")
    assert not _runs(SKIPPED, due="false", scrub="")
    assert _named("Audit the /ask answers")["env"]["CLAUDE_CODE_SUBPROCESS_ENV_SCRUB"] == "1"


def _scrub(tmp_path, *, bwrap_ok: bool, **env) -> subprocess.CompletedProcess:
    b = tmp_path / "bin"
    b.mkdir()
    for name, body in {"sudo": 'echo "$@" >> "$CALLS"', "socat": ":", "sleep": ":", "apt-get": ":",
                       "bwrap": "exit 0" if bwrap_ok else "exit 1"}.items():
        (b / name).write_text(f"#!/bin/bash\n{body}\n")
        (b / name).chmod(0o755)
    return subprocess.run(["bash", str(ROOT / "scripts" / "enable_subprocess_scrub.sh")], capture_output=True, text=True,
                          env={"PATH": f"{b}:/usr/bin:/bin", "CALLS": str(tmp_path / "calls"), **env})


def test_the_install_is_bounded_and_a_local_run_does_not_fail(tmp_path):
    r = _scrub(tmp_path, bwrap_ok=True)
    assert r.returncode == 0, r.stderr
    apt = [c for c in (tmp_path / "calls").read_text().splitlines() if "apt-get" in c]
    assert len(apt) == 2 and all(re.match(r"timeout -k \d+ \d+ apt-get -o DPkg::Lock::Timeout=\d+ ", c) for c in apt), apt


def test_a_dead_sandbox_exports_nothing(tmp_path):
    envf = tmp_path / "env"
    envf.touch()
    r = _scrub(tmp_path, bwrap_ok=False, GITHUB_ENV=str(envf))
    assert r.returncode == 0 and envf.read_text() == "" and "::warning::" in r.stdout


def test_the_design_team_is_asked_for_every_field_the_gate_checks():
    """#733: 0 of 11 design issues passed the gate, so no cycle would take one."""
    prompt = next(s["with"]["prompt"] for s in _steps("agent-design.yml", "design")
                  if "claude-code-action" in str(s.get("uses", "")))
    block = prompt[prompt.index("## Evidence Block"):]
    for f in ("ga4 or gsc", "competing", "corpus", "tokens", "repro", "thesis", "metric"):
        assert re.search(rf"^\s+{f} ", block, re.M), f
    assert "python3 scripts/verify_issue_evidence.py <issue number>" in block
    # The spelling it asks for is one the gate reads.
    assert verify_issue_evidence.field("- **corpus:** n/a", "corpus") == "n/a" and "`- **name:** value`" in block
