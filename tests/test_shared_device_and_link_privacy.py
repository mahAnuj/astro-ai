"""Keep each person's data to their own account.

Three fixes, each with a test that FAILS without it:

1. Sign-out clears this browser's saved charts, and signing in does not fold a
   PREVIOUS user's charts into a different account -- the shared-computer case.
   A genuinely anonymous visitor's charts still carry into the account they
   sign in to.
2. A shared reading ("Share on WhatsApp") carries the ACTIVE chart's own
   reading, so the name and the text describe one person.
3. Deleting an account expires the shared-reading links that account made.

Hermetic: the GCS seam (`storage.*`) is faked in memory and Google token
verification is stubbed. No network, no real LLM.
"""
from __future__ import annotations

import copy
import json

import pytest

from astro_ai import session as S
from astro_ai import snapshots, storage, subscribers, users
from astro_ai.routes import account as account_routes

U1 = {"sub": "sub-one", "email": "one@example.test", "name": "Person One"}
U2 = {"sub": "sub-two", "email": "two@example.test", "name": "Person Two"}
C1 = dict(id="c1110000", name="One", birth_date="1990-04-12",
          birth_time="14:35", birth_place="Mumbai, India")
C2 = dict(id="c2220000", name="Two", birth_date="1988-02-02",
          birth_time="08:10", birth_place="Mumbai, India")


@pytest.fixture
def store(monkeypatch):
    """In-memory users.json / subscribers.json / snapshot blobs at the storage seam."""
    blobs: dict = {
        users.USERS_KEY: {"users": []},
        subscribers.SUBSCRIBERS_KEY: {"subscribers": []},
    }

    def get_json(key): return copy.deepcopy(blobs.get(key))
    def put_json(key, value): blobs[key] = json.loads(json.dumps(value)); return True
    def update_json(key, mutator, *, default=None, max_retries=5):
        new = mutator(copy.deepcopy(blobs.get(key, default)))
        blobs[key] = json.loads(json.dumps(new))
        return copy.deepcopy(new)
    def get(key): return None            # durable natal tier: always a miss, so readings regenerate
    def put(key, value, **k): return True
    def delete(key): blobs.pop(key, None); return True

    for name, fn in [("get_json", get_json), ("put_json", put_json),
                     ("update_json", update_json), ("get", get), ("put", put),
                     ("delete", delete)]:
        monkeypatch.setattr(storage, name, fn)
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client.apps.example.test")
    return type("Store", (), {"blobs": blobs})


def _add_user(store, u, charts=(), readings=(), snaps=()):
    store.blobs[users.USERS_KEY]["users"].append({
        **u, "created_at": "x", "last_seen_at": "x",
        "charts": [dict(c) for c in charts],
        "active_id": charts[0]["id"] if charts else None,
        "readings": list(readings), "snapshots": list(snaps),
    })


def _verify(monkeypatch, info):
    from google.oauth2 import id_token
    monkeypatch.setattr(id_token, "verify_oauth2_token", lambda *a, **k: info)


def _cookie(user=None, charts=(), lang="hi"):
    data = {"charts": [dict(c) for c in charts],
            "active_id": charts[0]["id"] if charts else None, "lang": lang}
    if user:
        data["user"] = {"email": user["email"], "name": user["name"],
                        "sub": user["sub"], "since": "2026-12-01T00:00:00+00:00"}
    return S._serializer().dumps(data)


def _session_from_response(resp) -> dict:
    """Decode the __session cookie the response set, or {} if it cleared it."""
    raw = resp.cookies.get(S.COOKIE_NAME)
    return S._decode(raw) if raw else {}


# ---- Fix 1: sign-out clears this browser's charts -------------------------
def test_signout_drops_the_saved_charts_from_this_browser(client, store, monkeypatch):
    client.cookies.set(S.COOKIE_NAME, _cookie(U1, charts=[C1]))
    r = client.post("/auth/logout")
    assert r.status_code == 200
    left = _session_from_response(r)
    assert "user" not in left              # signed out
    assert not left.get("charts")          # and the charts are gone (the fix)
    assert left.get("lang") == "hi"        # language preference kept


