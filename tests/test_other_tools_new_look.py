"""The other tools in the new look (docs/decisions/2026-12-29-other-tools-new-look.md): muhurat, festivals, numerology, dasha, today, the
dosha checks, the saved charts and the emails.
"""
from __future__ import annotations

import html
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from astro_ai.i18n import translate
from astro_ai.kundli_hi import house_word
from astro_ai.routes.deps import templates

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "src/astro_ai/templates"


def _text(markup: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup)))


def test_a_house_is_said_the_way_people_say_it():
    assert [house_word(n, "en") for n in (1, 2, 3, 4, 11, 12)] == ["1st", "2nd", "3rd", "4th", "11th", "12th"]
    assert house_word(1, "hi") == "पहले" and house_word(2, "hi") == "दूसरे" and not re.search(r"\d", house_word(9, "hi"))


@pytest.mark.parametrize("lang,said", [("en", "1st from Lagna · 2nd from Moon"), ("hi", "लग्न से पहले भाव में · चंद्र से दूसरे भाव में")])
def test_the_slow_planets_say_their_houses_in_words(lang, said):
    """It printed "1th from Lagna" and "2th from Moon"."""
    row = SimpleNamespace(planet="Ketu", retrograde=True, sign="Cancer (Karka)", favorability="challenging", house_from_lagna=1, house_from_moon=2)
    page = templates.env.get_template("_gochar_panel.html").render(gochar_impacts=[row], lang=lang, t=translate)
    assert said in _text(page), _text(page)
    assert "/static/planets/ketu.webp" in page and "rose" not in page


@pytest.mark.parametrize("planet", ["sun", "moon", "mars", "mercury", "jupiter", "venus", "saturn", "rahu", "ketu"])
def test_every_planet_the_pages_can_name_has_its_picture(planet):
    assert (ROOT / f"src/astro_ai/static/planets/{planet}.webp").exists()


def test_a_transit_names_the_house_it_is_in():
    assert translate("en", "transiting_house", n=7).endswith("house 7") and "7" in translate("hi", "transiting_house", n=7)


def test_the_coming_festivals_stand_above_the_calendar(client):
    page = client.get("/festivals").text
    first = page.index('class="festival-card')
    assert first < page.index('id="calendar-heading"')
    for slug in re.findall(r'<details id="([^"]+)"\s+class="festival-card', page):
        assert f'href="#{slug}"' in page, slug


def _labelled(markup: str) -> list[str]:
    """The names of the boxes in a form that carry neither a label around them, a label for them, nor an aria-label."""
    form = re.sub(r"<label\b[^>]*>(?:(?!</label>).)*?<(?:input|select)\b(?:(?!</label>).)*</label>", "", markup, flags=re.S)
    out = []
    for tag in re.findall(r"<(?:input|select)\b[^>]*>", form):
        if 'type="hidden"' in tag or "aria-label" in tag:
            continue
        box = re.search(r'id="([^"]+)"', tag)
        if not (box and f'for="{box.group(1)}"' in markup):
            out.append(re.search(r'name="([^"]+)"', tag).group(1))
    return out


@pytest.mark.parametrize("path", ["/muhurat", "/manglik-check", "/sade-sati-check", "/kaal-sarp-check", "/numerology", "/numerology/compatibility"])
def test_every_box_in_a_form_says_what_it_is_for(client, path):
    """Dates and times were bare boxes on /muhurat and /numerology/compatibility: a placeholder does not show in either."""
    page = client.get(path).text
    main = page[page.index("<main"):page.index("</main>")]
    forms = re.findall(r"<form\b.*?</form>", main, re.S)
    assert forms
    for form in forms:
        assert _labelled(form) == [], path


def test_the_label_check_can_fail():
    assert _labelled('<form><input type="date" name="dob"></form>') == ["dob"]
    assert _labelled('<form><label for="d">x</label><input type="date" id="d" name="dob"><label>y <input name="n"></label></form>') == []


@pytest.mark.parametrize("path", ["/muhurat", "/manglik-check", "/numerology/compatibility"])
def test_nothing_stands_between_the_boxes_and_the_button(client, path):
    """The optional parts (both charts, the child's birth details) come after the button, so it stays on the first screen."""
    form = re.search(r"<form\b[^>]*data-tool=.*?</form>", client.get(path).text, re.S).group(0)
    button = form.index('type="submit"')
    assert "<details" not in form[:button]


@pytest.mark.parametrize("name", ["daily_rashifal", "welcome", "kundli_reading"])
def test_an_email_is_large_enough_to_read(name):
    body = re.sub(r"\{#.*?#\}", "", (T / f"email/{name}.html").read_text(encoding="utf-8"), flags=re.S)
    sizes = [int(x) for x in re.findall(r"font-size:(\d+)px", body)]
    assert sizes and min(sizes) >= 14, sorted(set(sizes))
    assert "uppercase" not in body


@pytest.mark.parametrize("name", ["today", "outlook", "dasha_deep_dive"])
def test_a_written_reading_is_set_in_reading_size(name):
    """The long dasha reading kept 15px when the pages around it went to 18px (QA on PR #2378)."""
    bodies = re.findall(r'<(?:p|div) class="([^"]*whitespace-pre-wrap[^"]*)"', (T / f"{name}.html").read_text(encoding="utf-8"))
    assert bodies
    for classes in bodies:
        assert "text-[18px]" in classes.split() and "leading-[1.75]" in classes.split(), classes


READING = ("Opening line.\n\n## Work & money\nA steady day.\n- **Saturn mantra**: chant it *softly*\n- Give sesame\n\n"
           "For depth on this 7.5-year cycle, see /learn/sade-sati/\n")


def test_a_reading_shows_no_marks_of_the_model():
    """Seen live on 2026-12-30: "- **Saturn mantra**: ..." stood in the dasha reading as typed."""
    from astro_ai.routes.deps import _linkify_learn

    html = str(_linkify_learn(READING.split("money\n", 1)[1]))
    assert "• <strong>Saturn mantra</strong>: chant it <em>softly</em>\n• Give sesame" in html and "*" not in html
    assert 'href="/learn/sade-sati/"' in html and "see /learn" not in html
    assert str(_linkify_learn("<b>x</b> 5 * 9 * 2 and 5*9*2")) == "&lt;b&gt;x&lt;/b&gt; 5 * 9 * 2 and 5*9*2"
    assert "depth" not in str(_linkify_learn(READING, "hi"))


@pytest.mark.parametrize("path", ["/today", "/monthly"])
def test_a_reading_has_real_headings(client, saved_chart, monkeypatch, path):
    """Seen live on 2026-12-30: "## " stood before each part of the /today reading."""
    from astro_ai.routes import outlook, today

    monkeypatch.setenv("OPENAI_API_KEY", "test")
    for module in (outlook, today):
        monkeypatch.setattr(module, "_cached", lambda *a, **k: READING)
    saved_chart()
    page = client.get(path)
    assert page.status_code == 200
    assert "## " not in page.text and "**" not in page.text.split("<main", 1)[1].split("</main>")[0]
    assert re.search(r"<h[23][^>]*>Work &amp; money</h[23]>", page.text) and "<strong>Saturn mantra</strong>" in page.text
