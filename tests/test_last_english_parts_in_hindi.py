"""The last parts a Hindi reader still met in English (owner, 2026-12-26).

The owner's words, to a list that named exactly these parts: "Fix the smaller ones". They are the planet names and the day's
colour on the daily sign pages, /kundli before a chart is saved, the sign-in and install boxes, and the home page's tab title.

Each check reads the RENDERED page, and its twin reads the English one, which keeps its words. Nothing here calls a model.
"""
from __future__ import annotations

import html
import json
import re

import pytest

from astro_ai import chart
from astro_ai.i18n import day_colour_name
from astro_ai.session import MAX_CHARTS

PLANETS = list(chart.PLANET_SHORT)
READING_HI = "## Aries / Mesha\n" + "आज का दिन शुभ रहेगा। " * 60
CARD = {"HX-Rashifal-Fragment": "1"}
# English on a Hindi page by design: a company and an app, two sites a question is about, and the words an English iPhone shows.
NAMES = re.compile(r"Shubh Bhagya|Google|WhatsApp|AstroSage|ProKerala|Add to Home Screen|\bShare\b|\bD-1\b")


@pytest.fixture(autouse=True)
def _no_cooldown():
    """A sign whose reading failed in another test is not retried for five minutes, and would answer 503 here."""
    from astro_ai.routes import rashifal

    rashifal._regen_failures.clear()
    yield
    rashifal._regen_failures.clear()


def _get(client, path: str, **kw) -> str:
    r = client.get(path, **kw)
    assert r.status_code == 200, (path, r.status_code)
    return r.text


def _part(page: str, start: str, end: str) -> str:
    assert page.count(start) == 1, (start, page.count(start))
    return page.split(start, 1)[1].split(">", 1)[1].split(end, 1)[0]


def _main(page: str) -> str:
    return _part(page, '<main id="main-content"', "</main>")


def _said(fragment: str) -> list[str]:
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment, flags=re.S)
    said = re.findall(r'\b(?:alt|title|aria-label|placeholder)="([^"]*)"', body)
    return [html.unescape(s).strip() for s in said + re.sub(r"<[^>]+>", "\n", body).split("\n") if s.strip()]


def _english(fragment: str) -> list[str]:
    return [s for s in _said(fragment) if re.search(r"[A-Za-z]{2,}", NAMES.sub(" ", s))]


def _title(page: str) -> str:
    return html.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1)).strip()


# --- the daily sign pages -----------------------------------------------------------------------------------------------


def test_every_day_colour_has_its_own_hindi_form():
    """Read from the table the page's colour comes from, so a colour changed there without a Hindi form fails here."""
    colours = [row[2] for row in chart._WEEKDAY_LORDS.values()]
    hindi = [day_colour_name(c, "hi") for c in colours]
    assert len(colours) == 7 and not [h for h in hindi if re.search(r"[A-Za-z]", h)]
    assert len(set(hindi)) == len(set(colours))
    assert [day_colour_name(c, "en") for c in colours] == colours
    assert day_colour_name("A colour with no Hindi form", "hi") == "A colour with no Hindi form"


def test_the_hindi_sign_page_names_the_planets_and_the_colour_in_hindi(client, stub_llm):
    stub_llm(lambda _n: READING_HI)
    main = _main(_get(client, "/hi/rashifal/aries"))
    said = " ".join(_said(main))
    assert [p for p in PLANETS if re.search(rf"\b{p}\b", said)] == []
    assert [c for c in {row[2] for row in chart._WEEKDAY_LORDS.values()} if c in said] == []
    for name in ("सूर्य", "चंद्र", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "राहु", "केतु"):
        assert re.search(rf'>{name} <span class="tabular-nums">\d+</span>', main), name
    colour = re.search(r"आज का रंग</span>\s*<span [^>]*>([^<]*)</span>", main).group(1)
    assert colour in {day_colour_name(row[2], "hi") for row in chart._WEEKDAY_LORDS.values()}


def test_a_reading_stored_earlier_today_gets_the_hindi_names_too(client, stub_llm):
    """The names are put in when the page is shown, so the stored reading needs no new one: the second view makes no call."""
    calls = []
    stub_llm(lambda _n: calls.append(1) or READING_HI)
    first, made = _main(_get(client, "/hi/rashifal/aries")), len(calls)
    again = _main(_get(client, "/hi/rashifal/aries"))
    assert made >= 1 and len(calls) == made
    for main in (first, again):
        assert ">गुरु <span" in main and "Jupiter" not in main


