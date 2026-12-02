"""#1115 -- `scripts/fetch_ga4.py --trend`: the GA4 previous-window export the analyst
asked for in four reports running. Hermetic: `post`, `token` and `window` are patched,
nothing touches the network.

Each test is a way this export could ship wrong: a previous window that is not the same
length (every channel then looks like it collapsed), a channel that appears or vanishes
dropped by an inner join, a percentage change from zero printed as 0 or infinity, an empty
window crashing on a missing `rows` key, or users summed across channels."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
_spec = importlib.util.spec_from_file_location("fetch_ga4", ROOT / "scripts" / "fetch_ga4.py")
ga = importlib.util.module_from_spec(_spec)
sys.modules["fetch_ga4"] = ga
_spec.loader.exec_module(ga)

CUR = ("2026-10-17", "2026-11-13")
PREV = ("2026-09-19", "2026-10-16")


def _mv(sessions, users=None, new=None, engaged=None, secs=None):
    vals = [sessions, sessions if users is None else users, 0 if new is None else new,
            0 if engaged is None else engaged, 0 if secs is None else secs]
    return [{"value": str(v)} for v in vals]


def _total(*a, **k):
    return {"rows": [{"metricValues": _mv(*a, **k)}]}


def _channels(rows, row_count=None):
    return {"rows": [{"dimensionValues": [{"value": ch}], "metricValues": _mv(*mv)}
                     for ch, mv in rows],
            "rowCount": len(rows) if row_count is None else row_count}


class Fake:
    """Answers by the request's dateRange and whether it has a dimension; records bodies.

    The newVsReturning request is routed first, by start date, through `cur_ret` /
    `pre_ret` (an answer, or an ApiError to raise: it is a SystemExit, not an Exception).
    """

    def __init__(self, cur_total, cur_ch, pre_total, pre_ch, cur_ret=None, pre_ret=None):
        self.answers = {(CUR[0], False): cur_total, (CUR[0], True): cur_ch,
                        (PREV[0], False): pre_total, (PREV[0], True): pre_ch}
        self.ret = {CUR[0]: {"rows": []} if cur_ret is None else cur_ret,
                    PREV[0]: {"rows": []} if pre_ret is None else pre_ret}
        self.bodies = []

    def __call__(self, url, body, bearer):
        self.bodies.append(body)
        start = body["dateRanges"][0]["startDate"]
        if "newVsReturning" in [d["name"] for d in body.get("dimensions", [])]:
            ans = self.ret[start]
            if isinstance(ans, BaseException):
                raise ans
            return ans
        return self.answers[(start, "dimensions" in body)]


def run(monkeypatch, capsys, fake, *flags):
    monkeypatch.setattr(ga, "post", fake)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(ga, "window", lambda days: CUR)
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "123", *flags])
    rc = ga.main()
    return rc, json.loads(capsys.readouterr().out)


def _by(out):
    return {r["channel"]: r for r in out["by_channel"]}


def test_previous_window_is_the_same_length_ending_the_day_before():
    # The pair #1115 quotes: 28 days, then the 28 before them.
    assert ga.previous_window(*CUR) == PREV
    assert ga.previous_window("2026-11-07", "2026-11-13") == ("2026-10-31", "2026-11-06")
    assert ga.previous_window("2026-03-01", "2026-03-01") == ("2026-02-28", "2026-02-28")


def test_four_requests_two_per_window_none_by_date(monkeypatch, capsys):
    # The four totals / by-channel requests (#1115); the two returning requests that
    # follow them (#1641) are pinned in test_six_requests_... below.
    fake = Fake(_total(100), _channels([("Organic Search", (100,))]),
                _total(50), _channels([("Organic Search", (50,))]))
    rc, out = run(monkeypatch, capsys, fake, "--trend")
    assert rc == 0
    four = fake.bodies[:4]
    ranges = [(b["dateRanges"][0]["startDate"], b["dateRanges"][0]["endDate"]) for b in four]
    assert sorted(ranges) == sorted([CUR, CUR, PREV, PREV])
    assert all(len(b["dateRanges"]) == 1 for b in four)
    for b in four:
        assert [m["name"] for m in b["metrics"]] == [
            "sessions", "activeUsers", "newUsers", "engagedSessions",
            "userEngagementDuration"]
        assert "date" not in [d["name"] for d in b.get("dimensions", [])]
    dims = [b["dimensions"] for b in four if "dimensions" in b]
    assert dims == [[{"name": "sessionDefaultChannelGroup"}]] * 2
    assert all(b["limit"] == ga.LIMIT for b in four if "dimensions" in b)
    assert out["mode"] == "trend" and out["property"] == "123"
    assert out["window"] == list(CUR) and out["window_prev"] == list(PREV)


def test_six_requests_four_totals_and_channels_then_two_returning(monkeypatch, capsys):
    fake = Fake(_total(100), _channels([("Organic Search", (100,))]),
                _total(50), _channels([("Organic Search", (50,))]))
    rc, _ = run(monkeypatch, capsys, fake, "--trend")
    assert rc == 0
    assert len(fake.bodies) == 6
    # #1641: the first request body is the original current-window totals body, unchanged.
    assert fake.bodies[0] == {
        "dateRanges": [{"startDate": CUR[0], "endDate": CUR[1]}],
        "metrics": [{"name": m} for m in ga.TREND_METRICS]}
    ranges = [(b["dateRanges"][0]["startDate"], b["dateRanges"][0]["endDate"])
              for b in fake.bodies]
    assert sorted(ranges) == sorted([CUR, CUR, CUR, PREV, PREV, PREV])
    # The returning requests come AFTER the four, current window first.
    assert ranges[4:] == [CUR, PREV]
    assert all("newVsReturning" in [d["name"] for d in b["dimensions"]]
               for b in fake.bodies[4:])


def test_totals_carry_every_metric_and_delta_pct_arithmetic(monkeypatch, capsys):
    fake = Fake(_total(150, 90, 60, 75, 3000), _channels([("Direct", (150,))]),
                _total(100, 80, 0, 40, 1000), _channels([("Direct", (100,))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    t = out["totals"]
    assert t["current"] == {"sessions": 150, "active_users": 90, "new_users": 60,
                            "engaged_sessions": 75, "engagement_seconds": 3000}
    assert t["previous"]["sessions"] == 100
    assert t["delta"]["sessions"] == 50 and t["delta_pct"]["sessions"] == 50.0
    assert t["delta"]["active_users"] == 10 and t["delta_pct"]["active_users"] == 12.5
    assert t["delta_pct"]["engagement_seconds"] == 200.0
    assert t["delta"]["new_users"] == 60
    assert t["delta_pct"]["new_users"] is None        # previous 0: None, not 0 / inf
    assert all(isinstance(v, int) for v in t["current"].values())


def test_a_channel_only_now_is_new_with_no_percentage(monkeypatch, capsys):
    fake = Fake(_total(130), _channels([("Organic Search", (100,)), ("Referral", (30,))]),
                _total(100), _channels([("Organic Search", (100,))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    r = _by(out)["Referral"]
    assert r["is_new"] is True and r["is_gone"] is False
    assert r["previous"]["sessions"] == 0 and r["current"]["sessions"] == 30
    assert r["delta"]["sessions"] == 30
    assert r["delta_pct"]["sessions"] is None
    assert _by(out)["Organic Search"]["is_new"] is False


def test_a_channel_only_before_is_gone_not_dropped(monkeypatch, capsys):
    fake = Fake(_total(100), _channels([("Organic Search", (100,))]),
                _total(140), _channels([("Organic Search", (100,)), ("Paid Search", (40,))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    r = _by(out)["Paid Search"]
    assert r["is_gone"] is True and r["is_new"] is False
    assert r["current"]["sessions"] == 0 and r["previous"]["sessions"] == 40
    assert r["delta"]["sessions"] == -40
    assert r["delta_pct"]["sessions"] == -100.0


def test_channels_are_sorted_by_the_size_of_the_movement_not_its_sign(monkeypatch, capsys):
    fake = Fake(_total(190),
                _channels([("Organic Search", (140,)), ("Direct", (30,)), ("Social", (20,))]),
                _total(180),
                _channels([("Organic Search", (100,)), ("Direct", (60,)), ("Social", (20,))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    assert [r["channel"] for r in out["by_channel"]] == ["Organic Search", "Direct", "Social"]
    assert [r["delta"]["sessions"] for r in out["by_channel"]] == [40, -30, 0]


def test_an_empty_previous_window_is_zeros_and_says_so(monkeypatch, capsys):
    # GA4 sends no `rows` key at all for a window with no data.
    fake = Fake(_total(80), _channels([("Direct", (80,))]), {}, {})
    rc, out = run(monkeypatch, capsys, fake, "--trend")
    assert rc == 0
    assert out["totals"]["previous"] == dict.fromkeys(ga.TREND_KEYS, 0)
    assert out["totals"]["delta_pct"]["sessions"] is None
    assert "previous window empty: property may not have been collecting" \
        in out["coverage_note"]
    assert _by(out)["Direct"]["is_new"] is True
    assert out["channels_prev"] == 0


def test_empty_current_window_is_also_zeros_not_a_crash(monkeypatch, capsys):
    fake = Fake({}, {}, _total(40), _channels([("Direct", (40,))]))
    rc, out = run(monkeypatch, capsys, fake, "--trend")
    assert out["totals"]["current"]["sessions"] == 0
    assert out["totals"]["delta_pct"]["sessions"] == -100.0
    assert _by(out)["Direct"]["is_gone"] is True
    assert "previous window empty" not in out["coverage_note"]


def test_the_note_says_users_do_not_add_up_across_channels(monkeypatch, capsys):
    fake = Fake(_total(100, 60), _channels([("Direct", (50, 40)), ("Organic Search", (50, 40))]),
                _total(100, 60), _channels([("Direct", (100, 60))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    assert "do NOT sum to the site total" in out["coverage_note"]
    assert "must not be added up" in out["coverage_note"]


def test_coverage_share_and_truncation_are_reported(monkeypatch, capsys):
    fake = Fake(_total(200), _channels([("Direct", (150,))], row_count=9),
                _total(100), _channels([("Direct", (100,))]))
    _, out = run(monkeypatch, capsys, fake, "--trend")
    note = out["coverage_note"]
    assert "current window: channel rows account for 75% of the site's 200 sessions" in note
    assert "current window TRUNCATED: 1 of 9 channel rows returned" in note
    assert "previous window" not in note              # 100% covered, not truncated


@pytest.mark.parametrize("other", ["--daily", "--events", "--anomalies"])
def test_trend_with_another_report_is_refused_before_any_request(monkeypatch, capsys, other):
    fake = Fake({}, {}, {}, {})
    with pytest.raises(SystemExit) as e:
        run(monkeypatch, capsys, fake, "--trend", other)
    assert "--trend" in str(e.value) and other in str(e.value)
    assert fake.bodies == []


def test_trend_off_leaves_the_default_report_untouched(monkeypatch, capsys):
    calls = []

    def fake(url, body, bearer):
        calls.append(body)
        return {"rows": []}

    _, out = run(monkeypatch, capsys, fake)
    assert "mode" not in out and len(calls) == 2


# --- #1641: returning user-days for both windows ---------------------------------------


def _rrow(date, kind, n):
    return {"dimensionValues": [{"value": date.replace("-", "")}, {"value": kind}],
            "metricValues": [{"value": str(n)}]}


# 2 days: returning 20 + 10 = 30, new 60 + 30, (not set) 10 -> 130 active user-days.
CUR_RET = {"rows": [_rrow("2026-10-17", "returning", 20), _rrow("2026-10-17", "new", 60),
                    _rrow("2026-10-18", "returning", 10), _rrow("2026-10-18", "new", 30),
                    _rrow("2026-10-18", "(not set)", 10)]}
# returning 10, new 90 -> 100 active user-days.
PRE_RET = {"rows": [_rrow("2026-09-19", "returning", 10), _rrow("2026-09-19", "new", 90)]}


def _fake(cur_ret=CUR_RET, pre_ret=PRE_RET):
    return Fake(_total(100, 90), _channels([("Direct", (100, 90))]),
                _total(50, 40), _channels([("Direct", (50, 40))]), cur_ret, pre_ret)


def test_returning_is_reported_for_both_windows_in_user_days(monkeypatch, capsys):
    _, out = run(monkeypatch, capsys, _fake(), "--trend")
    r = out["returning"]
    # (not set) is in the denominator only, as --daily's total of every active user.
    assert r["current"] == {"status": "ok", "user_days": 30, "active_user_days": 130,
                            "share_pct": 23.1}
    assert r["previous"] == {"status": "ok", "user_days": 10, "active_user_days": 100,
                             "share_pct": 10.0}
    assert r["share_delta_pp"] == 13.1
    assert "User-days, not unique people" in r["note"] and "(not set)" in r["note"]
    # Not folded into the totals the channel table is built from.
    assert "returning" not in out["totals"]["current"]


def test_returning_bodies_are_date_by_newvsreturning_one_per_window(monkeypatch, capsys):
    fake = _fake()
    run(monkeypatch, capsys, fake, "--trend")
    rets = [b for b in fake.bodies
            if "newVsReturning" in [d["name"] for d in b.get("dimensions", [])]]
    assert len(rets) == 2
    for b, win in zip(rets, (CUR, PREV)):
        assert b == {"dateRanges": [{"startDate": win[0], "endDate": win[1]}],
                     "dimensions": [{"name": "date"}, {"name": "newVsReturning"}],
                     "metrics": [{"name": "activeUsers"}], "limit": 1200}


def _totals_and_channels(out):
    return out["totals"], out["by_channel"], out["coverage_note"]


def test_a_failing_previous_returning_request_nulls_only_the_previous_window(
        monkeypatch, capsys):
    _, ok = run(monkeypatch, capsys, _fake(), "--trend")
    _, out = run(monkeypatch, capsys, _fake(pre_ret=ga.ApiError("forbidden", 403)), "--trend")
    r = out["returning"]
    assert r["previous"] == {"status": "unavailable (HTTP 403)", "user_days": None,
                             "active_user_days": None, "share_pct": None}
    assert r["current"] == ok["returning"]["current"]
    assert r["share_delta_pp"] is None
    assert _totals_and_channels(out) == _totals_and_channels(ok)


def test_a_failing_current_returning_request_nulls_only_the_current_window(
        monkeypatch, capsys):
    _, ok = run(monkeypatch, capsys, _fake(), "--trend")
    _, out = run(monkeypatch, capsys, _fake(cur_ret=ga.ApiError("forbidden", 403)), "--trend")
    r = out["returning"]
    assert r["current"] == {"status": "unavailable (HTTP 403)", "user_days": None,
                            "active_user_days": None, "share_pct": None}
    assert r["previous"] == ok["returning"]["previous"]
    assert r["share_delta_pp"] is None
    assert _totals_and_channels(out) == _totals_and_channels(ok)


def test_empty_returning_rows_are_zero_user_days_with_a_null_share(monkeypatch, capsys):
    _, out = run(monkeypatch, capsys, Fake(_total(1), _channels([]), _total(1), _channels([])),
                 "--trend")
    for w in ("current", "previous"):
        assert out["returning"][w] == {"status": "ok", "user_days": 0,
                                       "active_user_days": 0, "share_pct": None}
    assert out["returning"]["share_delta_pp"] is None


def test_trend_current_share_equals_dailys_share_for_the_same_fixture(monkeypatch, capsys):
    # --daily divides by the date-dimension request's active users; with no (not set)
    # rows that is the same total as the sum over every newVsReturning row.
    ret = {"rows": [_rrow("2026-10-17", "returning", 20), _rrow("2026-10-17", "new", 60),
                    _rrow("2026-10-18", "returning", 10), _rrow("2026-10-18", "new", 30)]}
    base = {"rows": [{"dimensionValues": [{"value": "20261017"}],
                      "metricValues": [{"value": "80"}, {"value": "90"}, {"value": "60"}]},
                     {"dimensionValues": [{"value": "20261018"}],
                      "metricValues": [{"value": "40"}, {"value": "45"}, {"value": "30"}]}]}

    def daily_fake(url, body, bearer):
        names = [d["name"] for d in body["dimensions"]]
        if "newVsReturning" in names:
            return ret
        if "dimensionFilter" in body:
            return {"rows": []}
        return base

    monkeypatch.setattr(ga, "post", daily_fake)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(ga, "window", lambda days: CUR)
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "123", "--daily"])
    ga.main()
    daily = json.loads(capsys.readouterr().out)["returning"]

    _, out = run(monkeypatch, capsys, _fake(cur_ret=ret), "--trend")
    cur = out["returning"]["current"]
    assert cur["share_pct"] == daily["share_pct"] == 25.0
    assert cur["user_days"] == daily["user_days"] == 30
