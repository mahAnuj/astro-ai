"""On a Hindi page the home page, the footer, the phone's bottom bar and the birth form are in Hindi (owner, 2026-12-26).

The owner's words, to the offer to put exactly those into Hindi: "Yes, fix the Hindi pages". Until then a reader who had chosen
Hindi met an English headline, form and footer, and the bottom bar's Rashifal tab opened the English daily page.

The sweep reads the RENDERED page: every visible string and every alt, title, aria-label and placeholder inside the parts named
here must hold no English word outside a short list of names. `test_i18n_symmetry.py` cannot see these strings, because they sit
in the templates. Nothing here calls a model.
"""
from __future__ import annotations

import html
import re
from datetime import date

import pytest

from astro_ai import chart
from astro_ai.i18n import panchang_name, translate

# English on a Hindi page by design: the brand, our mail address, and the planet initials in the sample chart's drawing.
NAMES = re.compile(r"Shubh Bhagya|contact@shubhagya\.com|\b(?:La|Mo|Su)\b")
REAL_GEOCODE = chart.geocode_place   # bound at import, before the suite's stub replaces the name (tests/conftest.py)
BIRTH = {"name": "", "birth_date": "1990-04-15", "birth_time": "07:30", "birth_place": "New Delhi"}


def _part(page: str, start: str, end: str) -> str:
    assert page.count(start) == 1, (start, page.count(start))
    return page.split(start, 1)[1].split(end, 1)[0]


def _english(fragment: str) -> list[str]:
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment.replace("<wbr>", ""), flags=re.S)   # <wbr> is a place to break, inside one word
    said = re.findall(r'\b(?:alt|title|aria-label|placeholder)="([^"]*)"', body)
    said += re.sub(r"<[^>]+>", "\n", body).split("\n")
    said = [NAMES.sub(" ", html.unescape(s)).strip() for s in said]
    return [s for s in said if re.search(r"[A-Za-z]{2,}", s)]


def _main(page: str) -> str:
    return _part(page, '<main id="main-content">', "</main>")


def _footer(page: str) -> str:
    return _part(page, "<footer", "</footer>").split(">", 1)[1]


def _bar(page: str) -> str:
    return _part(page, '<nav id="mobile-tab-bar"', "</nav>").split(">", 1)[1]


def _get(client, path: str) -> str:
    r = client.get(path)
    assert r.status_code == 200, (path, r.status_code)
    return r.text


@pytest.mark.parametrize("path", ["/?lang=hi", "/?lang=hi&needs_chart=ask", "/?lang=hi&needs_chart=dasha"])
def test_the_hindi_home_page_has_no_english_left_in_it(client, path):
    page = _get(client, path)
    assert _english(_main(page)) == []
    for said in ("आपकी जन्म कुंडली,", "अपना जन्म विवरण भरें", "मेरी मुफ्त कुंडली तुरंत बनाएँ", "अपनी कुंडली से डरें नहीं।"):
        assert said in page, said


def test_a_hindi_reader_with_saved_charts_gets_the_chart_list_in_hindi(client):
    for place in ("New Delhi", "Pune"):
        r = client.post("/reading", data={**BIRTH, "birth_place": place}, follow_redirects=False)
        assert r.status_code == 303
    main = _main(_get(client, "/?lang=hi"))
    left = [s for s in _english(main) if not re.search(r"New Delhi|Pune", s)]   # the places as the reader typed them
    assert left == []
    assert "2 सहेजी हुई कुंडलियाँ" in main and main.count("return confirm('यह सहेजी हुई कुंडली हटाएँ?');") == 2


