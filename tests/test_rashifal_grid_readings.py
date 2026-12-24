"""The day's 12 readings reach the HTML of /rashifal and /hi/rashifal (#2163).

Backend half: `derive_all_readings` and the context `rashifal()` hands the template.
The defect was a Hindi hub, 3,753 Google impressions in 28 days, that held 0 of the
12 readings -- they loaded only after a tap. What can quietly go wrong is a sign
served another sign's text, a body the single route's own gate would refuse, a page
view that reaches the LLM on a missing day, or a missing day that turns the hub
into a 500.

Hermetic: storage is an in-memory dict, the LLM is a counter (`stub_llm`, conftest).
`gcs`, `seed` and `exhausted` are copied from test_rashifal_derived.py because tests/
is not a package.

TEMPLATE-DEPENDENT assertions (12 `<a href>`, `मेष राशि` before `वृषभ राशि`, no
"Reading today", escaping in the served HTML, English block, `पढ़ाई देखें` gone)
belong to the frontend dispatch (step 2 of the #2163 plan) and are not here yet.
"""
from __future__ import annotations

import pytest

NAMES = [
    "Aries / Mesha", "Taurus / Vrishabha", "Gemini / Mithuna", "Cancer / Karka",
    "Leo / Simha", "Virgo / Kanya", "Libra / Tula", "Scorpio / Vrishchika",
    "Sagittarius / Dhanu", "Capricorn / Makara", "Aquarius / Kumbha", "Pisces / Meena",
]
SLUGS = [n.split(" / ")[0].lower() for n in NAMES]
# The 12 Devanagari names the repo itself commits to (i18n.py `rashi_name_*`).
HINDI = ["मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला",
         "वृश्चिक", "धनु", "मकर", "कुम्भ", "मीन"]
_FILLER = "A steady day for measured work. " * 12          # ~384 chars, over the 300 floor
_HI_FILLER = "आज का दिन शुभ है। " * 40


def _marker(i: int) -> str:
    return f"MARKER{SLUGS[i].upper()}END"


def _body(i: int, filler: str = _FILLER, two_paragraphs: bool = True) -> str:
    sep = "\n\n" if two_paragraphs else " "
    return f"{_marker(i)} {filler}{sep}Work: steady. Money: careful."


def _combined(headings=NAMES, skip: int | None = None, filler: str = _FILLER) -> str:
    return "\n\n".join(f"## {h}\n{_body(i, filler)}" for i, h in enumerate(headings) if i != skip)


@pytest.fixture
def exhausted(stub_llm):
    """Every provider rate-limited: any live call raises (and is counted)."""
    from astro_ai.providers import AllProvidersExhausted

    def _boom(_n):
        raise AllProvidersExhausted("All 2 provider(s) in chain failed.")

    return stub_llm(_boom)


@pytest.fixture
def gcs(monkeypatch):
    from astro_ai import storage

    class Bucket:
        blobs: dict[str, str] = {}
        gets: list[str] = []

    b = Bucket()
    b.blobs, b.gets = {}, []

    def get(key):
        b.gets.append(key)
        return b.blobs.get(key)

    monkeypatch.setattr(storage, "get", get)
    monkeypatch.setattr(storage, "put", lambda key, value, **_k: b.blobs.__setitem__(key, value) or True)
    return b


@pytest.fixture
def seed(gcs, today_iso):
    from astro_ai.rashifal_derive import combined_keys

    def _seed(text, lang="en"):
        gcs.blobs[combined_keys(lang, today_iso)[1]] = text

    return _seed


@pytest.fixture
def ctx(monkeypatch):
    """The context dicts `rashifal()` passes to the template, newest last."""
    from astro_ai.routes import rashifal as route

    seen: list[dict] = []
    real = route.templates.TemplateResponse

    def spy(request, name, context=None, *a, **k):
        if name == "rashifal_grid.html":
            seen.append(context)
        return real(request, name, context, *a, **k)

    monkeypatch.setattr(route.templates, "TemplateResponse", spy)
    return seen


# --- derive_all_readings ------------------------------------------------------

def test_derive_all_returns_twelve_readings_each_its_own(exhausted, seed, today_iso):
    from astro_ai.rashifal_derive import derive_all_readings

    seed(_combined())
    got = derive_all_readings("en", today_iso)

    assert sorted(got) == list(range(12))
    for i, body in got.items():
        assert _marker(i) in body
        assert not [j for j in range(12) if j != i and _marker(j) in body], f"sign {i} carries another's text"
    assert exhausted["n"] == 0


def test_derive_all_reads_the_day_once_not_twelve_times(exhausted, seed, gcs, today_iso):
    """The reason it is not twelve `derive_single_reading` calls."""
    from astro_ai.rashifal_derive import derive_all_readings

    seed(_combined())
    derive_all_readings("en", today_iso)

    assert len(gcs.gets) == 1


def test_derive_all_matches_all_twelve_devanagari_headings(exhausted, seed, today_iso):
    """ASSUMED FORMAT (see rashifal_derive._DEVANAGARI_NAMES): headings are the bare
    i18n.py Devanagari names. The nightly job only publishes a day whose 12 headings
    all attribute through `sections_by_rashi`, the function used here."""
    from astro_ai.rashifal_derive import derive_all_readings

    seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")
    got = derive_all_readings("hi", today_iso)

    assert sorted(got) == list(range(12))
    assert all(_marker(i) in got[i] for i in range(12))


