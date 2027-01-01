"""`scripts/fetch_ga4.py --funnels`: where people stop (owner, 2026-12-29: "ensure that the information from new events is also
used to learn and fix things"). Hermetic: `post`, `token` and `window` are patched.

Each test is a way the file could teach the loop something false: a day before an event existed read as "nobody did it",
events counted where people were meant, one numerology form's completions credited to the other, a dimension GA4 does not
know read as zero. Rows: scripts/mutations/2026_12_29_analytics_funnel_steps.py.
"""
from __future__ import annotations

import json
import re
import sys

import pytest

from test_ga4_journeys_export import ROOT, _row, ga

N = "(not set)"
TOOL_ROWS = [
    (["tool_started", "kundli", N, N], 30), (["tool_submitted", "kundli", N, N], 12), (["kundli_generated", N, N, N], 9),
    (["tool_error", "kundli", "validation", N], 2), (["tool_error", "kundli", "reading", N], 1),
    (["tool_submitted", "manglik", N, N], 5), (["dosha_check_completed", N, N, "manglik"], 4),
    (["numerology_completed", N, "compat", N], 3), (["numerology_completed", N, "reading", N], 2), (["ask_answered", N, N, N], 6),
]
BOX_ROWS = [(["subscribe_shown"], 45), (["subscribe_dismissed"], 25), (["subscribe_completed"], 2), (["subscribe_failed"], 1),
            (["signin_shown"], 6), (["login"], 3), (["signin_failed"], 1)]


class Fake:
    """Answers each request by its dimensions (eventName aside) and records what was asked."""

    def __init__(self, exc=None):
        self.bodies, self.exc = [], exc or {}

    def __call__(self, url, body, bearer):
        self.bodies.append(body)
        dims = tuple(d["name"].split(":")[-1] for d in body["dimensions"][1:])
        if dims in self.exc:
            raise self.exc[dims]
        rows = {
            ("tool", "kind", "check"): TOOL_ROWS,
            ("tool", "kind", "check", "lang"): [([*d, "hi"], n) for d, n in TOOL_ROWS[:3]],
            (): BOX_ROWS,
            ("kind",): [(["subscribe_failed", "refused"], 1), (["signin_failed", "network"], 1)],
            ("lang",): [(["subscribe_shown", "hi"], 20), (["signin_shown", "en"], 6)],
            ("trigger",): [(["subscribe_shown", "auto"], 40), (["subscribe_shown", "button"], 5),
                           (["subscribe_completed", "button"], 2), (["signin_shown", N], 6)],
            ("from_path",): [(["subscribe_shown", "/hi/rashifal"], 40), (["signin_shown", "/account"], 6)],
        }[dims]
        return {"rows": [_row(d, n) for d, n in rows], "rowCount": len(rows)}


def _run(monkeypatch, capsys, fake, start="2026-12-10", end="2027-01-06", *flags):
    monkeypatch.setattr(ga, "post", fake)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(ga, "window", lambda days: (start, end))
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "123", "--funnels", *flags])
    assert ga.main() == 0
    return json.loads(capsys.readouterr().out)


def _get(out, funnel, split=None):
    found = [f for f in out["funnels"] if f["funnel"] == funnel and f["split"] == split]
    assert len(found) == 1, (funnel, split, found)
    return found[0]


def _n(part):
    return {x["step"]: x["sessions"] for x in part}


def test_it_asks_for_sessions_from_the_first_whole_day_and_never_before(monkeypatch, capsys):
    fake = Fake()
    out = _run(monkeypatch, capsys, fake)
    assert all(b["dateRanges"] == [{"startDate": "2026-12-30", "endDate": "2027-01-06"}] for b in fake.bodies)
    assert all(b["metrics"] == [{"name": "sessions"}] for b in fake.bodies)
    assert out["window"] == ["2026-12-30", "2027-01-06"] and out["days"] == 8 and out["status"] == "ok"
    assert {f["since"] for f in out["funnels"]} == {"2026-12-30"} and out["generated_at"].endswith("Z")
    later = _run(monkeypatch, capsys, Fake(), "2027-02-01", "2027-02-28")
    assert later["window"] == ["2027-02-01", "2027-02-28"] and later["days"] == 28


def test_a_window_before_the_events_is_null_and_asks_nothing(monkeypatch, capsys):
    fake = Fake()
    out = _run(monkeypatch, capsys, fake, "2026-12-01", "2026-12-29")
    assert fake.bodies == [] and out["status"] == "not_measured" and out["window"] is None
    assert {x["sessions"] for f in out["funnels"] for x in f["steps"]} == {None}
    assert {f["funnel"] for f in out["funnels"]} == {*ga.TOOL_DONE, "subscribe", "signin"}, "the funnels are still named"