@pytest.mark.parametrize("path", ["/?lang=hi", "/hi/rashifal", "/hi/rashifal/2027", "/panchang?lang=hi", "/learn/?lang=hi"])
def test_the_footer_and_the_bottom_bar_are_in_hindi_on_every_hindi_page(client, path):
    page = _get(client, path)
    assert _english(_footer(page)) == [] and _english(_bar(page)) == []
    assert "Quick navigation" not in page
    assert [re.sub(r"<[^>]+>|\s", "", a) for a in re.findall(r"<a .*?</a>", _bar(page), re.S)] == [
        "आज", "मेरीकुंडली", "विवाह", "पूछें", "सीखें"]


@pytest.mark.parametrize("path,daily", [("/?lang=hi", "/hi/rashifal"), ("/hi/rashifal/2027", "/hi/rashifal"), ("/", "/rashifal")])
def test_the_rashifal_links_open_the_daily_page_in_the_readers_language(client, path, daily):
    page = _get(client, path)
    other = {"/hi/rashifal": "/rashifal", "/rashifal": "/hi/rashifal"}[daily]
    for part in (_bar(page), _footer(page)):
        hrefs = re.findall(r'href="([^"]*)"', part)
        assert daily in hrefs and other not in hrefs, (path, hrefs)


def test_the_rashifal_tab_is_the_current_one_on_the_hindi_daily_page(client):
    for path, current in (("/hi/rashifal", ["/hi/rashifal"]), ("/rashifal", ["/rashifal"]), ("/?lang=hi", [])):
        client.cookies.clear()   # each address as a new visitor: a Hindi page keeps its reader in Hindi (test_hindi_stays_on.py)
        tabs = re.findall(r'<a href="([^"]*)"([^>]*)>', _bar(_get(client, path)))
        assert len(tabs) == 5
        assert [href for href, rest in tabs if 'aria-current="page"' in rest] == current, path


def test_the_hindi_home_cards_open_the_hindi_pages_where_one_exists(client, monkeypatch):
    from astro_ai.routes import deps

    class _Dec2026(date):
        @classmethod
        def today(cls):
            return cls(2026, 12, 26)

    monkeypatch.setattr(deps, "date", _Dec2026)
    cards = re.findall(r'<a href="([^"]*)"\s+class="group flex flex-col gap-3 bg-bhagya-white ', _main(_get(client, "/?lang=hi")))
    assert len(cards) == 9
    assert [c for c in cards if "/rashifal" in c] == ["/hi/rashifal", "/hi/rashifal/2027"]


def test_the_form_is_the_same_form_in_both_languages(client):
    """Only the words differ: the fields, their names and types, where it posts and what is required."""
    def fields(page):
        form = _part(page, 'id="kundli-form"', "</form>")
        return [sorted((k, v) for k, v in re.findall(r'\b(type|name|maxlength|autocomplete)="([^"]*)"', tag)) + [" required" in tag]
                for tag in re.findall(r"<(?:input|button)\b[^>]*>", form)]

    en, hi = _get(client, "/"), _get(client, "/?lang=hi")
    assert len(fields(en)) == 5 and fields(en) == fields(hi)
    assert hi.count('<form method="post" action="/reading" id="kundli-form" data-tool="kundli"') == 1


def _fail_with(monkeypatch, **kw):
    from astro_ai.routes import kundli

    def boom(*_a, **_k):
        raise chart.ChartError("Couldn't find the place 'Xyzzy'. Try again.", **kw)

    monkeypatch.setattr(kundli, "compute_chart", boom)
    monkeypatch.setattr(kundli, "_fire_error_alert", lambda *a, **k: None)


@pytest.mark.parametrize("kind,says", [
    ("place", "&#39;Xyzzy&#39; नाम की जगह नहीं मिली।"), ("lookup", "अभी खोजी नहीं जा सकी"),
    ("timezone", "समय क्षेत्र तय नहीं हो सका"), ("datetime", "जन्म तिथि या जन्म समय समझ में नहीं आया")])
