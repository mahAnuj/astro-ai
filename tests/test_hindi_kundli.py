"""The kundli result reads in Hindi for Hindi readers, and no reading shows the prompt's own marks (owner, 2026-12-26).

The owner's words, to "sign and planet names and the yogas are in English, and stray marks like ** show in the text. Should I fix
both next?": "Yes, fix both".

Two halves. The page half reads the RENDERED page: no English word may be left in <main> outside a short list of names. The rule
half sweeps made-up charts through the detectors, so a yoga or a Manglik rule added to chart.py with no Hindi form fails here.
Nothing calls a model.
"""
from __future__ import annotations

import html
import random
import re
from datetime import datetime, timezone

import pytest

from astro_ai import chart, kundli_hi
from astro_ai.i18n import yoga_name
from astro_ai.llm import clean_reading_text, parse_natal_reading

BIRTHS = [("1991-08-23", "05:40"), ("1990-04-12", "14:35"), ("1984-01-30", "22:10"), ("2001-11-05", "09:15")]
BOOK = "Vedic Astrology: An Integrated Approach"
# English on the Hindi page by design: a book written in English, two product names, and the place as the reader typed it.
NAMES = re.compile(re.escape(BOOK) + r"|WhatsApp|\bPDF\b|Mumbai, India|\bD-(?:9|10)\b")

MARKED_HI = (
    "## करियर और व्यवसाय\nआपका काम स्थिर रहेगा। **राहु महादशा** में नए रास्ते खुलते हैं। "
    "For more, see our Rahu Mahadasha Career Problems guide → /learn/rahu-mahadasha-career-problems/\n\n"
    "## जीवन की अवस्थाएँ\n### बचपन\n[PAST] 0 से 10 साल तक घर का प्यार मिला। [NOW] 17 से 35 साल तक मेहनत का समय है।\n---\n"
    "[ LATER ] 35 से 51 साल तक ज्ञान का समय है।\n" + "यह समय धैर्य का है। " * 60)
MARKED_EN = (
    "## Career & Profession\nSteady work suits you. For more, see our Manglik Dosh guide → /learn/manglik-dosh/\n\n"
    "## Life Stages\n**[PAST] Age 0 to 10:** Home was warm. **[NOW] Age 17 to 35:** Ambition runs ahead. "
    "**[LATER] Age 35 to 51:** You teach others.\n" + "This is a patient season for you. " * 40)


def _main(page: str) -> str:
    return page.split('<main id="main-content"', 1)[1].split(">", 1)[1].split("</main>", 1)[0]


def _english(fragment: str) -> list[str]:
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment, flags=re.S)
    said = re.findall(r'\b(?:alt|title|aria-label|placeholder)="([^"]*)"', body)
    said += re.sub(r"<[^>]+>", "\n", body).split("\n")
    said = [NAMES.sub(" ", html.unescape(s)).strip() for s in said]
    return [s for s in said if re.search(r"[A-Za-z]{2,}", s)]


def _kundli(client, saved_chart, stub_llm, birth, lang="hi", reading=MARKED_HI) -> str:
    stub_llm(reading)
    saved_chart(birth_date=birth[0], birth_time=birth[1], name="")
    r = client.get(f"/kundli?lang={lang}")
    assert r.status_code == 200
    return r.text


@pytest.mark.parametrize("birth", BIRTHS)
def test_the_hindi_kundli_result_has_no_english_left_in_it(client, saved_chart, stub_llm, birth):
    main = _main(_kundli(client, saved_chart, stub_llm, birth))
    assert _english(main) == []
    for said in ("लग्न", "आपकी कुंडली के योग", "उत्तर भारतीय", "कल फिर आइए"):
        assert said in main, said


