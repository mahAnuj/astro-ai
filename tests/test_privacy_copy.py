"""Privacy copy must be true of the code, and the admin views must survive both
event shapes (#255).

Every test pins a defect that shipped:

* `/privacy` told people to select "Delete my data" in a Feedback widget that
  has only Problem / Feature / Other -- the only documented deletion route did
  not exist.
* The same page and its neighbours promised "nothing stored on our servers",
  readings cached "a couple of weeks", and cookies that "expire if you go
  inactive" -- the natal cache has no expiry, and the cookie window is a flat
  365 days refreshed on write.
* `/admin/activity` and the dashboard read `name` / `birth_date` / `groom_dob`
  that the events log no longer stores, and would have rendered blank cells for
  every new row.

The copy is checked against the *rendered* page, not the template source, since
a Jinja variable that fails to resolve renders as nothing and passes a source
grep.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone

import pytest

from astro_ai import events, session

CONTACT = "contact@shubhagya.com"

# Phrases that were true of nothing. Each is a retired claim from #255.
BANNED = [
    "Nothing stored on our servers",           # kundli_landing.html:37
    "a couple of weeks",                       # privacy.html: natal cache is indefinite
    "expire if you go inactive",               # privacy.html: flat window, refreshed on write
    "All data stored securely in your session cookie",   # account.html: records live in GCS
    "the chart lives only in your browser cookie",       # kundli_landing.html FAQ
    "Delete my data",                          # privacy.html: no such option exists
]


def _text(html: str) -> str:
    """Rendered text with tags stripped and whitespace collapsed -- the copy as
    a reader (or a crawler reading the JSON-LD) sees it."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _signed_in(client) -> None:
    cookie = session._serializer().dumps({
        "user": {"email": "reader@example.test", "name": "Reader",
                 "sub": "sub-1",
                 # now, not a literal: a sign-in older than SIGNIN_MAX_AGE is refused (#1106)
                 "since": datetime.now(timezone.utc).isoformat()},
    })
    client.cookies.set(session.COOKIE_NAME, cookie)


# ─── /privacy ──────────────────────────────────────────────────────────────


def test_privacy_page_does_not_point_at_a_delete_option_that_does_not_exist(client):
    from astro_ai.feedback import VALID_TYPES

    html = client.get("/privacy").text
    assert "Delete my data" not in html

    widget = client.get("/privacy").text  # widget is included in base.html
    labels = set(re.findall(r'name="type" value="(\w+)"', widget))
    assert labels == VALID_TYPES, "the widget and feedback.VALID_TYPES disagree"

    # Any instruction of the form: select "X" ... must name an option that exists.
    allowed = {t.lower() for t in VALID_TYPES} | {
        m.lower() for m in re.findall(
            r'<span[^>]*>\s*([A-Za-z ]+?)\s*</span>',
            widget[widget.find("feedback-modal"):])}
    for quoted in re.findall(r'[Ss]elect\s+(?:&quot;|"|“)([^"”&]+)', _text(html)):
        assert quoted.lower() in allowed, f'/privacy says select "{quoted}"'


def test_privacy_page_gives_an_email_to_ask_for_deletion(client):
    html = client.get("/privacy").text
    assert f"mailto:{CONTACT}" in html
    assert html.count(CONTACT) >= 3  # see data, delete, contact


def test_privacy_page_states_the_real_cache_and_cookie_windows(client):
    text = _text(client.get("/privacy").text)
    assert "indefinitely" in text
    days = session.COOKIE_MAX_AGE // 86400
    assert f"{days} days from the last time something is saved" in text
    assert "{{" not in text, "an unresolved template variable leaked"
    assert "don't sell or rent your personal information" in text


def test_privacy_page_discloses_what_still_reaches_the_operator(client):
    text = _text(client.get("/privacy").text)
    assert "Telegram" in text
    assert "Birth details (name, date, time, place) are never included" in text
    assert "activity log" in text.lower()


def test_privacy_page_date_is_a_literal_not_the_current_year(client):
    # `{{ current_year() }}-08-06` made the page claim an update this year,
    # every year, with a fixed month and day nobody had edited it on.
    assert "Last updated: 2027-01-01" in _text(client.get("/privacy").text)


