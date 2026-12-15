"""#1861: the server's own per-day count of successful sign-ins, for the analyst's GA4 `login` check.

Each test is a way the export could have lied: a read failure written as zero, a day before the
event existed written as zero, a window longer than the log keeps, or an identity leaking into a
file that is committed to the repo.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "collect_signins", ROOT / "scripts" / "collect_signins.py")
cs = importlib.util.module_from_spec(_spec)
sys.modules["collect_signins"] = cs
_spec.loader.exec_module(cs)

NOW = datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc)


def _ev(day, type_="signin", **extra):
    return {"ts": f"{day}T10:00:00+00:00", "type": type_, "email": "seeker@example.test",
            "data": {}, **extra}


def _doc(evts, days=3):
    return cs.build(evts, NOW, days)


def _row(doc, day):
    return next(r for r in doc["days"] if r["date"] == day)


def test_a_day_with_no_events_at_all_is_null_not_zero():
    doc = _doc([_ev("2026-12-20")])
    assert _row(doc, "2026-12-19")["signins"] is None
    assert _row(doc, "2026-12-20")["signins"] == 1
    assert doc["totals"]["days_unknown"] == 2


def test_a_day_with_other_events_but_no_signin_is_a_real_zero():
    doc = _doc([_ev("2026-12-19", "page_view"), _ev("2026-12-20")])
    assert _row(doc, "2026-12-19")["signins"] == 0


def test_a_day_at_the_event_cap_is_null_because_the_head_was_dropped(monkeypatch):
    monkeypatch.setattr(cs, "_cap", lambda: 3)
    doc = _doc([_ev("2026-12-20", "page_view")] * 3)
    assert _row(doc, "2026-12-20")["signins"] is None


def test_a_day_before_the_event_existed_is_null_even_with_other_events():
    assert cs.SIGNIN_EVENT_FROM == "2026-12-17"
    doc = _doc([_ev("2026-12-16", "page_view"), _ev("2026-12-17", "page_view")], days=5)
    assert _row(doc, "2026-12-16")["signins"] is None
    assert _row(doc, "2026-12-17")["signins"] == 0
    assert doc["instrumented_from"] == doc["totals"]["instrumented_from"] == "2026-12-17"


def test_only_signin_events_are_counted_and_they_sum():
    doc = _doc([_ev("2026-12-20"), _ev("2026-12-20"), _ev("2026-12-20", "form_kundli"),
                _ev("2026-12-19"), _ev("2026-12-19", "error")], days=2)
    assert _row(doc, "2026-12-20")["signins"] == 2
    assert _row(doc, "2026-12-19")["signins"] == 1
    assert doc["totals"]["signins"] == 3


def test_the_output_carries_no_email_name_or_sub(tmp_path):
    out = tmp_path / "s.json"
    evts = [_ev("2026-12-20", email="leak-email@example.test",
                data={"name": "Leaky Name", "sub": "sub-leak-123"})]
    evts[0]["email"] = "leak-email@example.test"
    assert cs.main(["x", "--out", str(out), "--days", "2"], reader=lambda d: evts, now=NOW) == 0
    text = out.read_text()
    for leaked in ("leak-email", "Leaky Name", "sub-leak-123", "example.test"):
        assert leaked not in text, leaked
    assert json.loads(text)["days"][-1]["signins"] == 1


def test_days_outside_the_retention_window_is_a_usage_error(tmp_path):
    for bad in ("0", "31"):
        assert cs.main(["x", "--out", str(tmp_path / "s.json"), "--days", bad],
                       reader=lambda d: [], now=NOW) == 2
    assert not (tmp_path / "s.json").exists()


def test_an_unset_bucket_writes_nothing_and_exits_1(tmp_path, monkeypatch):
    monkeypatch.delenv("BHAGYA_STORAGE_BUCKET", raising=False)
    assert cs.main(["x", "--out", str(tmp_path / "s.json")], now=NOW) == 1
    assert not (tmp_path / "s.json").exists()


def test_a_read_that_raises_or_has_no_known_day_writes_nothing(tmp_path):
    def boom(days):
        raise OSError("gcs down")
    assert cs.main(["x", "--out", str(tmp_path / "a.json")], reader=boom, now=NOW) == 1
    assert cs.main(["x", "--out", str(tmp_path / "b.json")], reader=lambda d: [], now=NOW) == 1
    # every day of the window predates the event: all null, so no file
    early = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)
    assert cs.main(["x", "--out", str(tmp_path / "c.json")],
                   reader=lambda d: [_ev("2026-12-10", "page_view")], now=early) == 1
    assert not any((tmp_path / n).exists() for n in ("a.json", "b.json", "c.json"))


def test_the_window_is_the_requested_utc_days_ending_today_and_says_its_limits(tmp_path):
    out = tmp_path / "s.json"
    asked = []

    def reader(days):
        asked.append(days)
        return [_ev("2026-12-20")]

    assert cs.main(["x", "--out", str(out), "--days", "5"], reader=reader, now=NOW) == 0
    doc = json.loads(out.read_text())
    assert asked == [5]
    assert doc["window"] == {"from": "2026-12-16", "to": "2026-12-20"} and len(doc["days"]) == 5
    assert doc["today_partial"] is True and doc["retention_days"] == 30
    s = doc["semantics"]
    assert "30 days" in s and "instrumented_from" in s and "NOT unique users" in s
    assert "null" in s and "login" in s