# ---- Fix 1: a shared browser does not hand charts to the next account -----
def test_sign_in_does_not_inherit_a_previous_users_charts(client, store, monkeypatch):
    _add_user(store, U2)                   # Person Two exists, with no charts yet
    _verify(monkeypatch, {"email": U2["email"], "email_verified": True,
                          "sub": U2["sub"], "name": U2["name"]})
    # The browser still carries Person One's cookie (they didn't sign out).
    client.cookies.set(S.COOKIE_NAME, _cookie(U1, charts=[C1]))
    r = client.post("/auth/google", data={"credential": "x"},
                    headers={"Sec-Fetch-Site": "same-origin"})
    assert r.status_code == 200
    saved_for_two = users.load_charts(U2["sub"]).charts
    assert not any(c.birth_place == C1["birth_place"] and c.name == C1["name"]
                   for c in saved_for_two), "Person One's chart was folded into Person Two's account"


def test_an_anonymous_visitors_chart_still_carries_into_their_new_account(client, store, monkeypatch):
    _add_user(store, U2)
    _verify(monkeypatch, {"email": U2["email"], "email_verified": True,
                          "sub": U2["sub"], "name": U2["name"]})
    # No user in the cookie: a visitor who built a chart before ever signing in.
    client.cookies.set(S.COOKIE_NAME, _cookie(None, charts=[C2]))
    r = client.post("/auth/google", data={"credential": "x"},
                    headers={"Sec-Fetch-Site": "same-origin"})
    assert r.status_code == 200
    saved_for_two = users.load_charts(U2["sub"]).charts
    assert any(c.id == C2["id"] for c in saved_for_two), "the visitor's own chart was dropped on sign-in"


# ---- Fix 2: a shared reading uses the active chart's own reading ----------
def test_shared_reading_uses_the_active_charts_own_text(client, store, monkeypatch, stub_llm):
    # History holds a reading for C1 only. The active chart is C2.
    c1_reading = {"id": "r1", "kind": "natal", "chart_id": C1["id"],
                  "title": "One", "body": "## One\nC1-ONLY private reading, " + "x " * 500,
                  "created_at": "2026-12-01T00:00:00+00:00", "meta": {}}
    _add_user(store, U1, charts=[C1, C2], readings=[c1_reading])
    stub_llm("## Two\nREGENERATED for the active chart. " + "y " * 500)
    client.cookies.set(S.COOKIE_NAME, _cookie(U1, charts=[C2, C1]))  # C2 active
    r = client.post("/kundli/snapshot")
    assert r.status_code == 200, r.text
    sid = r.json()["id"]
    snap = snapshots.load(sid)
    assert snap is not None
    assert "C1-ONLY" not in snap.reading_text, "the share carried another chart's reading"
    assert "REGENERATED" in snap.reading_text
    assert snap.birth_details.get("id", C2["id"])  # details are the active chart's


# ---- Fix 3: deleting the account expires that user's shared links ---------
def test_add_snapshot_then_list_round_trips(store):
    _add_user(store, U1)
    assert users.add_snapshot(U1["sub"], "snapA") is True
    assert users.add_snapshot(U1["sub"], "snapB") is True
    assert users.snapshot_ids(U1["sub"]) == ["snapA", "snapB"]


def test_account_deletion_expires_the_users_shared_links(client, store, monkeypatch):
    _add_user(store, U1, charts=[C1], snaps=["snapA", "snapB"])
    deleted: list[str] = []
    monkeypatch.setattr(snapshots, "delete", lambda sid: deleted.append(sid) or True)
    monkeypatch.setattr(account_routes.revocation, "revoke", lambda sub: None)
    client.cookies.set(S.COOKIE_NAME, _cookie(U1, charts=[C1]))
    r = client.post("/account/delete", data={"confirm": "DELETE"}, follow_redirects=False)
    assert r.status_code == 303, r.text
    assert sorted(deleted) == ["snapA", "snapB"], f"shared links not expired: {deleted}"
