"""The pages: a written reading says about Sade Sati, remedies and names only what the chart and our sources say (2026-12-30).

Each test drives the real route with the model stubbed to write exactly what it wrote live, and reads the page a person gets. The
clock is pinned: which Moon signs are in Sade Sati changes with Saturn (next on 3 June 2027).
"""
from __future__ import annotations

import html
import re
from datetime import datetime, timezone

import pytest

NOW = datetime(2026, 12, 30, 6, 0, tzinfo=timezone.utc)
BODY = "The day looks steady and kind. " * 20
SADE = re.compile(r"sade[\s-]?sati|साढ़े साती|7\.5-year", re.I)


@pytest.fixture
def births():
    """{Saturn's house from the Moon on NOW: a birth date}. 4 is Kantaka Shani, the chart that was misread; 1 is in Sade Sati."""
    from astro_ai import chart

    found: dict[int, str] = {}
    for day in range(1, 29):
        date = f"1990-01-{day:02d}"
        flags = chart.compute_vedic_flags(chart.compute_chart(date, "10:00", "Mumbai"), NOW)
        found.setdefault(flags.saturn_house_from_natal_moon, date)
    assert {1, 4} <= set(found)
    return found


@pytest.fixture
def pinned(monkeypatch):
    """The Sade Sati flags as they stand on NOW, in every module that reads them."""
    from astro_ai import chart
    from astro_ai.routes import ask, kundli, outlook, today

    flags, details = chart.compute_vedic_flags, chart.compute_sade_sati_details
    for module in (today, outlook, kundli, ask):
        monkeypatch.setattr(module, "compute_vedic_flags", lambda c, when=None: flags(c, when or NOW), raising=False)
    monkeypatch.setattr(outlook, "reading_today", NOW.date)
    monkeypatch.setattr(kundli, "compute_sade_sati_details", lambda c, when=None: details(c, when or NOW))


def _article(page: str) -> str:
    """The written part of a page: everything set as reading text."""
    parts = re.findall(r"<(?:p|div) class=\"[^\"]*whitespace-pre-wrap[^\"]*\">(.*?)</(?:p|div)>", page, re.S)
    assert parts, "no written reading on the page"
    return html.unescape("\n".join(parts))


@pytest.mark.parametrize("lang", ["en", "hi"])
@pytest.mark.parametrize("path", ["/today", "/monthly", "/yearly"])
def test_a_chart_outside_sade_sati_is_never_told_of_it(client, saved_chart, stub_llm, births, pinned, path, lang):
    stub_llm(f"{BODY}\n\n## Work\n{BODY}Sade Sati asks for patience now. साढ़े साती चल रही है।\n\n## Mind\n{BODY}\n\n"
             "For depth on this 7.5-year cycle, see /learn/sade-sati/")
    saved_chart(birth_date=births[4], birth_time="10:00")
    text = _article(client.get(f"{path}?lang={lang}").text)
    assert not SADE.search(text), SADE.search(text)
    assert text.count("/learn/") == 1, "one closing link, chosen by the site"
    assert ("/learn/gochar-2027-planetary-transits/" if path == "/yearly" else "/learn/vimshottari-dasha-explained/") in text


@pytest.mark.parametrize("path", ["/today", "/monthly", "/yearly"])
def test_a_chart_in_sade_sati_still_is(client, saved_chart, stub_llm, births, pinned, path):
    stub_llm(f"{BODY}Sade Sati is in its peak phase.\n\n## Work\n{BODY}\n\n## Mind\n{BODY}")
    saved_chart(birth_date=births[1], birth_time="10:00")
    text = _article(client.get(path).text)
    assert "Sade Sati is in its peak phase." in text and '/learn/sade-sati/' in text


@pytest.mark.parametrize("house,shown", [(4, False), (1, True)])
def test_a_saved_kundli_reading_is_corrected_when_it_is_shown(client, saved_chart, stub_llm, births, pinned, house, shown):
    calls = stub_llm("".join(f"## Part {n}\n{BODY}\n\n" for n in range(6)) + f"## Life Stages\n{BODY}Sade Sati is on now.")
    saved_chart(birth_date=births[house], birth_time="10:00")
    client.get("/kundli")
    page = client.get("/kundli").text  # the second view is the saved text
    assert calls["n"] == 1
    assert ("Sade Sati is on now." in page) is shown


