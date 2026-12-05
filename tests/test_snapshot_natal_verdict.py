"""#967 item 4 -- a natal reading born in POST /kundli/snapshot gets a verdict too.

GET /kundli checks only the reading it generated itself. A seeker who taps "share"
first makes the snapshot route generate it, GET /kundli then hits the cache, and the
reading reached the weekly pass rate never -- the rate over-stated quality by exactly
the readings nobody checked. The snapshot route now files its own `natal_snapshot_verdict`
event (never `form_kundli`: that is the activity record, and it pairs with an owner
alert this route does not fire), counts and kind names only, once per generation.
"""
from __future__ import annotations

import pytest

SENTINEL_NAME = "Zorbaxy Quillfeather"
DATA_KEYS = {"lang", "model", "q_ok", "q_sections", "q_banned", "q_words", "q_manglik"}


def _natal_body(_n: int = 0) -> str:
    """Two sections, so the checker reads it as not-ok (same shape as
    test_natal_durable_cache._natal_body; copied so the files stay independent)."""
    filler = "The chart favours patient, deliberate work this season. "
    return "## Personality\n" + filler * 10 + "\n\n## Career\n" + filler * 10 + "\n"


@pytest.fixture
def spy(monkeypatch):
    """Every event recorded through the kundli routes, and every verdict check."""
    from astro_ai import events
    from astro_ai.routes import kundli as kundli_routes

    kundli_routes._SNAPSHOT_CREATED_TODAY.clear()
    seen = {"events": [], "checks": 0}
    _real_record = events.record
    _real_check = kundli_routes.check_natal_reading

    def _record(*a, **kw):
        seen["events"].append(kw)
        return _real_record(*a, **kw)

    def _check(*a, **kw):
        seen["checks"] += 1
        return _real_check(*a, **kw)

    monkeypatch.setattr(kundli_routes.events, "record", _record)
    monkeypatch.setattr(kundli_routes, "check_natal_reading", _check)
    return seen


def _of(seen, type_):
    return [e for e in seen["events"] if e.get("type") == type_]


def test_a_snapshot_generation_is_checked_and_recorded_as_its_own_event_type(
        client, saved_chart, stub_llm, spy):
    from astro_ai import profiling

    stub_llm(_natal_body)
    saved_chart()

    resp = client.post("/kundli/snapshot")
    assert resp.status_code == 200 and resp.json()["ok"] is True, resp.text
    assert spy["checks"] == 1, spy
    verdicts = _of(spy, profiling.NATAL_SNAPSHOT_EVENT)
    assert len(verdicts) == 1, spy["events"]
    assert _of(spy, "form_kundli") == [], "a snapshot generation must not inflate the activity record"
    data = verdicts[0]["data"]
    assert data["q_ok"] is False and data["q_sections"] == 2, data


def test_the_snapshot_event_is_counts_only(client, saved_chart, stub_llm, spy):
    from astro_ai import profiling

    stub_llm(_natal_body)
    chart = saved_chart(name=SENTINEL_NAME)

    assert client.post("/kundli/snapshot").status_code == 200
    (event,) = _of(spy, profiling.NATAL_SNAPSHOT_EVENT)
    assert set(event["data"]) == DATA_KEYS, event["data"]
    assert event.get("email", "") == "", "the snapshot event must not carry an email"
    blob = str(event)
    for secret in (SENTINEL_NAME, "Zorbaxy", "Quillfeather", chart["birth_date"],
                   chart["birth_time"], chart["birth_place"], "Mumbai", "patient, deliberate"):
        assert secret not in blob, f"{secret!r} reached the snapshot event"


def test_a_cached_snapshot_or_a_later_view_is_not_checked_again(
        client, saved_chart, stub_llm, fake_gcs_for_snapshot, spy):
    from astro_ai import profiling

    calls = stub_llm(_natal_body)
    saved_chart()

    assert client.post("/kundli/snapshot").status_code == 200
    assert client.post("/kundli/snapshot").status_code == 200   # warm: no call_fn
    assert client.get("/kundli").status_code == 200             # warm render
    fake_gcs_for_snapshot["cold_start"]()
    assert client.get("/kundli").status_code == 200             # durable-tier render
    assert calls["n"] == 1, calls
    assert spy["checks"] == 1, f"a cached reading was checked again: {spy}"
    assert len(_of(spy, profiling.NATAL_SNAPSHOT_EVENT)) == 1, spy["events"]
    # Documents the gap #967 names: GET /kundli of a snapshot-born reading is a
    # re-view, so it writes no form_kundli. The verdict above is why the rate
    # still counts that reading.
    assert _of(spy, "form_kundli") == []


def test_a_raising_checker_still_returns_the_share_link_and_writes_no_event(
        client, saved_chart, stub_llm, spy, monkeypatch):
    from astro_ai.routes import kundli as kundli_routes

    def _boom(*a, **kw):
        raise RuntimeError("checker on fire")

    monkeypatch.setattr(kundli_routes, "check_natal_reading", _boom)
    calls = stub_llm(_natal_body)
    saved_chart()

    resp = client.post("/kundli/snapshot")
    assert resp.status_code == 200 and resp.json()["ok"] is True, resp.text
    assert spy["events"] == [], "an event with no verdict is noise the rate cannot use"
    assert client.get("/kundli").status_code == 200
    assert calls["n"] == 1, "the cached reading was not served after the checker raised"


@pytest.fixture
def fake_gcs_for_snapshot(monkeypatch):
    """An in-memory bucket plus a SQLite wipe, so 'a later view' can be a cold start.

    The same shape as `fake_gcs` and `cold_start` in test_natal_durable_cache.py;
    restated here rather than imported so the two files stay independent."""
    from astro_ai import cache, storage

    blobs: dict[str, str] = {}
    monkeypatch.setattr(storage, "get", lambda key: blobs.get(key))
    monkeypatch.setattr(storage, "put", lambda key, value, **kw: blobs.__setitem__(key, value) or True)
    return {"blobs": blobs, "cold_start": lambda: cache.DB_PATH.unlink(missing_ok=True)}
