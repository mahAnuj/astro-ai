"""#1861: POST /auth/google writes one identity-free `signin` event, so GA4 `login` has a control.

Each test is a way the counter could lie or hurt: a refused sign-in counted, a failing or hung
event write failing the sign-in, or an email written into a log that admin views read.
"""
from __future__ import annotations

import time

import pytest

from astro_ai import events, notify
from astro_ai.routes import account

EMAIL = "seeker-1861@example.test"
NAME = "Sentinel Seeker 1861"
SUB = "sub-1861-sentinel"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-id.apps.example.test")
    monkeypatch.delenv("BHAGYA_STORAGE_BUCKET", raising=False)
    # A private local event store, as tests/test_events_error_breakdown.py does.
    monkeypatch.setattr(events, "_LOCAL_FALLBACK_DIR", tmp_path / "events")
    monkeypatch.setattr(events.storage, "get_json", lambda *a, **k: None)
    events.hot_cache.clear()
    monkeypatch.setattr(events, "_TODAY_TTL_S", 0)
    monkeypatch.setattr(notify, "new_signin", lambda **kw: None)
    yield
    events.hot_cache.clear()


def _verify(monkeypatch, info=None, raises=None):
    from google.oauth2 import id_token

    def fake(*a, **k):
        if raises:
            raise raises
        return info

    monkeypatch.setattr(id_token, "verify_oauth2_token", fake)


def _good(monkeypatch, **over):
    _verify(monkeypatch, {"email": EMAIL, "email_verified": True, "sub": SUB, "name": NAME, **over})


def _spy(monkeypatch):
    seen: list[dict] = []
    monkeypatch.setattr(account.events, "record", lambda **kw: seen.append(kw))
    return seen


def _post(client, **headers):
    return client.post("/auth/google", data={"credential": "x"}, headers=headers)


def test_a_successful_sign_in_records_exactly_one_event_with_only_the_type(client, monkeypatch):
    _good(monkeypatch)
    seen = _spy(monkeypatch)
    r = _post(client)
    assert r.status_code == 200 and r.json()["ok"] is True
    assert seen == [{"type": "signin"}]  # no email, no data: kwargs are exactly this


def test_a_refused_sign_in_records_nothing(client, monkeypatch):
    seen = _spy(monkeypatch)
    # 403: cross-site
    _good(monkeypatch)
    assert _post(client, **{"Sec-Fetch-Site": "cross-site"}).status_code == 403
    # 401: invalid credential
    _verify(monkeypatch, raises=ValueError("bad token"))
    assert _post(client).status_code == 401
    # 401: unverified email
    _good(monkeypatch, email_verified=False)
    assert _post(client).status_code == 401
    # 503: not configured
    _good(monkeypatch)
    monkeypatch.delenv("GOOGLE_CLIENT_ID")
    assert _post(client).status_code == 503
    assert seen == []


def test_a_failing_event_write_does_not_fail_the_sign_in(client, monkeypatch):
    _good(monkeypatch)

    def boom(**kw):
        raise OSError("gcs down")

    monkeypatch.setattr(account.events, "record", boom)
    r = _post(client)
    assert r.status_code == 200 and r.json()["ok"] is True
    assert "__session=" in r.headers.get("set-cookie", "")


def test_a_hanging_event_write_does_not_hold_the_sign_in_open(client, monkeypatch):
    _good(monkeypatch)
    monkeypatch.setattr(account, "_SIGNIN_EVENT_TIMEOUT_S", 0.2)
    monkeypatch.setattr(account.events, "record", lambda **kw: time.sleep(1.5))
    t0 = time.monotonic()
    r = _post(client)
    elapsed = time.monotonic() - t0
    assert r.status_code == 200 and r.json()["ok"] is True
    assert elapsed < 1.2, f"sign-in waited {elapsed:.2f}s on a hung event write"


def test_end_to_end_the_stored_row_is_identity_free(client, monkeypatch):
    _good(monkeypatch)
    assert _post(client).status_code == 200
    rows = events.recent(types=["signin"], limit=10, days=1)
    assert len(rows) == 1
    assert rows[0]["email"] == "" and rows[0]["data"] == {}
    blob = str(rows[0])
    for leaked in (EMAIL, NAME, SUB):
        assert leaked not in blob
