"""#1723 -- `/admin/readings`: one stored natal reading and its verdict, by birth data.

The route is read-only and free: one GCS GET, no LLM call, no write. The tests that
matter most are the key-parity one (a reading the PUBLIC path wrote is found by the
admin form, so a drift in the key shows here) and the escape one (the stored text is
LLM output and the model is told to use the visitor's name).
"""
from __future__ import annotations

import os
import re

import pytest

FILLER = "The chart favours patient, deliberate work this season. "
TITLES = ["Personality", "Career", "Wealth", "Relationships", "Health", "Dasha", "Guidance"]
# The `saved_chart` defaults: the form must be given the SAME strings.
CHART = {"birth_date": "1990-04-12", "birth_time": "14:35", "birth_place": "Mumbai, India"}
BAD_INPUT_MSG = "no field may be longer than 200 characters"


def _seven(extra: str = "") -> str:
    return "\n\n".join(f"## {t}\n{FILLER * 4}{extra if i == 0 else ''}"
                       for i, t in enumerate(TITLES)) + "\n"


@pytest.fixture
def fake_gcs(monkeypatch):
    """In-memory bucket with call counters, patched on `astro_ai.storage` itself
    (copied from tests/test_natal_durable_cache.py, where it is file-local)."""
    from astro_ai import storage

    blobs: dict[str, str] = {}
    counts = {"get": 0, "put": 0}

    def _get(key: str):
        counts["get"] += 1
        return blobs.get(key)

    def _put(key: str, value: str, **kw) -> bool:
        counts["put"] += 1
        blobs[key] = value
        return True

    monkeypatch.setattr(storage, "get", _get)
    monkeypatch.setattr(storage, "put", _put)
    return {"blobs": blobs, "counts": counts}


def _auth():
    from astro_ai.routes import deps
    return ("admin", os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK))


def _form(name="Test Seeker", lang="en", **over):
    return {"name": name, "lang": lang, **CHART, **over}


def _post(client, data, auth=True):
    return client.post("/admin/readings", data=data, auth=_auth() if auth else None)


def _put_blob(fake_gcs, text, *, name="Test Seeker", lang="en"):
    """Write `text` where the public path would, by the same helper it uses."""
    from astro_ai.llm import BirthDetails
    from astro_ai.routes.kundli import _natal_cache_keys

    d = BirthDetails(name=name.strip(), **CHART)
    fake_gcs["blobs"][_natal_cache_keys(d, lang=lang)[1]] = text


def test_without_credentials_get_and_post_are_401(client, fake_gcs):
    g = client.get("/admin/readings")
    p = _post(client, {}, auth=False)  # an empty body: auth must run before validation
    assert g.status_code == 401 and p.status_code == 401
    assert g.headers["www-authenticate"] == p.headers["www-authenticate"] == 'Basic realm="Bhagya admin"'
    assert fake_gcs["counts"]["get"] == 0


def test_a_reading_written_by_the_public_path_is_found_by_the_admin_form(
        client, saved_chart, stub_llm, fake_gcs, monkeypatch):
    from astro_ai import events

    recorded = []
    real = events.record
    monkeypatch.setattr(events, "record", lambda **kw: (recorded.append(kw), real(**kw))[1])
    calls = stub_llm(_seven)
    saved_chart()
    assert client.get("/kundli").status_code == 200
    (ev,) = [e for e in recorded if e["type"] == "form_kundli"]
    assert fake_gcs["blobs"], "the public path wrote no blob, so there is nothing to find"
    before_llm, before_put = calls["n"], fake_gcs["counts"]["put"]

    r = _post(client, _form())
    assert r.status_code == 200
    for title in TITLES:
        assert title in r.text
    assert ev["data"]["identity"][:8] in r.text  # the alert's key, so the page links back to it
    assert calls["n"] == before_llm, "the admin lookup made an LLM call"
    assert fake_gcs["counts"]["put"] == before_put, "the admin lookup wrote to the bucket"


def test_the_name_is_part_of_the_key(client, fake_gcs):
    _put_blob(fake_gcs, _seven(), name="Anita")
    assert "Personality" in _post(client, _form(name="Anita")).text
    other = _post(client, _form(name="Bharat"))
    assert other.status_code == 200 and "Personality" not in other.text
    assert "No stored reading" in other.text
    # whitespace around the name is stripped, as POST /reading strips it
    assert "Personality" in _post(client, _form(name="  Anita  ")).text
    # a blank name is its own key, not "any name"
    assert "No stored reading" in _post(client, _form(name="")).text


