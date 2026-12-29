"""The matching result and the Ask page in the new look (docs/decisions/2026-12-29-matching-beads-and-ask.md).

The 36 points are drawn as 36 beads. A picture that disagrees with the number beside it is worse than no picture, so the beads are
counted here against the points, for whole and half points alike.
"""
from __future__ import annotations

import html
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from astro_ai import match_view
from astro_ai.chart import NAKSHATRAS, compute_chart
from astro_ai.matching import compute_guna_milan

ROOT = Path(__file__).resolve().parents[1]
GROOM = ("1991-09-13", "10:15")
BRIDES = ["1994-08-17", "1990-01-03", "1990-01-10", "1990-02-01"]


@pytest.fixture()
def pair(monkeypatch):
    monkeypatch.setattr("astro_ai.chart.geocode_place", lambda place: (19.076, 72.8777, "Asia/Kolkata"))
    groom = compute_chart(*GROOM, "Mumbai")

    def make(bride):
        other = compute_chart(bride, "06:20", "Mumbai")
        return groom, other, compute_guna_milan(groom, other)
    return make


@pytest.fixture()
def page(client, monkeypatch):
    monkeypatch.setattr("astro_ai.chart.geocode_place", lambda place: (19.076, 72.8777, "Asia/Kolkata"))
    monkeypatch.setattr("astro_ai.routes.matching.generate_matching_narrative", lambda **k: "## Overall\n" + "A steady match. " * 30)

    def get(bride=BRIDES[0], lang="en"):
        r = client.post(f"/matching?lang={lang}", data={
            "g_name": "Arjun", "g_birth_date": GROOM[0], "g_birth_time": GROOM[1], "g_birth_place": "Mumbai",
            "b_name": "Priya", "b_birth_date": bride, "b_birth_time": "06:20", "b_birth_place": "Mumbai"})
        assert r.status_code == 200, r.status_code
        return r.text
    return get


def _worth(states) -> float:
    return sum({"full": 1.0, "half": 0.5, "empty": 0.0}[s] for s in states)


@pytest.mark.parametrize("awarded,most", [(0, 1), (1, 1), (1.5, 3), (0.5, 5), (4, 5), (7, 7), (8, 8), (0, 8)])
def test_the_beads_are_worth_the_points(awarded, most):
    states = match_view.beads(awarded, most)
    assert len(states) == most and _worth(states) == awarded


@pytest.mark.parametrize("bride", BRIDES)
def test_the_string_holds_36_beads_worth_the_total(pair, bride):
    _, _, guna = pair(bride)
    string = match_view.string(guna)
    assert len(string) == 36 and _worth(b["state"] for b in string) == guna.total_awarded
    for k in guna.kootas:
        assert _worth(b["state"] for b in string if b["check"] == k.name) == k.awarded, k.name


def test_no_two_beads_on_the_string_touch(pair):
    string = match_view.string(pair(BRIDES[0])[2])
    for a, b in zip(string, string[1:] + string[:1]):
        assert ((a["x"] - b["x"]) ** 2 + (a["y"] - b["y"]) ** 2) ** 0.5 > 2 * 11.6, (a, b)


@pytest.mark.parametrize("bride", BRIDES)
def test_the_page_draws_the_beads_it_was_given(page, pair, bride):
    """Filled and half-filled shapes on the drawn string, counted in the markup."""
    guna = pair(bride)[2]
    ring = re.search(r'<svg viewBox="0 0 400 400" class="w-full block" role="img"(.*?)</svg>', page(bride), re.S).group(1)
    full = len(re.findall(r'<circle cx="[\d.]+" cy="[\d.]+" r="11.6" fill="#F6BE2C"', ring))
    empty = len(re.findall(r'<circle cx="[\d.]+" cy="[\d.]+" r="11.6" fill="#0E1440"', ring))
    half = len(re.findall(r'<path d="M[\d. ]+A11.6', ring))
    assert full + empty == 36 and full + half * 0.5 == guna.total_awarded


@pytest.mark.parametrize("bride", BRIDES)
@pytest.mark.parametrize("lang", ["en", "hi"])
def test_the_head_names_the_checks_with_all_or_no_points(page, pair, bride, lang):
    guna = pair(bride)[2]
    head = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.search(r"<header.*?</header>", page(bride, lang), re.S).group(0))))
    name = (lambda k: k.sanskrit) if lang == "hi" else (lambda k: k.name)
    for label, wanted in ((("पूरे अंक: " if lang == "hi" else "Full points: "), [name(k) for k in guna.kootas if k.awarded == k.max_points]),
                          (("कोई अंक नहीं: " if lang == "hi" else "No points: "), [name(k) for k in guna.kootas if k.awarded == 0])):
        if wanted:
            assert label + ", ".join(wanted) + ("।" if lang == "hi" else ".") in head, head
        else:
            assert label not in head


