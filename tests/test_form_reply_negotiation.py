"""#1951 -- POST /subscribe and POST /feedback answer a native form submit with a page, not JSON.

The in-page fetches (`_subscribe_modal.html`, `_feedback_widget.html`) send
`Accept: application/json` and get the bodies they always got. Every other caller,
including `*/*` (the issue's own repro) and no Accept header, gets error.html with the
same status code. The reply never echoes what the visitor typed, and the success page is
the same for a new and an existing address (#1159/#1163).

What this cannot see: a real browser rendering the page, or a stale tab still running
pre-deploy JS (it sends `*/*` and gets a page its r.json() cannot parse -- accepted in
docs/decisions/2026-12-18-form-posts-negotiate-on-accept.md).

Mutation rows: scripts/mutations/2026_12_18_1951_form_reply.py; the form's own `lang`
field (#1959): scripts/mutations/2026_12_18_1959_form_reply_lang.py.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from markupsafe import escape

from astro_ai import email_sender, feedback, notify, storage, subscribers
from astro_ai.i18n import translate as t
from astro_ai.main import app
from astro_ai.routes import subscribe as subscribe_routes

JSON = {"Accept": "application/json"}
EXISTING = "present@example.com"
NEW = "arrival@example.com"
TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates"


@pytest.fixture
def blob(monkeypatch):
    """In-memory subscribers.json + feedback.json, with every outbound call stubbed."""
    state = {subscribers.SUBSCRIBERS_KEY: {"subscribers": [
        {"email": EXISTING, "lang": "en", "city": "", "rashi": "all",
         "subscribed_at": "2026-01-01T00:00:00+00:00"}]},
        feedback.FEEDBACK_KEY: {"entries": []}}

    def get_json(key):
        return json.loads(json.dumps(state.get(key)))

    def update_json(key, mutator, *, default=None, max_retries=5):
        new = mutator(json.loads(json.dumps(state.get(key) or default)))
        state[key] = new
        return new

    monkeypatch.setattr(storage, "get_json", get_json)
    monkeypatch.setattr(storage, "update_json", update_json)
    monkeypatch.setattr(subscribe_routes, "_send_welcome_email", lambda *a, **k: True)
    monkeypatch.setattr(notify, "subscribed", lambda **k: None)
    monkeypatch.setattr(notify, "feedback_submitted", lambda **k: None)
    monkeypatch.setattr(email_sender, "send", lambda *a, **k: True)
    monkeypatch.delenv("BHAGYA_EMAIL_FROM", raising=False)
    return state


@pytest.fixture
def client(blob):
    return TestClient(app)


def _is_html(r) -> bool:
    return r.headers["content-type"].startswith("text/html")


# --- subscribe --------------------------------------------------------------------

def test_subscribe_without_accept_json_answers_html_with_the_same_status(client):
    ok = client.post("/subscribe", data={"email": NEW})
    bad = client.post("/subscribe", data={"email": "bad"})
    assert (ok.status_code, _is_html(ok)) == (200, True), (ok.status_code, ok.headers)
    assert (bad.status_code, _is_html(bad)) == (400, True), (bad.status_code, bad.headers)
    assert "emerald" in ok.text and "rose" not in ok.text.split("<main")[1].split("</main>")[0]
    assert "rose" in bad.text


def test_subscribe_star_star_accept_is_html_not_json(client):
    r = client.post("/subscribe", data={"email": "bad"}, headers={"Accept": "*/*"})
    assert _is_html(r) and r.status_code == 400


def test_subscribe_with_accept_json_keeps_the_json_bodies(client):
    ok = client.post("/subscribe", data={"email": NEW}, headers=JSON)
    bad = client.post("/subscribe", data={"email": "bad"}, headers=JSON)
    assert (ok.status_code, ok.json()) == (200, {"ok": True})
    assert bad.status_code == 400
    assert bad.json() == {"ok": False, "error": subscribers.INVALID_EMAIL_MSG}
    assert ok.headers["content-type"].startswith("application/json")


def test_subscribe_success_page_is_identical_for_new_and_existing(client):
    existing = client.post("/subscribe", data={"email": EXISTING})
    fresh = client.post("/subscribe", data={"email": NEW})
    assert existing.status_code == fresh.status_code == 200
    # Byte-identical: the page carries nothing about the address (#1159/#1163).
    assert existing.text == fresh.text


def test_subscribe_page_never_echoes_the_submitted_email(client):
    marker = "zzmarker1951"
    ok = client.post("/subscribe", data={"email": f"{marker}@example.com"})
    bad = client.post("/subscribe", data={"email": f"{marker}<b>@bad"})
    assert ok.status_code == 200 and marker not in ok.text
    assert bad.status_code == 400 and marker not in bad.text


def test_subscribe_error_body_is_html_escaped(client, monkeypatch):
    monkeypatch.setattr(subscribers, "subscribe",
                        lambda *a, **k: (False, False, "<script>alert(1)</script>"))
    r = client.post("/subscribe", data={"email": "a@example.com"})
    assert r.status_code == 400
    assert "<script>alert(1)</script>" not in r.text
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in r.text


def test_subscribe_storage_failure_is_html_for_a_form_and_json_for_a_fetch(client, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("down")
    monkeypatch.setattr(subscribers, "subscribe", boom)
    monkeypatch.setattr(subscribe_routes, "_fire_error_alert", lambda *a, **k: None)
    page = client.post("/subscribe", data={"email": "a@example.com"})
    js = client.post("/subscribe", data={"email": "a@example.com"}, headers=JSON)
    assert page.status_code == js.status_code == 400 and _is_html(page)
    assert js.json() == {"ok": False, "error": subscribers.STORAGE_FAILURE_MSG}


def test_subscribe_success_page_is_in_hindi_for_a_hindi_url(client):
    r = client.post("/subscribe?lang=hi", data={"email": NEW})
    assert r.status_code == 200 and "आप सदस्य बन गए हैं" in r.text


# --- feedback ---------------------------------------------------------------------

def test_feedback_without_accept_json_answers_html_with_the_same_status(client):
    ok = client.post("/feedback", data={"type": "other", "message": "hello there"})
    bad = client.post("/feedback", data={"type": "other", "message": ""})
    assert (ok.status_code, _is_html(ok)) == (200, True), (ok.status_code, ok.headers)
    assert (bad.status_code, _is_html(bad)) == (400, True), (bad.status_code, bad.headers)
    assert "emerald" in ok.text


def test_feedback_with_accept_json_keeps_the_json_bodies(client):
    ok = client.post("/feedback", data={"type": "other", "message": "hello"}, headers=JSON)
    bad = client.post("/feedback", data={"type": "other", "message": ""}, headers=JSON)
    assert (ok.status_code, ok.json()) == (200, {"ok": True})
    assert bad.status_code == 400
    assert bad.json() == {"ok": False, "error": "Please write something in the message."}


def test_feedback_page_never_echoes_the_message_or_email(client):
    marker = "zzmarker1951"
    ok = client.post("/feedback", data={"type": "other", "message": f"{marker} body",
                                        "email": f"{marker}@example.com"})
    bad = client.post("/feedback", data={"type": "other", "message": f"{marker} body",
                                         "email": f"{marker}<i>@bad"})
    assert ok.status_code == 200 and marker not in ok.text
    assert bad.status_code == 400 and marker not in bad.text


def test_feedback_error_body_is_html_escaped(client, monkeypatch):
    monkeypatch.setattr(feedback, "add",
                        lambda **k: (False, "<script>alert(1)</script>", None))
    r = client.post("/feedback", data={"type": "other", "message": "x"})
    assert r.status_code == 400
    assert "<script>alert(1)</script>" not in r.text
    assert "&lt;script&gt;" in r.text


# --- the two fetch callers must ask for JSON ----------------------------------------

@pytest.mark.parametrize("name,url", [("_subscribe_modal.html", "/subscribe"),
                                      ("_feedback_widget.html", "/feedback")])
def test_the_fetch_callers_send_accept_json(name, url):
    text = (TEMPLATES / name).read_text(encoding="utf-8")
    calls = re.findall(r"fetch\('%s'[^;]*?\)" % re.escape(url), text, re.S)
    assert len(calls) == 1, (name, calls)
    assert "'Accept': 'application/json'" in calls[0], (
        f"{name} must send Accept: application/json or the route answers it with a "
        f"page its r.json() cannot parse (#1951): {calls[0]}")


# --- the page follows the form's own `lang` field (#1959) ----------------------------
# A native POST goes to /subscribe, never /hi/subscribe, so _lang(request) sees no
# forced_lang, no ?lang= and no cookie. The form's own field is the only signal.

def test_subscribe_native_post_with_lang_hi_field_renders_hindi(client):
    r = client.post("/subscribe", data={"email": NEW, "lang": "hi"})
    assert r.status_code == 200 and "आप सदस्य बन गए हैं" in r.text
    assert escape(t("en", "form_subscribed_title")) not in r.text


def test_subscribe_error_page_follows_the_submitted_lang(client):
    r = client.post("/subscribe", data={"email": "bad", "lang": "hi"})
    assert r.status_code == 400 and t("hi", "form_error_title") in r.text
    assert escape(t("en", "form_error_title")) not in r.text


def test_subscribe_lang_en_or_junk_or_absent_does_not_override_the_url_language(client):
    hindi = t("hi", "form_subscribed_title")
    english = escape(t("en", "form_subscribed_title"))  # Jinja autoescapes the apostrophe
    # ?lang=hi with `en` or junk in the field stays Hindi: only "hi" overrides.
    for field in ({"lang": "en"}, {"lang": "<x>"}, {}):
        r = client.post("/subscribe?lang=hi", data={"email": NEW, **field})
        assert hindi in r.text, field
    # Nothing says hi anywhere: English, junk included.
    for field in ({"lang": "en"}, {"lang": "<x>"}, {}):
        r = client.post("/subscribe", data={"email": NEW, **field})
        assert english in r.text and hindi not in r.text, field


def test_feedback_native_post_with_lang_hi_renders_hindi(client):
    ok = client.post("/feedback", data={"type": "other", "message": "hello", "lang": "hi"})
    bad = client.post("/feedback", data={"type": "other", "message": "", "lang": "hi"})
    assert ok.status_code == 200 and t("hi", "form_feedback_thanks_title") in ok.text
    assert bad.status_code == 400 and t("hi", "form_error_title") in bad.text
    plain = client.post("/feedback", data={"type": "other", "message": "hello"})
    assert escape(t("en", "form_feedback_thanks_title")) in plain.text


def test_json_reply_ignores_lang(client):
    sub_ok = client.post("/subscribe", data={"email": NEW, "lang": "hi"}, headers=JSON)
    sub_bad = client.post("/subscribe", data={"email": "bad", "lang": "hi"}, headers=JSON)
    fb_ok = client.post("/feedback", data={"type": "other", "message": "x", "lang": "hi"},
                        headers=JSON)
    fb_bad = client.post("/feedback", data={"type": "other", "message": "", "lang": "hi"},
                         headers=JSON)
    assert sub_ok.json() == fb_ok.json() == {"ok": True}
    assert sub_bad.json() == {"ok": False, "error": subscribers.INVALID_EMAIL_MSG}
    assert fb_bad.json() == {"ok": False, "error": "Please write something in the message."}


def test_feedback_widget_posts_a_lang_field():
    text = (TEMPLATES / "_feedback_widget.html").read_text(encoding="utf-8")
    form = text.split('<form id="feedback-form"', 1)[1].split("</form>", 1)[0]
    assert re.search(r'<input type="hidden" name="lang" value="\{\{ lang \}\}">', form), (
        "the widget form must post its page language, or a no-script /hi/ visitor gets an "
        "English confirmation page (#1959)")