def test_the_verdict_names_kinds_and_ignores_the_seekers_name(client, fake_gcs):
    # 3 planets, 1 house number, 2 banned words; the seeker is called Meena, a sign name,
    # and addressed by it in the text -- which must not count as a sign hit.
    body = ("## Personality\n" + FILLER * 5
            + "Saturn, Mars and Venus shape this. The 7th house matters. "
              "Navigate and unlock it, Meena.\n\n## Career\n" + FILLER * 5)
    _put_blob(fake_gcs, body, name="Meena")
    r = _post(client, _form(name="Meena"))
    assert r.status_code == 200
    assert ">Fail</strong>" in r.text and ">Pass</strong>" not in r.text
    assert "2 of 7 sections" in r.text
    rows = dict(re.findall(r'<td class="py-1.5 pr-3 text-bhagya-ink">(\w+)</td>\s*'
                           r'<td class="py-1.5 text-bhagya-ink tabular-nums">(\d+)</td>', r.text))
    assert rows == {"planet": "3", "house_number": "1", "banned_word": "2"}, rows


def test_a_clean_seven_section_reading_passes(client, fake_gcs):
    _put_blob(fake_gcs, _seven())
    r = _post(client, _form())
    assert ">Pass</strong>" in r.text and ">Fail</strong>" not in r.text
    assert "7 of 7 sections" in r.text
    assert "<th class=\"pb-1.5\">Count</th>" not in r.text  # no banned-kind table when there are none


def test_hindi_is_not_rated(client, fake_gcs):
    _put_blob(fake_gcs, _seven(), lang="hi")
    r = _post(client, _form(lang="hi"))
    assert r.status_code == 200 and "Not rated" in r.text
    assert ">Pass</strong>" not in r.text and ">Fail</strong>" not in r.text
    assert not re.search(r"\d+ words", r.text)


def test_stored_script_tag_is_escaped(client, fake_gcs):
    evil = "<script>alert(1)</script>"
    _put_blob(fake_gcs, _seven(evil), name=evil)
    r = _post(client, _form(name=evil))
    assert r.status_code == 200
    assert "&lt;script&gt;" in r.text
    assert "<script>alert" not in r.text


def test_bad_input_degrades_never_422_or_5xx(client, fake_gcs):
    cases = [
        _form(birth_place="   "),
        _form(lang="../x"),
        _form(lang=""),
        _form(name="n" * 201),
        _form(birth_place="zq7xmarker" + "p" * 200),
        {},
        {"name": "zq7xmarker"},
    ]
    for data in cases:
        r = _post(client, data)
        assert r.status_code == 400, data
        assert BAD_INPUT_MSG in r.text
        assert "zq7xmarker" not in r.text and "../x" not in r.text
    assert fake_gcs["counts"]["get"] == 0


def test_the_response_is_not_cacheable_or_indexable(client, fake_gcs):
    _put_blob(fake_gcs, _seven())
    for r in (client.get("/admin/readings", auth=_auth()), _post(client, _form())):
        assert "no-store" in r.headers["cache-control"]
        assert '<meta name="robots" content="noindex, nofollow">' in r.text


def test_no_birth_data_in_a_url(client, fake_gcs):
    from astro_ai.routes.admin import router

    r = client.get("/admin/readings?birth_date=1990-04-12&birth_place=Mumbai", auth=_auth())
    assert r.status_code == 200
    # base.html has its own POST language form, so pin the lookup form by its action.
    assert re.search(r'<form[^>]*method="post"[^>]*action="/admin/readings"', r.text)
    assert not any("birth_" in h for h in re.findall(r'href="([^"]*)"', r.text))
    assert "1990-04-12" not in r.text and fake_gcs["counts"]["get"] == 0
    # app.routes is lazy since FastAPI 0.138 (main.py), so ask the router itself.
    methods = {m for rt in router.routes if getattr(rt, "path", "") == "/admin/readings"
               for m in rt.methods}
    assert methods == {"GET", "POST"}


def test_not_found_is_200_with_the_three_causes(client, fake_gcs):
    from astro_ai.routes import llm_support

    llm_support._DURABLE_MISSES.clear()
    r = _post(client, _form())
    assert r.status_code == 200
    for cause in ("typed differently", "earlier prompt version", "bucket could not be reached"):
        assert cause in r.text
    assert fake_gcs["counts"]["get"] == 1
    # A probe must not teach the live instance to skip the bucket for this key.
    assert not llm_support._DURABLE_MISSES