def test_a_birth_form_error_is_in_hindi(client, monkeypatch, kind, says):
    _fail_with(monkeypatch, kind=kind, place="Xyzzy")
    r = client.post("/reading?lang=hi", data=BIRTH)
    assert r.status_code == 400
    main = _part(r.text, '<main id="main-content"', "</main>").split(">", 1)[1]
    assert says in main and "कुंडली की गणना नहीं हो सकी" in main
    assert [s for s in _english(main) if "Xyzzy" not in s and "'Mumbai" not in s] == []


def test_an_english_reader_keeps_the_error_text_there_was(client, monkeypatch):
    _fail_with(monkeypatch, kind="place", place="Xyzzy")
    r = client.post("/reading", data=BIRTH)
    assert r.status_code == 400
    assert "Couldn&#39;t compute the chart" in r.text and "Couldn&#39;t find the place &#39;Xyzzy&#39;. Try again." in r.text


@pytest.mark.parametrize("lookup,kind", [(None, "place"), (OSError("timed out"), "lookup")])
def test_the_place_lookup_says_which_failure_it_was(monkeypatch, lookup, kind):
    """The real `geocode_place` below the suite's stub: "no such place" and "the service did not answer" are two sentences."""
    from types import SimpleNamespace

    def geocode(*_a, **_k):
        if isinstance(lookup, Exception):
            raise lookup
        return lookup

    monkeypatch.setattr(chart, "_geocoder", lambda: SimpleNamespace(geocode=geocode))
    with pytest.raises(chart.ChartError) as err:
        REAL_GEOCODE("Xyzzy")
    assert (err.value.kind, err.value.place) == (kind, "Xyzzy") and "Xyzzy" in str(err.value)


def test_every_name_in_the_top_strip_has_a_hindi_form():
    """Read from the tables the strip is computed from, so a name added there without a Hindi form fails here."""
    names = [row[0] for row in chart._WEEKDAY_LORDS.values()] + ["Shukla", "Krishna", "Mumbai"]
    names += [*chart._TITHI_NAMES, *chart.NAKSHATRAS, *(r.split(" ")[0] for r in chart.RASHIS)]
    for name in names:
        assert panchang_name(name, "en") == name
        assert not re.search(r"[A-Za-z]", panchang_name(name, "hi")), name
    assert len({panchang_name(n, "hi") for n in set(names)}) == len(set(names)), "two names share one Hindi form"
    assert panchang_name("Pune", "hi") == "Pune", "a reader's own city stays as they typed it"


def test_the_top_strip_is_in_hindi(client):
    strip = _part(_get(client, "/?lang=hi"), 'aria-label="आज का पंचांग">', "</section>")
    assert _english(strip) == [] and "मुंबई" in strip


def test_hindi_letters_are_not_spaced_apart(client):
    page = _get(client, "/?lang=hi")
    assert 'html[lang="hi"] [class*="tracking-"]:not([lang="sa"]) { letter-spacing: normal; }' in page


def test_the_hindi_form_button_stays_on_a_short_laptop_screen(client):
    rule = "@media (min-width: 1024px) and (max-height: 700px) { #main-content .hero-grid { padding-top: 3rem; } }"
    en, hi = _get(client, "/"), _get(client, "/hi")   # English first: a Hindi address is remembered for the next page
    assert rule in hi and hi.count('<div class="hero-grid ') == 1
    assert rule not in en, "the English page keeps its layout"


def test_the_english_home_page_carries_no_hindi_words(client):
    page = _get(client, "/")
    shloka = re.compile(r'<p [^>]*lang="sa">.*?</p>', re.S)
    for part in (shloka.sub("", _main(page)), _footer(page), _bar(page).replace("ॐ", "")):
        assert not re.search(r"[ऀ-ॣ०-ॿ]", re.sub(r"<[^>]+>", " ", part))
    assert "Get my free Kundli instantly" in page and "Why us" in page


def test_the_chart_limit_error_is_in_hindi():
    assert translate("hi", "error_chart_limit", n=10).startswith("आप पूरी 10 कुंडलियाँ")