def test_only_the_band_of_the_total_is_marked(page, pair):
    edges = {"Not recommended": "Below 18", "Avara": "18 to 23.5", "Madhyam": "24 to 29.5", "Uttam": "30 and over"}
    for bride in BRIDES:
        text = page(bride)
        assert text.count("data-band-on") == 1
        marked = re.search(r"data-band-on>(.*?)</div>", text, re.S).group(1)
        assert edges[pair(bride)[2].overall_verdict] in marked and "This match is here" in marked


def test_the_printed_edges_are_the_ones_the_code_uses():
    """18, 24 and 30, and the half point below each, read from the function that grades the total."""
    from astro_ai.matching import _overall_verdict
    for total, verdict in ((17.5, "Not recommended"), (18, "Avara"), (23.5, "Avara"), (24, "Madhyam"), (29.5, "Madhyam"), (30, "Uttam")):
        assert _overall_verdict(total)[0] == verdict, total


def test_every_check_says_what_it_looks_at_in_both_languages(page):
    en, hi = html.unescape(page()), html.unescape(page(lang="hi"))
    assert set(match_view.CHECKS) == {"Varna", "Vashya", "Tara", "Yoni", "Graha Maitri", "Gana", "Bhakoot", "Nadi"}
    for words in match_view.CHECKS.values():
        assert words["en"] in en and words["hi"] in hi
        assert not re.search(r"[A-Za-z]", words["hi"]) and not re.search(r"death|danger|curse|doom", words["en"], re.I)


def test_the_moon_of_each_person_is_the_charts_own(pair):
    groom, bride, guna = pair(BRIDES[0])
    for chart, said in zip((groom, bride), match_view.page(guna, groom, bride)["moons"]):
        moon = next(p for p in chart.planets if p.name == "Moon")
        assert (said["rashi"], said["nakshatra"]) == (moon.rashi, moon.nakshatra) and moon.nakshatra in str(NAKSHATRAS)
        assert said["coin"] == moon.rashi.split(" ")[0].lower()


# --- Ask -----------------------------------------------------------------------------------------------------------------------


@pytest.fixture()
def ask(client, monkeypatch):
    from astro_ai.routes import ask as route
    from astro_ai.session import SavedChart
    saved = SavedChart(id="a", name="Priya", birth_date="1994-08-17", birth_time="06:20", birth_place="Mumbai")
    monkeypatch.setattr(route, "load_collection", lambda request: SimpleNamespace(active=saved, charts=[saved]))
    return lambda lang, **q: client.get("/ask", params={"lang": lang, **q})


def _main(text):
    return re.search(r"<main.*?</main>", text, re.S).group(0)


def test_the_hindi_ask_page_has_no_english_left_in_it(ask):
    main = re.sub(r"\{.*?\}", "", _main(ask("hi").text), flags=re.S)
    said = html.unescape(re.sub(r"<[^>]+>", " ", main)) + " ".join(re.findall(r'placeholder="([^"]*)"', main))
    assert [w for w in re.findall(r"[A-Za-z]{2,}", said) if w not in ("Priya", "AI")] == []
    assert "आपका प्रश्न" in said and "मेरा उत्तर पाएँ" in said and "अध्यात्म" in said


def test_the_topics_sent_to_the_server_are_the_same_in_hindi(ask):
    sent = [re.findall(r'name="category" value="(\w+)"', ask(lang).text) for lang in ("en", "hi")]
    assert sent[0] == sent[1] and len(sent[0]) == 9


@pytest.mark.parametrize("lang,said", [("en", "at least a few words"), ("hi", "कम से कम कुछ शब्दों का")])
def test_a_refused_question_is_refused_in_the_readers_language(client, ask, lang, said):
    r = client.post(f"/ask?lang={lang}", data={"question": "hi"}, follow_redirects=False)
    assert r.status_code == 400 and said in r.text


def test_the_ask_box_comes_before_the_topics(ask):
    main = _main(ask("en").text)
    assert main.index("<textarea") < main.index('type="submit"') < main.index('name="category"')


def test_the_heart_between_the_two_people_covers_nobodys_boxes():
    """`breathe` animates `transform`, which replaced the utilities that centre the heart: it sat 26px off, over a label."""
    form = (ROOT / "src/astro_ai/templates/matching.html").read_text(encoding="utf-8")
    heart = form[form.index("{# Central heart connector"):]
    heart = heart[heart.index("<div"):heart.index("</div>")]
    assert "left-1/2 -translate-x-1/2" in heart and "w-10 h-10" in heart and "animat" not in heart
    assert "md:gap-10" in form