def test_privacy_page_discloses_the_visit_log(client):
    # Firebase Hosting's request log has been on since 2026-12-30 and stores each
    # visitor's internet address. Nothing in this repo switches it on, so no code
    # can be read to check the claim; this pins the words that were checked against
    # the log itself on 2027-01-01.
    text = _text(client.get("/privacy").text)
    card = text[text.index("Visit log Our hosting provider"):text.index("Readings you share")]
    for needed in ("internet (IP) address", "city and country", "the full page address",
                   "the page you came from", "type and language",
                   "a question you ask", "a city you type", "your email address",
                   "people, AI assistants and bots",
                   "deleted automatically after 30 days"):
        assert needed in card, f"visit log card no longer says {needed!r}"
    assert "Visit log: 30 days, then deleted automatically." in text


def test_privacy_page_discloses_the_sign_out_record(client):
    # #1315: revocation.py stores the Google sub and a timestamp when anyone signs
    # out or deletes an account, and account deletion does not remove it. The page
    # said nothing, which is a disclosure gap about stored identifiers.
    text = _text(client.get("/privacy").text)
    assert "{{" not in text, "an unresolved template variable leaked"
    assert "Sign-out record:" in text
    block = text[text.index("Sign-out record:"):]
    # This one bullet only: the next <li> (the activity log) legitimately says
    # "not automatically deleted", which is not this line's claim.
    block = block[:block.index("&bull;")]
    days = session.SIGNIN_MAX_AGE // 86400
    for needed in ("Google account ID", "not your email or name", f"Entries older than {days} days are dropped",
                   "Deleting your account does not remove it",
                   "next time the record is written"):
        assert needed in block, f"sign-out record line no longer says {needed!r}"
    # Pruning happens on write, not on a clock: never promise a hard deadline.
    for overclaim in ("within 90 days", "deleted after 90 days",
                      "automatically deleted", "exactly 90"):
        assert overclaim not in block, f"sign-out record line overclaims: {overclaim!r}"


def test_privacy_delete_item_states_the_sign_out_record_as_the_exception(client):
    # #1423 (chief ruling, Option A): "we'll delete it within 7 days" was false of the
    # sign-out record, which account deletion does not remove (revocation.py). The item
    # must say so as a fact -- no promise of removal on request, no legal basis, and no
    # widening of the 7-day promise.
    text = _text(client.get("/privacy").text)
    assert "{{" not in text, "an unresolved template variable leaked"
    assert "Delete your data." in text and "Withdraw sign-in consent." in text
    item = text[text.index("Delete your data."):]
    item = item[:item.index("Withdraw sign-in consent.")]
    # The 7-day promise stays, exactly once on the page, in this item.
    assert "within 7 days" in item
    assert text.count("within 7 days") == 1, "the 7-day promise moved or was repeated"
    days = session.SIGNIN_MAX_AGE // 86400
    for needed in ("sign-out record",
                   "deleting your account does not remove it",
                   "a copy of your sign-in cookie on another device",
                   f"a little longer than {days} days"):
        assert needed in item, f"delete item no longer says {needed!r}"
    assert (item.index("within 7 days") < item.index("sign-out record")
            < item.index("If you never signed in")), "exception is not between the promise and the anonymous note"
    for overclaim in ("within 90 days", "deleted after 90 days", "automatically deleted",
                      "exactly 90", "GDPR", "legitimate interest", "we may remove",
                      "on request", "the data this page lists"):
        assert overclaim not in item, f"delete item overclaims: {overclaim!r}"


def test_privacy_delete_item_states_the_logs_as_an_exception(client):
    # Owner, 2027-01-01: "Yes, add it". Entries in Google's logs are not removed one by
    # one, so "within 7 days" was not true of them. Both logs sit in the one log bucket
    # that keeps 30 days, so both lines and this item must give the same number.
    text = _text(client.get("/privacy").text)
    item = text[text.index("Delete your data."):text.index("Withdraw sign-in consent.")]
    for needed in ("There are two exceptions", "the visit log and the operational logs",
                   "we do not remove single entries", "deleted automatically after 30 days"):
        assert needed in item, f"delete item no longer says {needed!r}"
    assert "The one exception" not in item
    assert "Visit log: 30 days" in text and "Operational logs: 30 days" in text