@pytest.mark.parametrize("title", ["Remedies for the Antardasha", "अंतर्दशा के उपाय", "What to do now"])
@pytest.mark.parametrize("lang", ["en", "hi"])
def test_the_dasha_remedies_come_from_our_sources(client, saved_chart, stub_llm, lang, title):
    from astro_ai import chart
    from astro_ai.dasha_remedies import REMEDIES

    stub_llm(f"## Where you are\n{BODY}Sade Sati adds weight.\n\n" + "".join(f"## Part {n}\n{BODY}\n\n" for n in range(3))
             + f"## The road ahead\n{BODY}Chant the Shani Gayatri Mantra daily.\n\n## {title}\n- Give time to others\n- Wear a blue sapphire\n- Fast on Saturday")
    saved_chart(birth_date="1990-01-05", birth_time="10:00")
    page = client.get(f"/dasha/deep-dive?lang={lang}").text
    text = _article(page)
    lord = chart.compute_dasha_state(chart.compute_chart("1990-01-05", "10:00", "Mumbai")).antardasha.lord
    assert REMEDIES[lord].mantra in text and REMEDIES[lord].deed[lang == "hi"] in text
    assert not SADE.search(text)
    for invented in ("Gayatri", "sapphire", "Fast on Saturday", "Give time to others", "What to do now"):
        assert invented not in page
    assert ("The road ahead" if lang == "en" else "आगे का रास्ता") in page and text.count("The day looks steady and kind.") == 100
    assert len(re.findall(r"<h2[^>]*>(?:Remedies for the Antardasha|अंतर्दशा के उपाय)</h2>", page)) == 1


PAIR = {"g_birth_date": "1990-01-01", "g_birth_time": "10:00", "g_birth_place": "Mumbai",
        "b_birth_date": "1990-01-10", "b_birth_time": "10:00", "b_birth_place": "Mumbai"}


@pytest.fixture
def match_message(client, monkeypatch):
    """POST a match and return (what the model was sent, the page)."""
    from astro_ai import llm

    def go(reading: str, lang: str = "en", **form):
        sent: dict = {}
        monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: sent.update(m=messages) or reading)
        r = client.post(f"/matching?lang={lang}", data={"g_name": "Meera", "b_name": "Kabir", **PAIR, **form})
        assert r.status_code == 200
        return "\n".join(m["content"] for m in sent["m"]), r.text
    return go


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_a_match_reading_says_nothing_the_match_did_not_check(match_message, lang):
    """1990-01-01 with 1990-01-10 is a 5/9 Bhakoot, which only our own convention scores 0."""
    said = ("Both should watch for Sade Sati. साढ़े साती पर ध्यान दें। The classical tradition warns of friction here. "
            "शास्त्रीय परंपरा में यह भकूट दोष है। Read our full Kundali Matching guide → /learn/kundali-matching-ashtakoot/ "
            "Learn more → /learn/no-such-article/")
    sent, page = match_message(f"## Overall Compatibility\n{BODY}\n\n## Marriage Foundation\n{BODY}{said}", lang)
    text = _article(page)
    assert "The day looks steady and kind." in text
    assert not SADE.search(text) and "classical" not in text and "शास्त्रीय" not in text
    assert 'href="/learn/kundali-matching-ashtakoot-guna-milan/"' in text and text.count("/learn/") == 1, "no-such-article is a 404"
    assert "BHAKOOT HERE IS THIS SITE'S OWN RULE" in sent
    assert "Meera" in sent and "Kabir" in sent and "Anuj" not in sent and "Priya" not in sent


@pytest.mark.parametrize("old", ["/learn/kundali-matching-ashtakoot", "/learn/kundali-matching-ashtakoot/"])
def test_the_address_in_older_match_readings_opens_the_article(client, old):
    r = client.get(old, follow_redirects=False)
    assert (r.status_code, r.headers["location"]) == (301, "/learn/kundali-matching-ashtakoot-guna-milan/")
    assert client.get(old).status_code == 200


def test_a_classical_bhakoot_is_not_called_our_own_rule(match_message):
    from astro_ai import chart
    from astro_ai.matching import compute_guna_milan

    groom = chart.compute_chart("1990-01-01", "10:00", "Mumbai")
    bride = next(d for d in (f"1990-01-{n:02d}" for n in range(2, 29)) if (
        g := compute_guna_milan(groom, chart.compute_chart(d, "10:00", "Mumbai")).bhakoot_dosha).present and not g.convention_only)
    sent, page = match_message(f"## A\n{BODY}\n\n## B\n{BODY}The classical tradition sees Bhakoot Dosha here.", b_birth_date=bride)
    assert "THIS SITE'S OWN RULE" not in sent and "The classical tradition sees Bhakoot Dosha here." in page