def test_a_shared_hindi_kundli_has_no_english_left_in_it(client, monkeypatch):
    from types import SimpleNamespace

    from astro_ai import snapshots

    snap = SimpleNamespace(
        id="abc", birth_details={"name": "", "birth_date": "1991-08-23", "birth_time": "05:40", "birth_place": "Mumbai, India"},
        reading_text=MARKED_HI, lang="hi", created_at="2026-12-26T00:00:00", expires_at="2027-01-25T00:00:00")
    monkeypatch.setattr(snapshots, "load", lambda _id: snap)
    r = client.get("/r/abc")
    assert r.status_code == 200
    main = _main(r.text)
    assert _english(main) == [] and "साझा की गई कुंडली" in main and "[PAST]" not in main


@pytest.mark.parametrize("lang,reading", [("hi", MARKED_HI), ("en", MARKED_EN)])
def test_no_reading_shows_the_prompts_marks(client, saved_chart, stub_llm, lang, reading):
    page = _kundli(client, saved_chart, stub_llm, BIRTHS[0], lang, reading)
    written = "".join(re.findall(r"<article .*?</article>", page, re.S))
    text = re.sub(r"<[^>]+>", " ", written)
    assert not re.search(r"\*\*|#|\[|\]|---", html.unescape(text)), text[:400]
    assert ("0 से 10 साल तक घर का प्यार मिला।" if lang == "hi" else "Age 0 to 10: Home was warm.") in text


def test_a_hindi_reading_links_the_article_in_hindi_and_says_it_is_in_english(client, saved_chart, stub_llm):
    page = _kundli(client, saved_chart, stub_llm, BIRTHS[0])
    assert re.search(r'विस्तार से पढ़ें: <a href="/learn/rahu-mahadasha-career-problems/"[^>]*>हमारा लेख \(अंग्रेज़ी में\)</a>', page)


def test_the_english_result_keeps_its_words(client, saved_chart, stub_llm):
    main = _main(_kundli(client, saved_chart, stub_llm, BIRTHS[0], "en", MARKED_EN))
    for said in ("Yogas in your chart", "Come back tomorrow", "North Indian", "Leo (Simha)", "guide → <a href=\"/learn/manglik-dosh/\"",
                 "D-9 Navamsha chart", "Source: Rao, " + BOOK):
        assert said in main, said
    # The share script carries both languages and picks one when it runs, so only what is shown counts.
    shown = re.sub(r"<(script|style)\b.*?</\1>", " ", main, flags=re.S)
    assert not re.search(r"[ऀ-ॿ]", re.sub(r"<[^>]+>", " ", shown))


def test_the_rashifal_button_opens_the_page_in_the_readers_language(client, saved_chart, stub_llm):
    hrefs = {lang: re.findall(r'href="([^"]*/rashifal#[a-z]+)"', _kundli(client, saved_chart, stub_llm, BIRTHS[0], lang, text))
             for lang, text in (("hi", MARKED_HI), ("en", MARKED_EN))}
    assert len(hrefs["hi"]) == len(hrefs["en"]) == 1
    assert hrefs["hi"][0].startswith("/hi/rashifal#") and hrefs["en"][0].startswith("/rashifal#")


# --- the rules ----------------------------------------------------------------------------------------------------------


