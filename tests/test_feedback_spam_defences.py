"""POST /feedback spam defences (2026-12-22).

~20 bot submissions reached the owner's inbox in minutes, each an
`<a href="https://...">SCAM SERVICE 24/7</a>` with no `page`. Each defence in
routes/feedback.py is exercised through the real route with TestClient; the
store and the mail are captured, never real.
"""
from __future__ import annotations

import pytest

from astro_ai import feedback as feedback_store
from astro_ai.routes import feedback as feedback_route

JSON = {"Accept": "application/json"}
SPAM = '* * * <a href="https://myxa.cc/">SCAM SERVICE 24/7</a> * * * hs=44f9b3409903ff94* xxx*'


@pytest.fixture
def box(monkeypatch):
    """Record what was saved and what was mailed."""
    rec = {"saved": [], "mailed": []}

    def _add(**kw):
        entry = {"id": "t1", "ts": "2026-12-22T13:37:12Z", "type": kw["type"],
                 "message": kw["message"], "email": kw.get("email", ""), "page": kw.get("page", "")}
        rec["saved"].append(entry)
        return True, "Saved.", entry

    monkeypatch.setattr(feedback_store, "add", _add)
    monkeypatch.setattr(feedback_route.email_sender, "send",
                        lambda to, **kw: rec["mailed"].append(kw) or True)
    monkeypatch.setattr(feedback_route.notify, "feedback_submitted", lambda **kw: None)
    monkeypatch.setenv("BHAGYA_EMAIL_FROM", "owner@example.test")
    return rec


def _post(client, **fields):
    data = {"type": "other", "message": "The panchang page is great", "page": "/panchang"}
    data.update(fields)
    return client.post("/feedback", data=data, headers=JSON)


def test_a_real_widget_submission_is_saved_and_mailed(client, box):
    r = _post(client)
    assert r.status_code == 200 and r.json() == {"ok": True}
    assert len(box["saved"]) == 1 and len(box["mailed"]) == 1


def test_the_observed_scam_message_is_dropped_but_answered_normally(client, box):
    r = _post(client, message=SPAM, page="")
    assert r.status_code == 200 and r.json() == {"ok": True}
    assert box["saved"] == [] and box["mailed"] == []


def test_a_filled_honeypot_is_dropped(client, box):
    r = _post(client, website="https://seo.example")
    assert r.json() == {"ok": True}
    assert box["saved"] == [] and box["mailed"] == []


def test_a_bare_url_is_still_allowed(client, box):
    _post(client, message="This page is broken: https://shubhagya.com/panchang")
    assert len(box["mailed"]) == 1


def test_a_post_without_page_is_saved_but_not_mailed(client, box):
    r = _post(client, page="")
    assert r.json() == {"ok": True}
    assert len(box["saved"]) == 1 and box["mailed"] == []


def test_one_client_is_limited_per_hour(client, box):
    codes = [_post(client).status_code for _ in range(feedback_route._PER_CLIENT_MAX + 1)]
    assert codes[:-1] == [200] * feedback_route._PER_CLIENT_MAX
    assert codes[-1] == 429
    assert len(box["saved"]) == feedback_route._PER_CLIENT_MAX


def test_the_inbox_cap_holds_whatever_the_source(client, box, monkeypatch):
    # Many clients (a botnet, or one address the proxy shows differently each time):
    # every entry is saved, only the first _NOTIFY_MAX_PER_HOUR are mailed.
    monkeypatch.setattr(feedback_route, "_client_allowed", lambda key, now: True)
    n = feedback_route._NOTIFY_MAX_PER_HOUR + 3
    for _ in range(n):
        assert _post(client).status_code == 200
    assert len(box["saved"]) == n
    assert len(box["mailed"]) == feedback_route._NOTIFY_MAX_PER_HOUR


def test_the_widget_carries_the_honeypot():
    from pathlib import Path

    html = (Path(feedback_route.__file__).parents[1] / "templates" / "_feedback_widget.html").read_text()
    assert 'name="website" tabindex="-1" autocomplete="off"' in html
    assert 'aria-hidden="true"' in html