def _ask(monkeypatch, question: str, answer: str, birth: str, dasha: bool = True):
    from astro_ai import chart, llm
    from astro_ai.routes import deps

    sent: dict = {}
    monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: sent.update(m=messages) or answer)
    natal = chart.compute_chart(birth, "10:00", "Mumbai")
    out = llm.generate_ask_answer(natal, chart.compute_dasha_state(natal) if dasha else None,
                                  chart.compute_vedic_flags(natal, NOW), question, "general", deps.ASK_PROMPT_PATH)
    return sent["m"][1]["content"], out


def test_an_answer_brings_up_sade_sati_only_when_it_is_true_or_asked(monkeypatch, births):
    answer = "This is a steady time for work. " * 6 + "Sade Sati makes it slower."
    assert "Sade Sati" not in _ask(monkeypatch, "Will I get a new job?", answer, births[4])[1]
    assert "Sade Sati" in _ask(monkeypatch, "Will I get a new job?", answer, births[1])[1]
    for question in ("Am I in Sade Sati?", "क्या मेरी साढ़े साती चल रही है?", "Is Shani troubling me?"):
        assert "Sade Sati" in _ask(monkeypatch, question, answer, births[4])[1], question


def test_an_answer_that_would_be_left_too_short_is_left_whole(monkeypatch, births):
    assert _ask(monkeypatch, "Will I move?", "Sade Sati is why.", births[4])[1] == "Sade Sati is why."


def test_a_question_about_remedies_is_answered_from_our_sources(monkeypatch, births):
    from astro_ai import chart
    from astro_ai.dasha_remedies import REMEDIES

    answer = "Give your time to others in this period. " * 5 + "Say Om Sham Shanaishcharaya Namah daily."
    lord = chart.compute_dasha_state(chart.compute_chart(births[4], "10:00", "Mumbai")).antardasha.lord
    for question in ("Which remedy will help me?", "मेरे लिए कौन सा उपाय ठीक है?", "mera upay kya hai"):
        sent, out = _ask(monkeypatch, question, answer, births[4])
        assert sent.count("--- REMEDY RULES ---") == 1 and REMEDIES[lord].deed[0] in sent
        assert sent.index("--- REMEDY RULES ---") < sent.index("--- QUESTION ---")
        assert "Namah" not in out and out.startswith("Give your time to others")
    assert "--- REMEDY RULES ---" not in _ask(monkeypatch, "Will I get a new job?", answer, births[4])[0]
    assert "--- REMEDY RULES ---" not in _ask(monkeypatch, "Which remedy?", answer, births[4], dasha=False)[0]


def test_the_matching_page_gives_no_nadi_points_back_and_promises_no_links(client):
    page = " ".join(html.unescape(re.sub(r"<[^>]+>", "", client.get("/matching").text)).split())
    nadi = page[page.index("Nadi (8 points)"):][:420]
    assert "nothing gives those points back" in nadi and "reduced, not removed" in nadi and "same rashi" not in nadi
    assert "from the results page" not in page and "covers Mangal Dosh but not Sade Sati" in page
    assert "Nadi cancellation" not in client.get("/matching").text