def test_revocation_record_holds_only_the_sub_and_a_timestamp(monkeypatch):
    # The privacy line says the record is an opaque ID and a time, pruned on write.
    # Pin that to the code that writes it.
    import time

    from astro_ai import revocation, storage

    now = int(time.time())
    stale_sub = "sub-stale"
    blobs = {revocation.KEY: {"revoked_before": {
        stale_sub: now - session.SIGNIN_MAX_AGE - 3600}}}

    def update_json(key, mutator, *, default=None, max_retries=5):
        blobs[key] = mutator(blobs.get(key, default))
        return blobs[key]

    monkeypatch.setattr(storage, "update_json", update_json)
    revocation.revoke("sub-1")

    written = blobs[revocation.KEY]
    assert set(written) == {"revoked_before"}
    assert set(written["revoked_before"]) == {"sub-1"}, "stale entry was not pruned"
    stamp = written["revoked_before"]["sub-1"]
    assert isinstance(stamp, int) and not isinstance(stamp, bool)
    assert abs(stamp - now) < 60


# ─── retired claims, everywhere they were found ────────────────────────────


@pytest.mark.parametrize("path", ["/privacy", "/kundli", "/hi/kundli"])
def test_retired_claims_are_gone(client, path):
    r = client.get(path)
    assert r.status_code == 200, path
    html = r.text
    for phrase in BANNED:
        assert phrase not in html, f"{path} still says {phrase!r}"


def test_signed_in_account_page_has_no_retired_claims(client):
    _signed_in(client)
    r = client.get("/account")
    assert r.status_code == 200
    for phrase in BANNED:
        assert phrase not in r.text, f"/account still says {phrase!r}"
    assert "stored in your account" in r.text


def test_kundli_faq_visible_text_and_json_ld_agree(client):
    """The FAQ answer lives once in a Jinja list and feeds both the visible
    <details> and the FAQPage JSON-LD; a hand-edit of one would leave search
    results quoting a claim the page no longer makes."""
    html = client.get("/kundli").text
    ld = re.search(r'"name": "Is my birth data stored anywhere\?".*?"text": "(.*?)"}}',
                   html, re.S)
    assert ld, "FAQPage JSON-LD lost the storage question"
    answer = ld.group(1)
    assert "signed cookie" in answer
    assert answer.encode().decode("unicode_escape") in html.replace("&#39;", "'")


# ─── admin views: both event shapes ────────────────────────────────────────


SENTINEL = "None"


def _new_kundli() -> dict:
    return {
        "ts": "2026-10-11T08:00:00+00:00", "type": "form_kundli", "email": "",
        "data": {"identity": "a3f91c2e" + "0" * 24, "lang": "hi",
                 "model": "gpt-oss-120b", "rashi_lagna": "Simha",
                 "rashi_moon": "Vrishabha", "rashi_sun": "Kanya",
                 "age_band": "30-39", "city": "Pune"},
    }


def _legacy_kundli() -> dict:
    return {
        "ts": "2026-10-01T08:00:00+00:00", "type": "form_kundli", "email": "",
        "data": {"name": "Priya", "birth_date": "1990-05-04",
                 "birth_time": "06:30", "birth_place": "Jaipur",
                 "lang": "en", "model": "gpt-oss-20b"},
    }


def _new_match() -> dict:
    return {
        "ts": "2026-10-11T09:00:00+00:00", "type": "form_matching", "email": "",
        "data": {"groom_key": "b7c1d2e3" + "0" * 24, "bride_key": "c8d2e3f4" + "0" * 24,
                 "total_score": "27/36", "verdict": "Excellent", "lang": "en",
                 "model": "gpt-oss-120b"},
    }