def _charts(n: int):
    """Made-up charts, the same ones each run: Mercury and Venus near the Sun as in the sky, the rest anywhere."""
    rng = random.Random(2079)
    for _ in range(n):
        lagna, sun = rng.randrange(12), rng.uniform(0, 360)
        at = {p: rng.uniform(0, 360) for p in ("Moon", "Mars", "Jupiter", "Saturn", "Rahu")}
        at |= {"Sun": sun, "Mercury": sun + rng.uniform(-28, 28), "Venus": sun + rng.uniform(-47, 47), "Ketu": at["Rahu"] + 180}
        planets = []
        for name in chart.PLANET_SHORT:
            lon = at[name] % 360
            planets.append(chart.PlanetPosition(
                name=name, rashi=chart.RASHIS[int(lon // 30)], house=(int(lon // 30) - lagna) % 12 + 1, longitude=lon % 30,
                nakshatra=chart.NAKSHATRAS[int(lon / (360 / 27))], retrograde=False, pada=1))
        yield chart.Chart(lagna_rashi=chart.RASHIS[lagna], lagna_longitude=10.0, planets=planets, birth_lat=0.0, birth_lon=0.0,
                          birth_tz="Asia/Kolkata", birth_utc=datetime(1990, 1, 1, tzinfo=timezone.utc))


def test_every_yoga_and_manglik_rule_has_a_hindi_form():
    seen, left = set(), set()
    for ch in _charts(4000):
        lines = [(y.slug, (y.effect, y.source), yoga_name(y.name, "hi")) for y in chart.compute_yogas(ch)]
        lines += [(r.slug, (r.description, r.source), "") for r in chart._manglik_cancellations(ch)]
        for slug, texts, name in lines:
            seen.add(slug)
            hindi = [name, *(kundli_hi.rule_text(x, "hi") for x in texts)]
            left |= {h for h in hindi if re.search(r"[A-Za-z]", h.replace(BOOK, ""))}
            assert all(kundli_hi.rule_text(x, "en") == x for x in texts)
    assert not left, left
    assert len(seen) >= 38, f"the sweep met only {len(seen)} rules: {sorted(seen)}"


def test_a_hindi_line_keeps_the_numbers_and_the_disclosures():
    src = f"Rao, {BOOK} §11.2.4 — the 6° cut-off is ours, not his, and the weakening is contested"
    assert kundli_hi.rule_text(src, "hi") == f"राव, {BOOK} §11.2.4; 6° की सीमा हमारी है, उनकी नहीं, और कमज़ोर होने पर मतभेद है"
    assert kundli_hi.rule_text("Mars combust (within 3.2° of Sun)", "hi") == "मंगल अस्त (सूर्य से 3.2° के भीतर)"
    assert kundli_hi.rule_text("Jupiter aspects the 7th lord (Venus)", "hi") == "सातवें भाव के स्वामी शुक्र पर गुरु की दृष्टि"
    assert kundli_hi.rule_text("A rule with no Hindi form", "hi") == "A rule with no Hindi form"


def test_every_name_the_chart_prints_has_its_own_hindi_form():
    for names, fn in ((chart.PLANET_SHORT.values(), kundli_hi.chart_short), (chart.RASHI_SHORT, kundli_hi.chart_short),
                      (chart.PLANET_SHORT, kundli_hi.chart_name), (chart.RASHIS, kundli_hi.chart_name),
                      (chart.NAKSHATRAS, kundli_hi.chart_name)):
        hindi = [fn(n, "hi") for n in names]
        assert not [h for h in hindi if re.search(r"[A-Za-z]", h)] and len(set(hindi)) == len(list(names))
        assert [fn(n, "en") for n in names] == list(names)


@pytest.mark.parametrize("marked,clean", [
    ("**[PAST] Age 0 to 10:** Home was warm. **[NOW] Age 17 to 35:** Now.", "Age 0 to 10: Home was warm. Age 17 to 35: Now."),
    ("एक साल। [ LATER ] 35 से 51 साल", "एक साल। 35 से 51 साल"),
    ("[अतीत]: बचपन", "बचपन"),
    ("0 to 10 [PAST]: warm", "0 to 10: warm"),
    ("### Now\nabc\n---\n\n\n* one\n* two", "Now\nabc\n\n• one\n• two"),
    ("a *soft* word, 3*4*5, `code`", "a soft word, 3*4*5, code"),
    ("Right now, from 17 to 35 - see [note] → /learn/manglik-dosh/", "Right now, from 17 to 35 - see [note] → /learn/manglik-dosh/"),
])
def test_only_the_marks_leave_the_text(marked, clean):
    assert clean_reading_text(marked) == clean


def test_the_sections_are_the_same_sections():
    assert [t for t, _ in parse_natal_reading("## **Career**\nabc\n## Life Stages\n[NOW] x")] == ["Career", "Life Stages"]