def _words(client, path: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", client.get(path).text)).split())


def test_no_page_says_a_shared_nadi_is_cancelled(client):
    """knowledge/matching.md v.33 and v.34: Nadi is graded. None of the cancellations is for it."""
    hindi = _words(client, "/matching?lang=hi")
    assert "भकूट और मंगल दोष का दूसरी स्थितियों से परिहार हो सकता है, नाड़ी दोष का नहीं" in hindi and "या दूसरी स्थितियों से उनका" not in hindi
    assert "A shared Nadi is never cancelled" in _words(client, "/about")
    assert "It is graded, not cancelled" in _words(client, "/learn/marriage-delayed/")
    guide = client.get("/learn/kundali-matching-ashtakoot-guna-milan/").text
    assert "It is graded, not cancelled" in guide and "Cancellations exist" not in guide and "if cancellations apply" not in guide


RUNNING = {"birth_date": "1990-01-05", "birth_time": "10:00"}


def _said_by_the_site(page: str) -> list[str]:
    return [html.unescape(p) for p in re.findall(r"data-chart-facts>.*?<p [^>]*>(.*?)</p>", page, re.S)]


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_the_site_writes_the_chart_facts_of_a_dasha_reading(client, saved_chart, stub_llm, lang):
    """Read live: "Mercury, the ruler of your 2nd house", which is Jupiter's. The facts come from the chart, in the reader's language, and a
    sentence of the model's that states one is not shown."""
    from astro_ai import chart
    from astro_ai.dasha_facts import page_facts

    calls = stub_llm("".join(f"## Part {n}\n{BODY}Mercury, the ruler of your 2nd house, is loud. लग्न तुला है।\n\n" for n in range(5)))
    saved_chart(**RUNNING)
    page = client.get(f"/dasha/deep-dive?lang={lang}").text
    natal = chart.compute_chart("1990-01-05", "10:00", "Mumbai")
    right = page_facts(natal, chart.compute_dasha_state(natal), lang)
    assert _said_by_the_site(page) == [facts for _, facts in right]
    assert all(html.escape(title) in page for title, _ in right) and "Part 0" not in page
    assert calls["n"] == 1 and _article(page).count("The day looks steady and kind.") == 100
    assert "ruler of your 2nd" not in page and "लग्न तुला" not in page
    assert ("From your chart" if lang == "en" else "आपकी कुंडली से") in page
    assert "data-reading-unavailable" not in page


@pytest.mark.parametrize("reply", ["short", "busy"])
def test_the_chart_facts_and_remedies_are_shown_when_the_model_cannot_write(client, saved_chart, stub_llm, reply):
    """They need no model. Until 2027-01-01 a busy moment gave an error page."""
    from astro_ai import chart, providers
    from astro_ai.dasha_remedies import REMEDIES

    def answer(n):
        if n > 2:
            return "".join(f"## Part {i}\n{BODY}\n\n" for i in range(5))
        if reply == "busy":
            raise providers.AllProvidersExhausted("x")
        return f"## Part 0\n{BODY}\n\n## Remedies for you\n- Give time to others"

    calls = stub_llm(answer)
    saved_chart(**RUNNING)
    r = client.get("/dasha/deep-dive")
    lord = chart.compute_dasha_state(chart.compute_chart("1990-01-05", "10:00", "Mumbai")).antardasha.lord
    assert r.status_code == 200 and "data-reading-unavailable" in r.text and "data-reading-retry" in r.text
    assert len(_said_by_the_site(r.text)) == 5 and REMEDIES[lord].mantra in html.unescape(r.text)
    assert "steady and kind" not in r.text and "Give time to others" not in r.text and "dasha_deep_dive_viewed" not in r.text
    while calls["n"] < 3:   # nothing was saved, so the next visit asks the model again
        r = client.get("/dasha/deep-dive")
    assert "steady and kind" in r.text and "data-reading-unavailable" not in r.text


@pytest.mark.parametrize("parts", [1, 3])
def test_a_short_dasha_reading_loses_the_model_s_remedies_too(client, saved_chart, stub_llm, parts):
    """The sixth-part rule cannot see these: only the title says what they are. Without five parts, no meaning is shown either."""
    stub_llm("".join(f"## Part {n}\n{BODY * 2}\n\n" for n in range(parts)) + "## Remedies for you\n- Give time to others")
    saved_chart(**RUNNING)
    page = client.get("/dasha/deep-dive").text
    assert len(_said_by_the_site(page)) == 5 and "Give time to others" not in page and "Remedies for you" not in page
    assert "steady and kind" not in page, "nothing says which part it is for"


FIVE = "".join(f"## Part {n}\n{BODY}\n\n" for n in range(5))


def _sent(monkeypatch, natal, state, lang: str) -> str:
    """The message the model gets for a dasha reading."""
    from astro_ai import llm
    from astro_ai.routes import deps

    sent: dict = {}
    monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: sent.update(m=messages) or FIVE)
    llm.generate_dasha_deep_dive(natal, state, deps.DASHA_DEEP_DIVE_PROMPT_PATH, lang)
    return sent["m"][1]["content"]


