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

The template half (12 `<a href>`, `मेष राशि` before `वृषभ राशि`, no "Reading today",
escaping in the served HTML, the English block, `पढ़ाई देखें` gone, Hindi card faces
without English) is the last section of this file.
"""
from __future__ import annotations

import re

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
    return f"{_marker(i)} {filler}{sep}" + ("काम: सामान्य। पैसा: संभलकर।" if filler is _HI_FILLER
                                            else "Work: steady. Money: careful.")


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
    assert r.text.count('class="rashi-card"') == 12, "the cards must still be served"
    assert exhausted["n"] == 0, "a page view must never reach the LLM"


def test_a_failing_derive_does_not_break_the_page(client, exhausted, monkeypatch, ctx):
    from astro_ai.routes import rashifal as route

    monkeypatch.setattr(route, "derive_all_readings", lambda *_a: {})

    assert client.get("/rashifal").status_code == 200
    assert not ctx[-1]["readings"]


# --- the template -------------------------------------------------------------

def _main(html: str) -> str:
    m = re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S | re.I)
    assert m, "no <main>"
    return m.group(1)


def _articles(html: str) -> dict[str, str]:
    return {m.group(1): m.group(2)
            for m in re.finditer(r'<article id="([a-z]+)"[^>]*>(.*?)</article>', html, re.S)}


def _visible_text(fragment: str) -> str:
    fragment = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment)).strip()


def test_hi_grid_serves_twelve_linked_hindi_readings_in_order(client, exhausted, seed):
    seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")

    r = client.get("/hi/rashifal")

    assert r.status_code == 200
    main = _main(r.text)
    for s in SLUGS:
        assert f'<a href="/hi/rashifal/{s}"' in main
    heads = [f"{h} राशि" for h in HINDI]
    pos = [main.index(f">{h}</a>") for h in heads]
    assert pos == sorted(pos), "headings are not in classical order"
    assert "Reading today" not in r.text
    assert exhausted["n"] == 0


def test_each_marker_sits_in_its_own_sign_article(client, exhausted, seed):
    seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")

    arts = _articles(client.get("/hi/rashifal").text)

    assert list(arts) == SLUGS
    for i, slug in enumerate(SLUGS):
        assert _marker(i) in arts[slug]
        assert not [j for j in range(12) if j != i and _marker(j) in arts[slug]]


def test_opening_is_visible_and_the_rest_is_in_the_html_inside_details(client, exhausted, seed):
    seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")

    art = _articles(client.get("/hi/rashifal").text)["aries"]

    before, _, inside = art.partition("<details")
    assert _marker(0) in before, "the opening must not be inside <details>"
    assert "काम: सामान्य। पैसा: संभलकर।" in inside, "the rest must be in the HTML"
    assert "पूरा पढ़ें" in inside
    assert 'open' not in art.split(">", 1)[0]


def test_a_one_paragraph_reading_renders_no_details(client, exhausted, seed):
    text = "\n\n".join(f"## {h}\n{_body(i, two_paragraphs=False)}" for i, h in enumerate(NAMES))
    seed(text)

    html = client.get("/rashifal").text

    assert len(_articles(html)) == 12
    assert "<details" not in _main(html)


@pytest.mark.parametrize("path", ["/rashifal", "/hi/rashifal"])
def test_missing_day_renders_cards_and_no_readings_block(client, exhausted, gcs, path):
    html = client.get(path).text

    assert html.count('class="rashi-card"') == 12
    assert "<article" not in _main(html)
    assert "rashifal-readings-heading" not in html
    assert "Reading today" not in html


def test_one_missing_sign_is_absent_from_the_page_not_filled(client, exhausted, seed):
    seed(_combined(skip=11))

    arts = _articles(client.get("/rashifal").text)

    assert list(arts) == SLUGS[:11]
    assert not any(_marker(11) in a for a in arts.values())


def test_a_reading_is_escaped_in_the_served_html(client, exhausted, seed):
    evil = "<script>alert(1)</script>"
    text = _combined().replace(_marker(0), _marker(0) + evil, 1).replace("Work: steady.", "Work: <b>x</b>", 1)
    seed(text)

    html = client.get("/rashifal").text

    assert evil not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "<b>x</b>" not in _articles(html)["aries"]


def test_en_grid_gets_the_same_block_with_english_headings(client, exhausted, seed):
    seed(_combined())

    html = client.get("/rashifal").text

    arts = _articles(html)
    assert list(arts) == SLUGS
    assert '<a href="/rashifal/aries"' in arts["aries"] and ">Aries Rashifal</a>" in arts["aries"]
    assert "Read the rest" in arts["aries"]


@pytest.mark.parametrize("with_day", [False, True])
def test_hi_meta_and_intro_never_say_padhai_dekhen(client, exhausted, seed, with_day):
    """Parametrized, not looped: a miss is remembered for 30s, so a second fetch in
    one test would still see the miss."""
    if with_day:
        seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")
    html = client.get("/hi/rashifal").text
    assert "पढ़ाई" not in html
    meta = re.search(r'name="description" content="([^"]*)"', html).group(1)
    assert ("आज का भविष्यफल एक ही पन्ने पर" in meta) is with_day, meta


@pytest.mark.parametrize("with_day", [False, True])
def test_hi_title_and_meta_carry_the_latin_name_once_en_does_not(client, exhausted, seed, with_day):
    """#2345: 6,827 of 7,537 query-visible impressions on the Hindi hub were Latin-script
    ("aaj ka rashifal") at position 18-28, and neither the title nor the description
    held a Latin form. One each, once; the H1 stays Devanagari; English is untouched."""
    if with_day:
        seed(_combined(headings=HINDI, filler=_HI_FILLER), lang="hi")
    # English first: a /hi/ visit sets the language cookie, which the same client would
    # then send to /rashifal.
    en = client.get("/rashifal").text
    assert "Aaj Ka" not in en
    html = client.get("/hi/rashifal").text
    prefix = "आज का राशिफल (Aaj Ka Rashifal) — "
    title = re.search(r"<title>([^<]*)</title>", html).group(1).strip()
    meta = re.search(r'name="description" content="([^"]*)"', html).group(1)
    h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S).group(1)).strip()
    assert title.startswith(prefix), title
    assert meta.startswith(prefix), meta
    assert title.count("Aaj Ka Rashifal") == 1, title
    assert meta.count("Aaj Ka Rashifal") == 1, meta
    assert h1 == "आज का राशिफल", h1
    assert 50 <= len(meta) <= 160, len(meta)


def test_hi_card_faces_and_placeholder_have_no_english(client, exhausted, gcs):
    """The placeholder went on 2026-12-28, when a card became a link; the test keeps its name."""
    html = client.get("/hi/rashifal").text

    text = _visible_text(_main(html))
    assert "Reading today" not in text and "Mesha" not in text and "Aries" not in text
    assert "मेष" in text
    assert not re.findall(r"[A-Za-z]{3,}", text), re.findall(r"[A-Za-z]{3,}", text)[:5]


def test_en_card_faces_keep_the_english_and_sanskrit_names(client, exhausted, gcs):
    text = _visible_text(_main(client.get("/rashifal").text))

    assert "Aries" in text and "Mesha" in text
