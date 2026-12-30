"""Every remedy the dasha reading gives is a row of knowledge/remedies.md, and none of them is ours (2026-12-30)."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from astro_ai import knowledge_lookup as K
from astro_ai.dasha_remedies import REMEDIES, remedies_section, remedy_rules

TEXT = (Path(__file__).resolve().parents[1] / "src/astro_ai/knowledge/remedies.md").read_text(encoding="utf-8")
PLANETS = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu")
DAYS = {"Sun": "Sunday", "Moon": "Monday", "Mars": "Tuesday", "Mercury": "Wednesday", "Jupiter": "Thursday", "Venus": "Friday",
        "Saturn": "Saturday", "Rahu": None, "Ketu": None}
#: §11.2 of remedies.md: in its table, and not in the book.
OURS = ("blood donation", "support artists", "serve the elderly", "support renunciates")


def _good_deeds() -> dict[str, str]:
    part = TEXT.split("## 5. Good deeds", 1)[1].split("### 5.1", 1)[0]
    return dict(re.findall(r"^\| (\w+) \| (.+?) \|$", part, re.M))


def test_all_nine_planets_have_a_row():
    assert tuple(REMEDIES) == PLANETS


@pytest.mark.parametrize("planet", PLANETS)
def test_a_row_says_what_the_source_says(planet):
    row = REMEDIES[planet]
    assert _good_deeds()[planet].startswith(row.deed_source)
    assert not any(x in row.deed_source.lower() for x in OURS)
    grain = K._section_rows(TEXT, "5.1").get(planet)
    assert (row.grain is None) == (grain is None)
    first = lambda s: re.findall(r"[a-z]+", s.lower())  # noqa: E731
    if grain and planet != "Venus":
        assert first(row.grain[0])[0].rstrip("s") in grain.lower().replace("chick peas", "chickpeas"), (row.grain, grain)
    deities = K._section_rows(TEXT, "7.1")[planet]
    assert all(en in deities for en, _hi in row.deities)
    assert row.mantra_roman == K._section_rows(TEXT, "6.3")[planet].strip("*")
    assert (row.weekday[0] if row.weekday else None) == DAYS[planet]


#: Each sound of the source's Roman mantra, and the letters it is written with.
_SOUND = {"Om": "ॐ", "Sah": "सः", "Namah": "नमः", "aam": "्रां", "eem": "्रीं", "aum": "्रौं",
          "H": "ह", "Shr": "श", "K": "क", "B": "ब", "G": "ग", "D": "द", "P": "प", "Bh": "भ", "S": "स",
          "Suryaya": "सूर्याय", "Chandraya": "चन्द्राय", "Bhaumaya": "भौमाय", "Budhaya": "बुधाय", "Gurave": "गुरवे",
          "Shukraya": "शुक्राय", "Shanaishcharaya": "शनैश्चराय", "Rahave": "राहवे", "Ketave": "केतवे"}


@pytest.mark.parametrize("planet", PLANETS)
def test_the_devanagari_mantra_is_the_one_in_the_source(planet):
    def letters(word: str) -> str:
        if word in _SOUND:
            return _SOUND[word]
        seed, end = re.fullmatch(r"([A-Z]h?)r(aam|eem|aum)", word).groups()
        return {"Sh": "श"}.get(seed, _SOUND.get(seed)) + _SOUND[end]

    row = REMEDIES[planet]
    assert " ".join(letters(w) for w in row.mantra_roman.split()) == row.mantra


@pytest.mark.parametrize("lang", ["en", "hi"])
@pytest.mark.parametrize("planet", PLANETS)
def test_the_section_is_complete_and_suggests_no_stone(planet, lang):
    title, body = remedies_section(planet, planet, lang)
    row = REMEDIES[planet]
    i = 1 if lang == "hi" else 0
    assert title == ("अंतर्दशा के उपाय" if lang == "hi" else "Remedies for the Antardasha")
    assert row.deed[i] in body and row.mantra in body and all(d[i] in body for d in row.deities)
    assert (row.grain is None) or row.grain[i] in body
    assert ("suggest no gemstone" in body) if lang == "en" else ("कोई रत्न नहीं सुझाते" in body)
    assert "gayatri" not in body.lower() and "गायत्री" not in body
    if lang == "hi":
        assert not re.search(r"[A-Za-z]", body.replace(planet, ""))
    assert "—" not in body and "–" not in body


def test_an_unknown_planet_gives_no_section():
    assert remedies_section("Pluto", "Pluto") is None


def test_the_block_for_a_question_holds_one_line_a_planet_and_no_mantra():
    block = remedy_rules(["Saturn", "Rahu", "Saturn", "Pluto"])
    assert block.startswith("--- REMEDY RULES ---\n- Saturn: ") and block.count("\n- ") == 2
    assert "Namah" not in block and "ॐ" not in block and "gem" not in block
    assert remedy_rules([]) == "" and remedy_rules(["Pluto"]) == ""