def test_a_dasha_reading_is_told_which_period_comes_next(monkeypatch):
    """Unsaid, a Hindi reading gave Mars where the page's own list gives Mercury."""
    from dataclasses import replace

    from astro_ai import chart
    from astro_ai.dasha_facts import page_facts

    natal = chart.compute_chart("1990-05-14", "18:45", "Delhi")
    state = chart.compute_dasha_state(natal, NOW)
    assert (state.mahadasha.lord, state.antardasha.lord) == ("Rahu", "Saturn")
    for case, line in ((state, "The Mercury Antardasha follows, until "),
                       (replace(state, upcoming_antardashas=()), "It opens with the Antardasha of Jupiter itself.")):
        message = _sent(monkeypatch, natal, case, "hi")
        assert line in message and all(facts in message for _, facts in page_facts(natal, case)), "the model reads what the page says"
        assert "Nakshatra" not in message, "and no more of the chart"


def test_a_dasha_reading_is_given_the_facts_its_prompt_asks_for(monkeypatch):
    """Without them, a Libra Lagna was told that Saturn rules its 10th house. The 10th from Libra is Cancer, the Moon's."""
    from astro_ai import chart

    natal = next(c for c in (chart.compute_chart("1990-05-14", f"{h:02d}:45", "Delhi") for h in range(24)) if c.lagna_rashi.startswith("Libra"))
    message = _sent(monkeypatch, natal, chart.compute_dasha_state(natal, NOW), "en")
    house = {p.name: p.house for p in natal.planets}
    rules = re.search(r"Saturn rules (.*?)\. Saturn aspects (.*?)\.", message)
    assert re.findall(r"your (\d+)", rules[1]) == ["4", "5"]
    assert sorted(map(int, re.findall(r"your (\d+)", rules[2]))) == sorted((house["Saturn"] + n - 2) % 12 + 1 for n in (3, 7, 10))
    assert f"Rahu aspects your {(house['Rahu'] + 5) % 12 + 1}th house" in message and "Rahu rules" not in message
    assert "Rahu and Saturn are by nature friends" in message and "A full Rahu Mahadasha lasts 18 years." in message


@pytest.mark.parametrize("replies,meant,calls", [(["wrong", "right"], True, 2), (["wrong", "wrong"], False, 2), (["right"], True, 1),
                                                 (["not next", "right"], True, 2), (["not next", "not next"], False, 2)])
def test_a_dasha_reading_about_the_wrong_planet_is_never_shown(client, saved_chart, monkeypatch, replies, meant, calls):
    """Read live: a Hindi reading of Rahu that called it the Sun, and one that gave the wrong next period. The reader gets the site's facts,
    and the model's words only if they are about the right planets."""
    from astro_ai import chart, llm

    natal = chart.compute_chart("1990-01-05", "10:00", "Mumbai")
    state = chart.compute_dasha_state(natal)
    lords = {state.mahadasha.lord, state.antardasha.lord}
    coming = {p.lord for p in (*state.upcoming_antardashas[:1], state.next_mahadasha)}
    other = next(p for p in ("Sun", "Moon", "Mars", "Venus", "Saturn") if p not in lords | coming)
    said = {"right": BODY + f"{other} sits in Aries.", "wrong": f"{other} runs now and shapes your home. " * 20,
            "not next": f"The next Antardasha is that of {other}. " * 20}
    seen: list = []
    monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: (
        seen.append(k), "".join(f"## Part {n}\n{said[replies[len(seen) - 1]]}\n\n" for n in range(5)))[1])
    saved_chart(**RUNNING)
    r = client.get("/dasha/deep-dive")
    assert (r.status_code, len(seen)) == (200, calls)
    assert len(_said_by_the_site(r.text)) == 5
    assert f"{other} runs now" not in r.text and f"{other} sits in Aries" not in r.text and "The next Antardasha is that" not in r.text
    assert ("steady and kind" in r.text) is meant


@pytest.mark.parametrize("path,last", [("/monthly", "2027-01-29"), ("/yearly", "2027-12-30")])
def test_an_outlook_is_told_which_days_it_covers(client, saved_chart, monkeypatch, pinned, path, last):
    """A year read on 30 December 2026 was written as the year 2026."""
    from astro_ai import llm

    sent: dict = {}
    saved_chart()
    monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: sent.update(m=messages) or f"{BODY}\n\n## Work\n{BODY}")
    client.get(path)
    assert f"This reading covers 2026-12-30 to {last}:" in sent["m"][1]["content"]