def test_the_opened_card_on_the_hindi_page_is_in_hindi(client, stub_llm):
    stub_llm(lambda _n: READING_HI)
    card = _get(client, "/hi/rashifal/aries", headers=CARD)
    assert _english(card) == []
    for said in ("आज", "मेष", "आज का रंग", "पूरा पृष्ठ खोलें →", "साझा करें"):
        assert said in card, said
    share = re.search(r'href="https://wa\.me/\?text=([^"]*)"', card).group(1)
    assert "Aries%20Rashifal" not in share and "/hi/rashifal/aries" in share


def test_the_english_sign_page_and_card_keep_their_words(client, stub_llm, rashi_body):
    stub_llm(lambda _n: rashi_body())
    main = _main(_get(client, "/rashifal/aries"))
    for name in PLANETS:
        assert re.search(rf'>{name} <span class="tabular-nums">\d+</span>', main), name
    card = _get(client, "/rashifal/aries", headers=CARD)
    for said in (">Today</div>", 'Aries <span class="text-bhagya-muted-2 font-normal">/ Mesha</span>', ">Open full page →</a>",
                 ">Share</a>", "Aries%20Rashifal%20"):
        assert said in card, said
    for part in (main, card):
        assert not re.search(r"[ऀ-ॿ]", " ".join(_said(part)))


# --- /kundli before a chart is saved --------------------------------------------------------------------------------------


def test_the_hindi_kundli_page_without_a_chart_has_no_english_left_in_it(client):
    page = _get(client, "/kundli?lang=hi")
    assert _english(_main(page)) == []
    assert "जन्म कुंडली" in _title(page) and not re.search(r"[A-Za-z]", _title(page))
    for said in ("मुफ्त वैदिक जन्म कुंडली: तुरंत, ईमानदार, बिना साइनअप", "मेरी मुफ्त कुंडली तुरंत बनाएँ", "जन्म कुंडली क्या है?",
                 "निरयण और सायन", "अक्सर पूछे जाने वाले प्रश्न"):
        assert said in page, said


def test_the_kundli_page_is_the_same_page_in_both_languages(client):
    """Only the words differ: the form's fields, the articles linked, and how many questions and headings there are."""
    en, hi = _main(_get(client, "/kundli")), _main(_get(client, "/kundli?lang=hi"))

    def fields(main):
        form = _part(main, 'id="kundli-form"', "</form>")
        return [sorted(re.findall(r'\b(type|name|maxlength|autocomplete)="([^"]*)"', tag)) + [" required" in tag]
                for tag in re.findall(r"<(?:input|button)\b[^>]*>", form)]

    assert len(fields(en)) == 5 and fields(en) == fields(hi)
    links = [re.findall(r'href="([^"]*)"', main) for main in (en, hi)]
    assert links[0] == links[1] and len(links[0]) >= 12
    for tag in ("<h1", "<h2", "<h3", "<details", "<li>"):
        assert en.count(tag) == hi.count(tag) > 0, tag


def test_a_link_from_the_hindi_kundli_page_to_an_english_article_says_so(client):
    main = _main(_get(client, "/kundli?lang=hi"))
    inline = re.findall(r'<a href="/learn/[^"]*" class="text-bhagya-sindoor hover:underline">(.*?)</a>', main)
    assert len(inline) == 4 and all("(अंग्रेज़ी में)" in label for label in inline)
    before_cards = main.split('<a href="/learn/the-9-grahas-overview/"', 1)[0]
    assert "ये लेख अभी अंग्रेज़ी में हैं।" in before_cards


def test_the_hindi_questions_say_the_same_in_the_page_and_in_its_data(client):
    page = _get(client, "/kundli?lang=hi")
    data = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]
    faq = next(d for d in data if d.get("@type") == "FAQPage")["mainEntity"]
    shown = html.unescape(_main(page))
    assert len(faq) == 5
    for q in faq:
        assert q["name"] in shown and q["acceptedAnswer"]["text"] in shown
    storage = faq[0]["acceptedAnswer"]["text"]
    for fact in ("कुकी", "Google", "एकतरफ़ा", "WhatsApp", "सार्वजनिक लिंक", "30 दिन", "गोपनीयता नीति"):
        assert fact in storage, fact


def test_the_hindi_example_date_has_the_sun_in_pisces():
    """The Hindi page's example: born on 5 April, the Sun is in Aries by the western count and in Pisces by ours."""
    for year in range(1930, 2027, 8):
        ch = chart.compute_chart(f"{year}-04-05", "12:00", "New Delhi")
        assert next(p for p in ch.planets if p.name == "Sun").rashi.startswith("Pisces"), year