def test_each_tool_reads_as_started_submitted_completed_and_why_it_failed(monkeypatch, capsys):
    out = _run(monkeypatch, capsys, Fake())
    k = _get(out, "kundli")
    assert k["steps"] == [{"step": "started", "event": "tool_started", "sessions": 30},
                          {"step": "submitted", "event": "tool_submitted", "sessions": 12},
                          {"step": "completed", "event": "kundli_generated", "sessions": 9}]
    assert {x["kind"]: x["sessions"] for x in k["exits"]} == {"validation": 2, "reading": 1}
    done = {t: _n(_get(out, t)["steps"])["completed"] for t in ga.TOOL_DONE}
    assert done == {"kundli": 9, "ask": 6, "matching": 0, "muhurat": 0, "numerology": 2, "numerology_compat": 3,
                    "manglik": 4, "sade_sati": 0, "kaal_sarp": 0, "moon_sign": 0}
    assert _n(_get(out, "sade_sati")["steps"]) == {"started": 0, "submitted": 0, "completed": 0}, "asked and empty is a real zero"


def test_the_boxes_read_as_shown_done_closed_and_failed(monkeypatch, capsys):
    out = _run(monkeypatch, capsys, Fake())
    s = _get(out, "subscribe")
    assert _n(s["steps"]) == {"shown": 45, "sent": 2} and _n(s["exits"]) == {"dismissed": 25, "failed": 1}
    assert [x.get("by_kind") for x in s["exits"]] == [None, {"refused": 1}]
    g = _get(out, "signin")
    assert _n(g["steps"]) == {"shown": 6, "signed_in": 3} and g["exits"][0]["by_kind"] == {"network": 1}


def test_a_split_names_its_value_and_leaves_out_what_nobody_did(monkeypatch, capsys):
    out = _run(monkeypatch, capsys, Fake())
    assert _n(_get(out, "subscribe", {"trigger": "button"})["steps"]) == {"shown": 5, "sent": 2}
    assert _n(_get(out, "subscribe", {"from_path": "/hi/rashifal"})["steps"]) == {"shown": 40, "sent": 0}
    assert _n(_get(out, "kundli", {"site_lang": "hi"})["steps"]) == {"started": 30, "submitted": 12, "completed": 9}
    splits = [(f["funnel"], f["split"]) for f in out["funnels"] if f["split"]]
    assert ("signin", {"trigger": "auto"}) not in splits and ("matching", {"site_lang": "hi"}) not in splits
    assert all(N not in f["split"].values() for f in out["funnels"] if f["split"])


def test_an_unknown_dimension_is_null_for_that_question_only(monkeypatch, capsys):
    out = _run(monkeypatch, capsys, Fake({("tool", "kind", "check"): ga.ApiError("HTTP 400", 400),
                                          ("trigger",): ga.ApiError("HTTP 400", 400)}))
    assert set(_n(_get(out, "kundli")["steps"]).values()) == {None} and _get(out, "kundli")["exits"] is None
    assert _n(_get(out, "subscribe")["steps"]) == {"shown": 45, "sent": 2}
    assert not [f for f in out["funnels"] if f["split"] and "trigger" in f["split"]]
    assert "HTTP 400 for customEvent:trigger" in out["note"]


def test_a_403_fails_the_run(monkeypatch, capsys):
    with pytest.raises(SystemExit) as e:
        _run(monkeypatch, capsys, Fake({(): ga.ApiError("HTTP 403", 403)}))
    assert e.value.status == 403


@pytest.mark.parametrize("other", ["--daily", "--events", "--journeys", "--leaving", "--provisional"])
def test_it_runs_alone(monkeypatch, capsys, other):
    fake = Fake()
    with pytest.raises(SystemExit):
        _run(monkeypatch, capsys, fake, "2026-12-10", "2027-01-06", other)
    assert fake.bodies == []


def test_every_tool_the_site_counts_has_a_funnel_and_every_step_an_event_it_sends():
    js = (ROOT / "src" / "astro_ai" / "static" / "analytics.js").read_text()
    names = set(re.findall(r"'([a-z_]+)'", re.search(r"var TOOL_NAMES = \[(.*?)\];", js, re.S).group(1)))
    assert set(ga.TOOL_DONE) == names, "a tool added to analytics.js needs its completion event here"
    sent = js + "".join(p.read_text() for p in (ROOT / "src" / "astro_ai" / "templates").glob("*.html"))
    for event in ga.FUNNEL_EVENTS:
        assert f"'{event}'" in sent, event