def _legacy_match() -> dict:
    return {
        "ts": "2026-10-01T09:00:00+00:00", "type": "form_matching", "email": "",
        "data": {"groom_name": "Arjun", "groom_dob": "1988-02-03",
                 "bride_name": "Meera", "bride_dob": "1990-09-10",
                 "total_score": "21/36", "verdict": "Good"},
    }


@pytest.fixture
def admin(client, monkeypatch):
    from astro_ai.main import app
    from astro_ai.routes.deps import require_admin

    app.dependency_overrides[require_admin] = lambda: None
    all_events = [_new_kundli(), _legacy_kundli(), _new_match(), _legacy_match()]

    def fake_recent(*, types=None, limit=100, days=7):
        return [e for e in all_events if types is None or e["type"] in types][:limit]

    monkeypatch.setattr(events, "recent", fake_recent)
    monkeypatch.setattr(events, "counts_by_type", lambda **k: {})
    yield client
    app.dependency_overrides.pop(require_admin, None)


def test_admin_activity_renders_both_event_shapes(admin):
    r = admin.get("/admin/activity")
    assert r.status_code == 200
    html = r.text
    # new shape: short key, rashi triple, age band, city
    assert "a3f91c2e" in html and "a3f91c2e0" not in html  # first 8 chars only
    assert "Simha / Vrishabha / Kanya" in html
    assert "30-39" in html and "Pune" in html
    assert "b7c1d2e3" in html and "c8d2e3f4" in html
    # legacy shape still readable
    assert "Priya" in html and "1990-05-04 06:30" in html and "Jaipur" in html
    assert "Arjun" in html and "Meera" in html


def test_admin_activity_has_no_blank_or_sentinel_cells(admin):
    html = admin.get("/admin/activity").text
    cells = re.findall(r"<td[^>]*>(.*?)</td>", html, re.S)
    assert cells
    for cell in cells:
        inner = _text(cell).strip()
        assert inner, f"blank cell: {cell!r}"
        assert inner != SENTINEL and "undefined" not in inner.lower(), cell


def test_admin_dashboard_renders_both_event_shapes(admin, monkeypatch):
    r = admin.get("/admin")
    assert r.status_code == 200
    text = _text(r.text)
    assert "a3f91c2e" in text and "Simha / Vrishabha / Kanya" in text
    assert "b7c1d2e3 × c8d2e3f4" in text
    assert "Priya · 1990-05-04 · Jaipur" in text
    assert "Arjun × Meera" in text
    assert "(anon)" not in text
    assert "· None" not in text and "None ·" not in text


# ─── disclosures the PII sweep allows (#819) ───────────────────────────────
# scripts/verify_pii_egress.py POLICY lets a PII class reach a sink; a visitor
# can only be told about it if /privacy says so. Each assertion below pins one
# allowance to the sentence that discloses it, on the RENDERED page.


def test_privacy_page_names_the_geocoder_and_what_it_receives(client):
    text = _text(client.get("/privacy").text)
    assert text.count("Nominatim") >= 2, "the geocoder is named in the card and the vendor list"
    assert "Only that text is sent, never your name, birth date, birth time, email or question" in text


def test_privacy_page_says_a_signed_in_question_is_kept_in_the_account(client):
    text = _text(client.get("/privacy").text)
    assert "saved in your account's reading history" in text
    # the number in the copy must be the number the code enforces
    from astro_ai import users
    assert f"keeps your {users.MAX_READINGS_PER_USER} most recent readings" in text


def test_privacy_page_says_email_can_reach_the_operational_logs(client):
    text = _text(client.get("/privacy").text)
    ops = text[text.index("Operational logs:"):]
    assert "can include your email address" in ops[:500]
    # #908: a failed place lookup no longer logs the place (routes/deps.py panchang
    # strip logs its length), so the page must not claim it does -- that clause was
    # true under PR #909 and is false now. What the web server's request log DOES
    # hold is the page address, and the question rides in /ask?q=.
    assert "place name" not in ops[:1400]
    assert "request log records the page address" in ops[:1400]
    assert "/ask?q=" in ops[:1400]
    assert "/panchang?city=" in ops[:1400]
    assert "does not write your birth details" not in text
    assert "unsubscribe link" in ops[:500]