def test_derive_all_skips_a_missing_sign_and_never_fills_it(exhausted, seed, today_iso):
    """No Pisces section. `min` (a Pisces token) is a substring of "Gemini / Mithuna"."""
    from astro_ai.rashifal_derive import derive_all_readings

    seed(_combined(skip=11))
    got = derive_all_readings("en", today_iso)

    assert sorted(got) == list(range(11))
    assert 11 not in got
    assert not any(_marker(11) in b for b in got.values())


def test_derive_all_drops_a_body_the_single_gate_would_refuse(exhausted, seed, today_iso):
    """Same `rashifal_single` gate as the single route, or the hub serves text that
    page would discard and regenerate."""
    from astro_ai.rashifal_derive import derive_all_readings

    text = _combined().replace(_FILLER, "short. ", 1)             # Aries now far under the floor
    seed(text)
    got = derive_all_readings("en", today_iso)

    assert 0 not in got and len(got) == 11


def test_derive_all_with_no_day_is_empty_and_calls_no_llm(exhausted, gcs, today_iso):
    from astro_ai.rashifal_derive import derive_all_readings

    assert derive_all_readings("en", today_iso) == {}
    assert exhausted["n"] == 0


def test_derive_all_never_raises(monkeypatch, today_iso):
    from astro_ai import rashifal_derive

    def boom(*_a, **_k):
        raise RuntimeError("bucket exploded")

    monkeypatch.setattr(rashifal_derive, "_combined_text", boom)

    assert rashifal_derive.derive_all_readings("en", today_iso) == {}


def test_derive_all_does_not_write_the_per_sign_cache(exhausted, seed, today_iso):
    """Read-only: the sign pages write `rashifal_single` on their own first view."""
    from astro_ai import daily_cache
    from astro_ai.rashifal_derive import derive_all_readings

    seed(_combined())
    derive_all_readings("en", today_iso)

    assert all(daily_cache.get("rashifal_single", s, today_iso) is None for s in SLUGS)


# --- the route's context ------------------------------------------------------

def test_grid_context_has_twelve_readings_in_classical_order(client, exhausted, seed, ctx):
    seed(_combined())

    r = client.get("/rashifal")

    assert r.status_code == 200
    readings = ctx[-1]["readings"]
    assert [x["slug"] for x in readings] == SLUGS
    assert [x["href"] for x in readings] == [f"/rashifal/{s}" for s in SLUGS]
    assert [x["heading"] for x in readings][:2] == ["Aries", "Taurus"]
    for i, x in enumerate(readings):
        assert _marker(i) in x["opening"] + x["rest"]
    assert exhausted["n"] == 0


def test_hi_grid_context_has_hindi_names_and_hi_links(client, exhausted, seed, ctx):
    seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")

    r = client.get("/hi/rashifal")

    assert r.status_code == 200
    readings = ctx[-1]["readings"]
    assert [x["heading"] for x in readings] == HINDI
    assert [x["href"] for x in readings] == [f"/hi/rashifal/{s}" for s in SLUGS]
    assert exhausted["n"] == 0


def test_a_reading_is_split_on_its_first_blank_line(client, exhausted, seed, ctx):
    seed(_combined())

    client.get("/rashifal")

    first = ctx[-1]["readings"][0]
    assert first["opening"].startswith(_marker(0)) and "\n\n" not in first["opening"]
    assert first["rest"] == "Work: steady. Money: careful."


def test_a_one_paragraph_reading_has_an_empty_rest(client, exhausted, seed, ctx):
    text = "\n\n".join(f"## {h}\n{_body(i, two_paragraphs=False)}" for i, h in enumerate(NAMES))
    seed(text)

    client.get("/rashifal")

    assert all(x["rest"] == "" and x["opening"] for x in ctx[-1]["readings"])


def test_a_missing_sign_is_skipped_in_the_context(client, exhausted, seed, ctx):
    seed(_combined(skip=11))

    client.get("/rashifal")

    readings = ctx[-1]["readings"]
    assert [x["slug"] for x in readings] == SLUGS[:11]
    assert not any(_marker(2) in x["opening"] + x["rest"] for x in readings if x["slug"] == "pisces")


@pytest.mark.parametrize("path", ["/rashifal", "/hi/rashifal"])
def test_missing_day_serves_the_cards_200_and_calls_no_llm(client, exhausted, gcs, ctx, path):
    r = client.get(path)

    assert r.status_code == 200
    assert not ctx[-1]["readings"]
    assert r.text.count("hx-get=") >= 12, "the cards must still be served"
    assert exhausted["n"] == 0, "a page view must never reach the LLM"


def test_a_failing_derive_does_not_break_the_page(client, exhausted, monkeypatch, ctx):
    from astro_ai.routes import rashifal as route

    monkeypatch.setattr(route, "derive_all_readings", lambda *_a: {})

    assert client.get("/rashifal").status_code == 200
    assert not ctx[-1]["readings"]