def test_the_english_kundli_page_keeps_its_words(client):
    page = _get(client, "/kundli")
    assert _title(page) == "Free Janma Kundli — Instant Vedic Birth Chart with Dasha, Manglik, Sade Sati"
    main = _main(page)
    for said in ("Get my free Kundli instantly", "What is a Janma Kundli?", "Sidereal vs Tropical", "Common questions"):
        assert said in main, said
    assert not re.search(r"[ऀ-ॿ]", " ".join(_said(main)))


# --- the sign-in and install boxes, and the home page's title -------------------------------------------------------------


@pytest.fixture
def with_sign_in(monkeypatch):
    from astro_ai.routes.deps import templates

    monkeypatch.setitem(templates.env.globals, "google_client_id", "test-client")


def _box(page: str, box_id: str) -> str:
    return _part(page, f'<div id="{box_id}"', "<script>")


@pytest.mark.parametrize("path", ["/?lang=hi", "/kundli?lang=hi", "/hi/rashifal", "/learn/?lang=hi"])
def test_the_sign_in_and_install_boxes_are_in_hindi(client, with_sign_in, path):
    page = _get(client, path)
    sign_in, install = _box(page, "google-signin-backdrop"), _box(page, "pwa-install-banner")
    assert _english(sign_in) == [] and _english(install) == []
    assert "शुभ भाग्य में साइन इन करें" in sign_in and "शुभ भाग्य इंस्टॉल करें" in install
    # The lines the scripts put in later.
    late = re.findall(r"(?:msg\.(?:textContent|innerHTML)|errBox\.textContent) = ([^\n]*);\n",
                      page.split('<div id="pwa-install-banner"', 1)[1])
    assert len(late) == 4 and all(re.search(r"[ऀ-ॿ]", line) and _english(line) == [] for line in late), late


def test_the_hindi_sign_in_box_promises_only_the_charts_an_account_holds(client, with_sign_in):
    assert f"{MAX_CHARTS} तक कुंडलियाँ सहेजें" in _box(_get(client, "/?lang=hi"), "google-signin-backdrop")


def test_sign_in_works_the_same_in_both_languages(client, with_sign_in):
    """Words only: the same Google button with the same settings, the same address, the same ids. Two settings differ, both
    for the button's own text: its language, and "Continue with Google", because Google's Hindi for "Sign in with Google"
    means "in which Google was used to sign in"."""
    def parts(page):
        box = _box(page, "google-signin-backdrop")
        script = page.split("window.handleGoogleSignIn", 1)[1].split("</script>", 1)[0]
        return re.findall(r'\b(data-[a-z_-]+|id)="([^"]*)"', box), re.sub(r"errBox\.textContent = [^\n]*", "", script)

    (en, en_script), (hi, hi_script) = parts(_get(client, "/")), parts(_get(client, "/?lang=hi"))
    assert ("data-callback", "handleGoogleSignIn") in en and ("data-client_id", "test-client") in en
    assert ("data-text", "signin_with") in en
    words = {("data-text", "signin_with"): ("data-text", "continue_with")}
    assert [x for x in hi if x != ("data-locale", "hi")] == [words.get(x, x) for x in en] and ("data-locale", "hi") in hi
    assert en_script == hi_script and "fetch('/auth/google', { method: 'POST', body: body })" in en_script


def test_the_english_boxes_keep_their_words(client, with_sign_in):
    page = _get(client, "/")
    for said in ("Sign in to Shubh Bhagya", "No password to remember. Free.", "Install Shubh Bhagya", "Signing you in&hellip;",
                 "msg.textContent = 'Add to your home screen — works offline, no ads.';",
                 "errBox.textContent = j.error || 'Sign-in failed. Please try again.';"):
        assert page.count(said) == 1, said
    for box in ("google-signin-backdrop", "pwa-install-banner"):
        assert not re.search(r"[ऀ-ॿ]", " ".join(_said(_box(page, box))))


def test_the_home_title_is_hindi_for_a_hindi_reader_and_unchanged_for_everyone_else(client):
    english = "Shubh Bhagya — Free Kundli, Rashifal, Panchang, Numerology"
    assert _title(_get(client, "/")) == english, "a search engine sends no cookie, so this is the title it reads"
    assert _title(_get(client, "/?lang=hi")) == "शुभ भाग्य — मुफ्त कुंडली, राशिफल, पंचांग, अंकशास्त्र"
    _get(client, "/hi/rashifal")   # a first Hindi page keeps the reader in Hindi (test_hindi_stays_on.py)
    assert _title(_get(client, "/")).startswith("शुभ भाग्य")
    client.cookies.clear()
    assert _title(_get(client, "/")) == english
