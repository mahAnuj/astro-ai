"""A sudden drop in visits is seen two days sooner, from figures nothing else may use (2026-12-28)."""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


det, ga = _load("detect_ops_regressions"), _load("fetch_ga4")
NOW = datetime(2026, 12, 28, 22, 0, tzinfo=timezone.utc)
# Sessions a day, 2026-12-11 to 12-24, from measurements/ga4-daily.json. The middle of them is 50.5.
REAL = [59, 43, 55, 49, 71, 54, 39, 52, 44, 45, 42, 65, 46, 58]


def _find(tmp_path, monkeypatch, judged, base=REAL, yesterday=3, today=1, at=NOW, drop=None, raw=None):
    rows = [{"days_ago": 16 - i, "sessions": n} for i, n in enumerate([*base, judged, yesterday, today])]
    for r in rows:
        r["date"] = (NOW.date() - timedelta(days=r["days_ago"])).isoformat()
    doc = {"generated_at": at.strftime("%Y-%m-%dT%H:%M:%SZ"), "rows": [r for r in rows if r["days_ago"] != drop]}
    (tmp_path / "ga4-provisional.json").write_text(raw if raw is not None else json.dumps(doc))
    monkeypatch.setattr(det, "MEASUREMENTS", tmp_path)
    found, unread = det.find(now=NOW)
    return [f for f in found if f["kind"] == "traffic-drop"], [u for u in unread if "provisional" in u]


def test_a_day_under_half_of_usual_is_an_alarm_that_names_the_day(tmp_path, monkeypatch):
    (f,), unread = _find(tmp_path, monkeypatch, judged=25)
    assert f["level"] == "amber" and "Visits on 2026-12-26 fell to 25, against a usual 50.5" == f["title"]
    assert "never score a change from this file" in f["detail"] and not unread


@pytest.mark.parametrize("judged", [26, 31, 101])
def test_an_ordinary_low_day_is_not(judged, tmp_path, monkeypatch):
    assert _find(tmp_path, monkeypatch, judged=judged) == ([], [])


def test_yesterday_and_today_are_never_judged(tmp_path, monkeypatch):
    """GA4 is still filling them: near zero is what they always look like."""
    assert _find(tmp_path, monkeypatch, judged=48, yesterday=0, today=0) == ([], [])


def test_a_site_with_few_visits_raises_nothing(tmp_path, monkeypatch):
    assert _find(tmp_path, monkeypatch, judged=2, base=[10] * 14)[0] == []


@pytest.mark.parametrize("kw", [{"at": NOW - timedelta(hours=40)}, {"drop": 9}, {"drop": 2}, {"raw": "{"}])
def test_an_old_or_broken_file_is_unread_and_not_a_drop(kw, tmp_path, monkeypatch):
    found, unread = _find(tmp_path, monkeypatch, judged=0, **kw)
    assert found == [] and len(unread) == 1


def test_no_file_yet_is_not_a_problem(tmp_path, monkeypatch):
    monkeypatch.setattr(det, "MEASUREMENTS", tmp_path)
    found, unread = det.find(now=NOW)
    assert not [f for f in found if f["kind"] == "traffic-drop"] and not [u for u in unread if "provisional" in u]


# ------------------------------------------------------------- the export

def _export(monkeypatch, capsys, earlier, sent):
    today = datetime.now(timezone.utc).date()

    def post(url, body, bearer):
        sent.append(body)
        return {"rows": [{"dimensionValues": [{"value": (today - timedelta(days=n)).strftime("%Y%m%d")}],
                          "metricValues": [{"value": str(v)}]} for n, v in ((0, 5), (1, 30), (16, 44))]}
    monkeypatch.setattr(ga, "post", post)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(sys, "argv", ["x", "--property", "1", "--provisional", "--earlier", str(earlier)])
    assert ga.main() == 0
    return json.loads(capsys.readouterr().out), today


def test_the_export_runs_to_today_in_one_request_and_says_it_is_provisional(monkeypatch, capsys, tmp_path):
    sent: list = []
    doc, today = _export(monkeypatch, capsys, tmp_path / "none.json", sent)
    assert len(sent) == 1 and sent[0]["dateRanges"][0]["endDate"] == today.isoformat()
    assert doc["provisional"] is True and "never score" in doc["note"]
    assert [r["days_ago"] for r in doc["rows"]] == list(range(16, -1, -1))
    by = {r["days_ago"]: r for r in doc["rows"]}
    assert by[1]["sessions"] == 30 and by[5]["sessions"] == 0, "a day GA4 sent nothing for had no visits"
    assert date.fromisoformat(by[0]["date"]) == today


def test_a_days_first_reading_is_kept_so_its_later_growth_can_be_measured(monkeypatch, capsys, tmp_path):
    yesterday = (datetime.now(timezone.utc).date() - timedelta(days=1)).isoformat()
    old = tmp_path / "old.json"
    old.write_text(json.dumps({"rows": [{"date": yesterday, "sessions": 9, "first_seen": 7}]}))
    doc, _ = _export(monkeypatch, capsys, old, [])
    by = {r["days_ago"]: r for r in doc["rows"]}
    assert (by[1]["sessions"], by[1]["first_seen"]) == (30, 7) and by[0]["first_seen"] == 5


# ------------------------------------------------------------- who may read it

def test_it_is_collected_without_risking_the_run_and_kept_from_the_analyst():
    steps = yaml.safe_load((ROOT / ".github" / "workflows" / "agent-measure.yml").read_text())["jobs"]["measure"]["steps"]
    by = {s.get("name"): s for s in steps}
    pull = by["Pull the numbers"]["run"]
    lines = [x.strip() for x in pull.splitlines()]
    at = next(i for i, x in enumerate(lines) if "--provisional" in x)
    assert lines[at].endswith("> /tmp/ga4-provisional.json \\") and lines[at + 1].startswith("|| {")
    assert "rm -f /tmp/ga4-provisional.json" in pull
    assert "/tmp/ga4-provisional.json" in by["Persist the measurement"]["run"]
    assert not any("ga4-provisional" in str((s.get("with") or {}).get("prompt")) for s in steps)


def test_nothing_but_the_alarm_reads_it():
    """Unfinished days in a score, a trend or a goal would read as a decline."""
    named = {p.relative_to(ROOT).as_posix() for d in ("scripts", "src", ".claude") for p in (ROOT / d).rglob("*")
             if p.suffix in {".py", ".md", ".html"} and "/mutations/" not in p.as_posix() and "worktrees" not in p.as_posix()
             and "ga4-provisional" in p.read_text(encoding="utf-8", errors="replace")}
    assert named == {"scripts/fetch_ga4.py", "scripts/detect_ops_regressions.py"}
