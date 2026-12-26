"""#1926: /hi/rashifal/2027 says in Hindi exactly what /rashifal/2027 says, and nothing else.

The Hindi hub is a translation of the English one, not a second analysis: the same 12 x (3 Saturn +
4 Jupiter + 2 node) stretches, the same houses, verdicts and dates, the same Sade Sati sentence. It is
therefore held to the same ephemeris through the same helpers (`_oracle`, `_windows`, `_verdict`,
imported from tests/test_rashifal_2027_claims.py, which re-exports the gochar helpers; helpers only,
never its tests), and to the English PAGE: a cell edited on one page and not the other turns
`test_the_hindi_table_says_what_the_english_table_says` red.

PROVENANCE. The table rows and the Sade Sati sentence on the Hindi page are the output of

    uv run python tests/test_rashifal_2027_hi_claims.py

run on 2026-12-16 (same ephemeris as the English emitter: swisseph 2.10.03, `chart._sid_calc_ut`, Lahiri
sidereal, IST), then pasted into `templates/hi/rashifal-2027.html`. Nothing was typed per cell. As in the
English file, no test below calls the emitter: each parses the PAGE and compares it with the sky.

VOCABULARY. Every Hindi word the table and the Sade Sati sentence use comes from the repo's own strings
(`HI` below; `test_every_hindi_term_is_the_repos_own` checks each against `i18n` or
`routes/deps._HINDI_MONTHS`). Two phrases have NO precedent in the repo and are listed in
`UNREVIEWED`: "अनुकूल नहीं" (the repo's अनुकूल plus a negation; "अशुभ" is not used, because the page
claims nothing about auspiciousness) and "आधुनिक प्रचलन" (modern usage). A Hindi reader should
confirm both before this ships; a native-speaker review is not something a test can give. The two
sentence frames the emitter composes ("2027 में N चंद्र राशियाँ किसी न किसी समय साढ़े साती में हैं: ..." and
"D से D तक X राशि साढ़े साती से बाहर है।") are built from repo words but are new sentences: same review.
#1979 adds a three-question FAQ under the article. Its heading, its three question phrases, the Sade Sati
"counted from the Moon sign" sentence, the "your Moon sign is the sign the Moon was in at birth" frame of
question 2 and the true-node clause of question 3 have no precedent in i18n and are in UNREVIEWED as well:
same native reader. The FAQ is a strict subset of the English FAQ (registry `faqs`): the three Rahu and Ketu
entry dates and the mean-node sentence are English-only, because this file has no oracle for them in Hindi.

#1978 added six life-area blocks per sign under a new h2; #2073 rebuilt them. Each sign is now an h3 (NO id), a four-sentence
summary and six `<h4>` readings of two to four plain sentences, each followed by ONE closed Source `<details>` holding the
classical text's per-house result in Hindi and, where the block prints an aspect or an overlay, the transit-rule line. The
readings are the ENGLISH page's items (`_block_items`, `_summary_facts` in tests/test_rashifal_2027_claims.py) rendered through
Hindi clause tables typed from the astro-auditor's ruling of 2026-12-22 (`_HI_E1`, `_HI_E2_*`, `_HI_OVERLAY`, `_HI_S_REST`,
`_hi_summary_parts`): the same houses, aspect targets, overlays and date windows in the same order, so a choice edited on
one page and not the other turns `test_hindi_area_blocks_say_what_the_english_blocks_say_as_a_strict_subset` red (the name is
kept for the test-count floor). tests/test_rashifal_2027_hi_readings_2073.py types the Hindi tables a second time and checks
the concepts of every sentence against the English clause. The gloss words come from the ruling (`_HI_GLOSS`); `career` has no
Hindi gloss because करियर is on `_HI_BANNED`. The Hindi is NOT reviewed by a native reader (#2079): UNREVIEWED and
UNREVIEWED_FRAME_WORDS list every word with no whole-word precedent in i18n.

The Hindi numerals are the Latin digits the repo's own Hindi uses ("7.5 वर्ष", "भाव 12"). Lahiri, IST and
Swiss Ephemeris stay Latin, as `scripts/verify_hindi_surface.py` allows.

TEMPLATE CONTRACT these tests parse (the frontend-engineer writes templates/hi/rashifal-2027.html):
  * extends base.html; blocks `title`, `meta_description`, `content`; ONE `<main id="main-content">`
    and ONE `<h1>`; `<html lang="hi">` comes from the forced language.
  * the table: the first `<tbody>` inside <main>; 12 `<tr>` in zodiac order, each
    `<th scope="row" ...>{हिंदी नाम}<br><span ...>{English} · {Sanskrit-Latin}</span></th>`
    then exactly three `<td>` (Saturn, Jupiter, Rahu and Ketu), one line per stretch joined by `<br>`.
  * line grammar, Saturn and Jupiter:  `भाव {n} {अनुकूल|अनुकूल नहीं}[, {d} {Hindi month} से][, {flag}]`
    flag = `साढ़े साती {आरोही|मध्य|अवरोही} चरण`  or  `आधुनिक प्रचलन: {अष्टम|कण्टक} शनि`
    nodes:  `राहु भाव {n} {verdict}`  and  `केतु भाव {n} {verdict}`.
  * the Sade Sati sentence, verbatim from the emitter, as plain text in <main>.
  * JSON-LD: an `Article` whose `url` and `mainEntityOfPage.@id` are `{site}/hi/rashifal/2027`
    and whose `inLanguage` is `hi`; no JSON-LD string anywhere is the English article URL.
"""
from __future__ import annotations

import html as _htmllib
import importlib.util
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import swisseph as swe

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rashi_story_strip import strip_stories  # noqa: E402
from test_rashifal_2027_claims import (  # noqa: E402  helpers only, never test functions
    IST, SANSKRIT, ZODIAC, _BANNED, _PHASE_BY_HOUSE, _MODERN, _article, _dt, _ingresses, _oracle, _page,
    _parse_line, _plain, _sade_sati_signs, _table, _verdict, _windows, _within_a_day,
    JUPITER_FAVOURABLE, RAHU_FAVOURABLE, SATURN_FAVOURABLE, SLUG,
)
from test_rashifal_2027_claims import (  # noqa: E402,F401  #1978: the life-area helpers and the auditor's typed tables
    _AUDITOR_AREAS, _AUDITOR_EMPTY, _AUDITOR_GLOSS, _expected_area, _groups, _house_sources, _planets, _same_window,
    _legacy_en_folds as _en_folds, _parse_area as _en_parse_area,
)
from test_rashifal_2027_claims import (  # noqa: E402,F401  #1978 (Raman's results): helpers only, never English test functions
    _AUDITOR_MIXED, _FRAME_FAV, _RAMAN_MIXED, _page_frames as _en_page_frames, _raman_md,
)
from test_rashifal_2027_claims import (  # noqa: E402,F401  #2073 (Hindi): the shared choice of what each block says, helpers only
    _OVERLAY_TEXT, _block_items, _house_gloss, _summary_facts,
)

from test_rashifal_2027_readings_2073 import (  # noqa: E402,F401  #2073 (Hindi): the ENGLISH page's items, helpers only, never its tests
    E3_J_IN_7 as _EN_E3_J_IN_7, E3_J_LOOKS_7 as _EN_E3_J_LOOKS_7, E3_S_IN_7 as _EN_E3_S_IN_7, E4_S_IN_1 as _EN_E4_S_IN_1,
    S_REST as _EN_S_REST, _ASP as _EN_ASP, _OCC as _EN_OCC, _TARGET as _EN_TARGET, _dated as _en_dated,
    _items as _en_items, _sections as _en_sections, _when_windows as _en_when_windows,
)

ROOT = Path(__file__).resolve().parent.parent
HI_PATH = "/hi/rashifal/2027"
EN_PATH = "/rashifal/2027"

# One place for every Hindi word the table and the Sade Sati sentence use. The right-hand sides are typed
# here, and `test_every_hindi_term_is_the_repos_own` pins each to the i18n key or table it was taken from.
HI = {
    "favourable": "अनुकूल",            # i18n favorability_favorable
    "unfavourable": "अनुकूल नहीं",      # NO precedent: favorability_favorable + a negation (UNREVIEWED)
    "house": "भाव",                    # i18n computed_for ("भाव {lagna}")
    "sade_sati": "साढ़े साती",           # i18n sade_sati_title
    "rising": "आरोही चरण",              # i18n sade_sati_rising_title
    "peak": "मध्य चरण",                # i18n sade_sati_peak_title (the repo's Hindi for the peak phase)
    "setting": "अवरोही चरण",            # i18n sade_sati_setting_title
    "Saturn": "शनि",                   # i18n _PLANET_NAMES_HI
    "Jupiter": "गुरु",                  # i18n _PLANET_NAMES_HI
    "Rahu": "राहु",                    # i18n _PLANET_NAMES_HI
    "Ketu": "केतु",                    # i18n _PLANET_NAMES_HI
    "Ashtama Shani": "अष्टम शनि",       # leading words of i18n bs_ashtama_shani
    "Kantaka Shani": "कण्टक शनि",       # leading words of i18n bs_kantaka_shani
    "modern usage": "आधुनिक प्रचलन",     # NO precedent as a phrase: आधुनिक (num_caveat_body_1) + प्रचलन (num_caveat_body_2)
    "moon_signs": "चंद्र राशियाँ",       # चंद्र राशि: rashifal_unknown_msg; राशियाँ: rashifal_all_12
    "rashi": "राशि",                   # rashifal_unknown_msg
    "from": "से",
    "to": "तक",
    "and": "और",
    "in": "में",
    "also": "तथा",
    "outside": "बाहर",                 # i18n has बाहर; the sentence is "साढ़े साती से बाहर है"
    # #1979, the FAQ under the article: none of these has an i18n precedent (UNREVIEWED)
    "faq heading": "अक्सर पूछे जाने वाले प्रश्न",
    "faq q1": "कौन सी चंद्र राशियाँ साढ़े साती में हैं",
    "faq q2": "मेरी चंद्र राशि कौन सी है",
    "faq q3": "राहु और केतु कहाँ हैं",
    "counted from moon": "यह चंद्र राशि से गिनी जाती है, सूर्य राशि से नहीं",
    "moon sign defined": "वह राशि है जिसमें जन्म के समय चंद्रमा था",
    "true node clause": "जो इस साइट की कुंडलियों में लिया जाता है",
    # #1978, the life-area blocks. The words below WITH a precedent are pinned in the vocabulary test; the five
    # without one (astro-auditor ruling on the Hindi gloss) are UNREVIEWED.
    "or": "या",                        # i18n has it as a whole word
    "profession": "व्यवसाय",            # NO precedent as a whole word (UNREVIEWED); the label and the 10th-house gloss
    "body": "शरीर",                    # NO precedent (UNREVIEWED)
    "mother": "माता",                  # NO precedent (UNREVIEWED)
    "purva punya": "पूर्वपुण्य",         # NO precedent (UNREVIEWED)
}
UNREVIEWED = ("अनुकूल नहीं", "आधुनिक प्रचलन", HI["faq heading"], HI["faq q1"], HI["faq q2"], HI["faq q3"],
              HI["counted from moon"], HI["moon sign defined"], HI["true node clause"],
              HI["profession"], HI["body"], HI["mother"], HI["purva punya"])
_MODERN_HI = {8: HI["Ashtama Shani"], 4: HI["Kantaka Shani"]}


def _hindi_months() -> tuple[str, ...]:
    from astro_ai.routes.deps import _HINDI_MONTHS

    return _HINDI_MONTHS


def _month_rx() -> str:
    return "|".join(_hindi_months()[1:])


def _hindi_name(sign: str) -> str:
    from astro_ai.i18n import translate

    return translate("hi", f"rashi_name_{sign.lower()}")


# --------------------------------------------------------------------------- the emitter

def _hi_date(d) -> str:
    return f"{d.day} {_hindi_months()[d.month]}"


def _hi_flag(house: int) -> str:
    if house in _PHASE_BY_HOUSE:
        return f"{HI['sade_sati']} {HI[_PHASE_BY_HOUSE[house]]}"
    if house in _MODERN_HI:
        return f"{HI['modern usage']}: {_MODERN_HI[house]}"
    return ""


def _hi_line(house: int, favourable: set[int], start, flag: str = "") -> str:
    return (f"{HI['house']} {house} {HI[_verdict(house, favourable)]}"
            + (f", {_hi_date(start)} {HI['from']}" if start else "") + (f", {flag}" if flag else ""))


def _hi_row_html(i: int) -> str:
    moon = ZODIAC[i]
    o = _oracle(moon)
    sat = "<br>".join(_hi_line(h, SATURN_FAVOURABLE, s, _hi_flag(h)) for s, h in o["Saturn"])
    jup = "<br>".join(_hi_line(h, JUPITER_FAVOURABLE, s) for s, h in o["Jupiter"])
    rahu, ketu = o["nodes"]
    nodes = "<br>".join(f"{HI[n]} {HI['house']} {h} {HI[_verdict(h, RAHU_FAVOURABLE)]}"
                        for n, h in (("Rahu", rahu), ("Ketu", ketu)))
    return (f'      <tr id="{moon.lower()}" class="border-t border-bhagya-line align-top scroll-mt-20">\n'
            f'        <th scope="row" class="py-2 pr-3 text-left font-semibold text-bhagya-ink whitespace-nowrap">'
            f'{_hindi_name(moon)}<br><span class="text-xs font-normal text-bhagya-muted">{moon} · {SANSKRIT[i]}'
            f'</span></th>\n'
            f'        <td class="py-2 pr-3">{sat}</td>\n'
            f'        <td class="py-2 pr-3">{jup}</td>\n'
            f'        <td class="py-2">{nodes}</td>\n'
            f'      </tr>')


def _sade_runs(moon: str) -> list[tuple]:
    """[(in Sade Sati?, start, end)] for Saturn through 2027, adjacent stretches of one kind merged."""
    stretches = _oracle(moon)["Saturn"]
    runs: list[tuple] = []
    for (start, end), (_, house) in zip(_windows(stretches), stretches):
        inside = house in _PHASE_BY_HOUSE
        if runs and runs[-1][0] == inside:
            runs[-1] = (inside, runs[-1][1], end)
        else:
            runs.append((inside, start, end))
    return runs


def _hi_join(parts: list[str]) -> str:
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + f" {HI['and']} " + parts[-1]


def _hi_glance() -> str:
    """The Sade Sati sentences, from the ephemeris. Only the three shapes that occur in 2027 are written:
    in it all year, in it except for one window, or in it for one window. A fourth shape raises here
    rather than being worded by guesswork."""
    whole, windowed, outside = [], [], []
    for moon in _sade_sati_signs():
        runs = _sade_runs(moon)
        name = _hindi_name(moon)
        ins = [r for r in runs if r[0]]
        if len(runs) == 1:
            whole.append(name)
        elif runs[0][0] and len(runs) == 3 and runs[1][1] and runs[1][2]:
            whole.append(name)
            outside.append(f"{_hi_date(runs[1][1])} {HI['from']} {_hi_date(runs[1][2])} {HI['to']} "
                           f"{name} {HI['rashi']} {HI['sade_sati']} {HI['from']} {HI['outside']} है।")
        elif len(ins) == 1 and not runs[0][0] and ins[0][1] and ins[0][2]:
            windowed.append(f"{name} {HI['rashi']} {_hi_date(ins[0][1])} {HI['from']} {_hi_date(ins[0][2])} "
                            f"{HI['to']}")
        else:
            raise AssertionError(f"{moon}: a Sade Sati shape the sentence has no wording for: {runs}")
    n = len(whole) + len(windowed)
    first = (f"2027 {HI['in']} {n} {HI['moon_signs']} किसी न किसी समय {HI['sade_sati']} {HI['in']} हैं: "
             f"{_hi_join(whole)}")
    if windowed:
        first += f", {HI['also']} {_hi_join(windowed)}"
    return " ".join([first + "।"] + outside)


# --------------------------------------------------------------------------- #1978: the six life areas (emitter)

_HI_LABELS = {"Career": HI["profession"], "Money": "धन", "Marriage and partnerships": "विवाह और रिश्ते",
              "Health": "स्वास्थ्य", "Family": "परिवार", "Luck": "भाग्य"}
# English gloss word -> Hindi, from the astro-auditor ruling. `career` is dropped (करियर is barred), never replaced:
# dropping a word keeps the Hindi a subset of the English, adding one with no English counterpart would not.
_HI_GLOSS = {"profession": HI["profession"], "karma": "कर्म", "service": "सेवा", "wealth": "धन", "income": "आय",
             "gains": "लाभ", "marriage": "विवाह", "body": HI["body"], "health": "स्वास्थ्य", "family": "परिवार",
             "speech": "वाणी", "mother": HI["mother"], "fortune": "भाग्य", "purva punya": HI["purva punya"]}
_HI_GLOSS_DROPPED = ("career",)
_HI_H2 = "जीवन के छह क्षेत्र, चंद्र राशि से पढ़े गए"
_HI_SIGNS_H2 = "हर चंद्र राशि का राशिफल 2027"
# The Rahu/Ketu declaration (astro-auditor ruling 2026-12-22). It names no author or book, as in English.
_HI_RK_DECL = ("यह पृष्ठ राहु और केतु के लिए शास्त्रीय ग्रंथ की एक ही सूची को दोनों के लिए लेता है। एक अन्य ग्रंथ केतु को "
               "मंगल की तरह पढ़ता है; यहाँ केतु के लिए दिए शब्द केवल पहले ग्रंथ का अनुसरण करते हैं।")
# #2073 (Hindi slice): everything below is typed from the astro-auditor's Hindi ruling (2026-12-22, /tmp/2073-hi-ruling.md,
# decision record docs/decisions/2026-12-22-2073-hindi-readings.md). Every sentence renders an English clause the auditor
# ruled earlier, keyed by the SAME id as the English tables in tests/test_rashifal_2027_claims.py. The Hindi is NOT reviewed
# by a native reader (tracked in #2079). `data/` was ABSENT: the quotes are checked only against vedic_reference.md.
_HI_INTRO = (
    "हर क्षेत्र उस भाव या उन भावों से पढ़ा जाता है जो शास्त्रीय ग्रंथ उसे देते हैं, और भाव आपकी चंद्र राशि से गिने जाते हैं, "
    "कुंडली के लग्न से नहीं। हर क्षेत्र के नीचे के वाक्य बताते हैं कि 2027 में शनि, गुरु, राहु और केतु में से कौन उन भावों में है "
    "या उन पर दृष्टि डालता है, और यह कब बदलता है; ऊपर की तालिका हर स्थिति को आँकती है। हर क्षेत्र के नीचे \"स्रोत\" खोलकर "
    "शास्त्रीय ग्रंथ के फल पढ़े जा सकते हैं।",
    # #2075: the one-clause disclosure that the quoted phrases are a rendering of the English text, never the book's Hindi.
    "उद्धरण चिह्नों में दिए वाक्यांश शास्त्रीय ग्रंथ के अंग्रेज़ी पाठ का हमारा हिंदी अनुवाद हैं, ग्रंथ की अपनी हिंदी पंक्तियाँ नहीं।",
    _HI_RK_DECL,
    "जन्म कुंडली और दशा पहले आती हैं, और यह पृष्ठ केवल चंद्र राशि का उपयोग करता है। केवल शनि, गुरु, राहु और केतु गिने जाते हैं: "
    "शास्त्रीय तालिका शेष पाँच ग्रहों को भी आँकती है, जिनका यहाँ उपयोग नहीं किया गया है।",
    "प्रयुक्त भाव, और शास्त्रीय ग्रंथ हर एक के बारे में क्या कहते हैं:",
)
_HI_SECTION_LEAD = ("“ग्रह दर ग्रह” के अंदर हर चंद्र राशि के लिए पहले उस वर्ष का संक्षेप है, फिर छह जीवन क्षेत्र, हर एक के साथ एक बंद स्रोत टिप्पणी; "
                    "उसे खोलकर पढ़ें।")
# The Source <summary> carries the disclosure too: a visitor who opens a fold from a deep link never saw the intro.
_HI_SOURCE_SUMMARY = "स्रोत (हिंदी अनुवाद)"
_HI_MIXED_TAIL = "ग्रंथ इस स्थिति के लिए दोनों ओर संकेत करता है"
# (planet or "nodes", house) -> the clause inserted before "से जोड़ता है"; the mixed cells' tail is added by the renderer.
_HI_E1 = {
    ("Jupiter", 1): "यात्रा और कुछ बेचैनी से, और साथ ही पुरस्कार",
    ("Jupiter", 2): "मुनाफ़ा और धन में लाभ",
    ("Jupiter", 4): "हानि और व्यय के रूप में धन के बाहर जाने",
    ("Jupiter", 5): "सुख, संतान के जन्म और आनंद",
    ("Jupiter", 6): "उदासी और अप्रसन्नता",
    ("Jupiter", 7): "अच्छे स्वास्थ्य और अच्छे भाग्य",
    ("Jupiter", 9): "धन तक पहुँच से, और साथ ही पद और प्रतिष्ठा खोने के जोखिम",
    ("Jupiter", 10): "अलगाव से, और स्वास्थ्य तथा धन की कुछ हानि",
    ("Jupiter", 11): "मुनाफ़ा और हाथ में लिए कामों में सफलता",
    ("Saturn", 1): "जोखिम और धन की कुछ हानि",
    ("Saturn", 2): "उदासी और दुर्घटनाओं",
    ("Saturn", 4): "व्यय, कुछ बीमारी और चिंता",
    ("Saturn", 5): "उदासी और कुछ परेशानी",
    ("Saturn", 6): "सुख और संपत्ति तक पहुँच",
    ("Saturn", 7): "मन और शरीर पर दबाव, और काफ़ी कठिनाई",
    ("Saturn", 9): "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य",     # दुर्भाग्य: the ruling allows it here, by exact count (4 on the page)
    ("Saturn", 10): "धन की हानि",
    ("Saturn", 11): "कठोरता से, और साथ ही धन तक पहुँच",
    ("nodes", 1): "खराब स्वास्थ्य और बेचैनी",
    ("nodes", 2): "धन की हानि, कहासुनी और ग़लतफ़हमियों",
    ("nodes", 4): "बीमारी, जोखिम और उदासी",
    ("nodes", 5): "आर्थिक हानि और चिंता",
    ("nodes", 6): "आनंद और सुख",
    ("nodes", 7): "हानि और बेचैनी",
    ("nodes", 9): "कहासुनी, मानसिक चिंता और हानि",
    ("nodes", 10): "दूसरों के साथ मनमुटाव",
    ("nodes", 11): "सुख और धन के मिलने",
}
_HI_E2_CLAUSE = {  # planet -> (one house, several houses)
    "Jupiter": ("गुरु एक स्वाभाविक सौम्य ग्रह है; इस भाव पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है",
                "गुरु एक स्वाभाविक सौम्य ग्रह है; इन भावों पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है"),
    "Saturn": ("शनि अनुशासन और देरी का प्रतीक है; इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं",
               "शनि अनुशासन और देरी का प्रतीक है; इन भावों से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं"),
}
_HI_E2_ADDON = {"Jupiter": {2: "धन और परिवार", 5: "संतान", 9: "भाग्य", 11: "लाभ"}, "Saturn": {6: "सेवा"}}
_HI_OVERLAY = {  # the same ids as the English `_OVERLAY_TEXT`; the emitter adds the closing danda
    "E3_JUPITER_IN_7": "शास्त्रीय परंपरा गुरु के भाव 7 में गोचर को विवाह के लिए देखे जाने वाले संकेतों में से एक गिनती है, दशा के साथ",
    "E3_JUPITER_LOOKS_AT_7": "शास्त्रीय परंपरा भाव 7 पर गुरु की दृष्टि को विवाह के लिए सहायक मानती है",
    "E3_SATURN_IN_7": "एक अन्य शास्त्रीय ग्रंथ शनि के भाव 7 में होने को ऐसा समय मानता है जिसमें किसी रिश्ते या विवाह पर दबाव पड़ सकता है",
    "E4_SATURN_IN_1": "एक अन्य शास्त्रीय ग्रंथ जोड़ता है कि चंद्र राशि पर शनि का गोचर कुंठा और निरुत्साह पैदा कर सकता है",
}
_HI_S_REST = "वर्ष के अन्य समय में शनि, गुरु, राहु या केतु में से कोई भी इन भावों में नहीं है और न ही उन पर दृष्टि डालता है।"
# vedic_reference.md section 25.3 (Rao), the first sentence only, as the English `_RULE_LINE` quotes it.
_HI_RULE_LINE = ('गोचर के लिए एक अन्य शास्त्रीय ग्रंथ का नियम: "गोचर में कोई ग्रह जिस राशि में स्थित होता है या जिस पर दृष्टि डालता है, '
                 'वह जन्म कुंडली में उस राशि में स्थित भावों और ग्रहों से सूचित विषयों को प्रभावित करता है।"')
_HI_NUMBER = ("शून्य", "एक", "दो", "तीन", "चार")
# #1978 (Raman's per-house results, in Hindi; astro-auditor ruling 2026-12-22). Keyed by (list, house), never by the
# English quote, because quotes repeat in part across lists. The 27 phrases are the ruling's, typed once; houses 3, 8 and
# 12 have none because they are in no life area. English money AND wealth are deliberately collapsed to धन (ruling).
# `data/` is absent on the loop's runners: nothing here was checked against the book, only against section 2A-quater.
_HI_RAMAN: dict[tuple[str, int], str] = {
    ("Jupiter", 1): "यात्रा और भय, पुरस्कार",
    ("Jupiter", 2): "मुनाफ़ा और धन का लाभ",
    ("Jupiter", 4): "धन की हानि और व्यय",
    ("Jupiter", 5): "सुख, संतान का जन्म और आनंद",
    ("Jupiter", 6): "शोक और संताप",
    ("Jupiter", 7): "अच्छा स्वास्थ्य और भाग्य",
    ("Jupiter", 9): "धन तक पहुँच और पद तथा प्रतिष्ठा खोने का जोखिम",
    ("Jupiter", 10): "अलगाव, स्वास्थ्य और धन की हानि",
    ("Jupiter", 11): "मुनाफ़ा और हाथ में लिए गए कार्यों में सफलता",
    ("Saturn", 1): "खतरा और धन की हानि",
    ("Saturn", 2): "दुख और दुर्घटनाएँ",
    ("Saturn", 4): "व्यय, बीमारी और चिंता",
    ("Saturn", 5): "शोक और परेशानी",
    ("Saturn", 6): "सुख और संपत्ति तक पहुँच",
    ("Saturn", 7): "मानसिक और शारीरिक पीड़ा तथा बड़ा कष्ट",
    ("Saturn", 9): "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य",   # दुर्भाग्य is on _HI_BANNED: kept literal (ruling)
    ("Saturn", 10): "धन की हानि",
    ("Saturn", 11): "क्रूरता और धन तक पहुँच",
    ("nodes", 1): "बीमारी और भय",
    ("nodes", 2): "धन की हानि, झगड़े और ग़लतफ़हमियाँ",
    ("nodes", 4): "बीमारी, खतरा और दुख",
    ("nodes", 5): "आर्थिक हानि और चिंता",
    ("nodes", 6): "आनंद और सुख",
    ("nodes", 7): "हानि और भय",
    ("nodes", 9): "झगड़े, मानसिक चिंता और हानि",
    ("nodes", 10): "शत्रुता",
    ("nodes", 11): "सुख और धन की प्राप्ति",
}
_HI_FRAME_TAIL = "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।"
_HI_MIXED = ("शास्त्रीय गोचर तालिका इस स्थिति को {v} गिनती है, पर उसी ग्रंथ का इसके लिए बताया गया फल दोनों ओर संकेत करता है; "
             "यह पृष्ठ दोनों में सामंजस्य नहीं बिठाता।")
_HI_H3_CLASS = "font-marcellus text-xl text-bhagya-ink mt-4 mb-1"
_HI_H4_CLASS = "font-semibold text-bhagya-ink mt-4 mb-1"


def _hi_when(wins: list[tuple]) -> str:
    out = []
    for start, end in wins:
        if start is None and end is None:
            out.append("पूरे वर्ष")
        elif start is None:
            out.append(f"{_hi_date(end)} {HI['to']}")
        elif end is None:
            out.append(f"{_hi_date(start)} {HI['from']}")
        else:
            out.append(f"{_hi_date(start)} {HI['from']} {_hi_date(end)} {HI['to']}")
    return f" {HI['and']} ".join(out)


def _hi_area_heading(label: str, houses: tuple) -> str:
    return f"{_HI_LABELS[label]} (चंद्र राशि से {HI['house']} {f' {HI['and']} '.join(str(h) for h in houses)})"


def _hi_house_gloss(house: int) -> str:
    """The English `_house_gloss` words in the same order, each through `_HI_GLOSS`; `career` is dropped (करियर is barred)."""
    return ", ".join(_HI_GLOSS[w] for w in _house_gloss(house).split(", ") if w not in _HI_GLOSS_DROPPED)


def _hi_occupation(key: str, house: int, wins: list[tuple], node: str) -> str:
    clause = _HI_E1[(key, house)]
    lead = f"आपकी चंद्र राशि से गिने {HI['house']} {house} {HI['in']}"
    if key == "nodes":
        out = f"{lead} {HI[node]} पूरे वर्ष है; शास्त्रीय ग्रंथ की राहु और केतु की एक ही सूची इसे {clause} से जोड़ती है।"
    else:
        out = f"{lead} {HI[key]} {_hi_when(wins)} है; शास्त्रीय ग्रंथ इसे {clause} से जोड़ता है।"
    return out + (f" {_HI_MIXED_TAIL}।" if (key, house) in _RAMAN_MIXED else "")


def _hi_aspect(planet: str, targets: dict) -> str:
    parts = [f"{HI['house']} {t} ({_hi_house_gloss(t)}) पर {_hi_when(w)}" for t, w in targets.items()]
    clause = _HI_E2_CLAUSE[planet][1 if len(targets) > 1 else 0]
    addons = [(t, _HI_E2_ADDON[planet][t]) for t in targets if t in _HI_E2_ADDON[planet]]
    if addons:
        if len(targets) > 1:
            clause += f", और {HI[planet]} " + _hi_join([f"{HI['house']} {t} के लिए {x} का" for t, x in addons]) + " भी प्रतीक है"
        else:
            clause += f", और {HI[planet]} {addons[0][1]} का भी प्रतीक है"
    return f"{HI[planet]} की दृष्टि आपकी चंद्र राशि से गिने {', और '.join(parts)} भी रहती है: {clause}।"


def _hi_render_item(item: tuple) -> str:
    kind = item[0]
    if kind == "occ":
        return _hi_occupation(item[1], item[2], item[3], item[4])
    if kind == "asp":
        return _hi_aspect(item[1], item[2])
    if kind == "overlay":
        return _HI_OVERLAY[item[1]] + "।"
    return _HI_S_REST


def _hi_summary_heading(moon: str) -> str:
    return f"{_hindi_name(moon)} {HI['rashi']} के रूप में आपका 2027"


def _hi_summary_parts(moon: str, o: dict) -> list[str]:
    """The four summary sentences in Hindi, from the same `_summary_facts` the English summary reads."""
    f = _summary_facts(moon, o)
    name = f"{_hindi_name(moon)} {HI['rashi']}"
    s1 = (f"शनि, गुरु, राहु और केतु में से जितने ग्रह आपकी चंद्र राशि से शास्त्रीय तालिका के अनुसार अनुकूल भाव में हैं, उनकी गिनती "
          f"2027 शुरू होने पर {_HI_NUMBER[f['k0']]} है और वर्ष के अंत में {_HI_NUMBER[f['k5']]}; यह तालिका के आकलनों की गिनती है, "
          f"कोई अंक नहीं।")
    jup = f["jup"]
    where = (f"{HI['house']} {jup[0][1]} से {HI['house']} {jup[1][1]} {HI['in']} {_hi_date(jup[1][0])} को, {HI['house']} {jup[2][1]} "
             f"{HI['in']} {_hi_date(jup[2][0])} को और {HI['house']} {jup[3][1]} {HI['in']} {_hi_date(jup[3][0])} को")
    if f["changes"]:
        tail = ("; तालिका में उसकी गिनती "
                + _hi_join([f"{_hi_date(d)} को {HI[a]} से {HI[b]} में" for d, a, b in f["changes"]]) + " बदलती है।")
    else:
        tail = f"; तालिका में उसकी गिनती नहीं बदलती; वह {HI[_verdict(jup[0][1], JUPITER_FAVOURABLE)]} है।"
    s2 = (f"आपकी चंद्र राशि से गिनने पर गुरु, जिसे शास्त्रीय ग्रंथ वर्ष के प्रभाव के लिए पढ़ते हैं, {where} जाता है{tail}")
    if f["sade_sati"]:
        parts = [f"{_hi_when([w])} " + (f"{HI['sade_sati']} के {HI[_PHASE_BY_HOUSE[h]]} {HI['in']}" if h in _PHASE_BY_HOUSE
                                       else f"{HI['sade_sati']} {HI['from']} {HI['outside']}")
                 for w, (_, h) in zip(_windows(f["saturn"]), f["saturn"])]
        s3 = f"{name} वालों के लिए, शनि {_hi_join(parts)} है। साढ़े साती मन पर बोझ डाल सकती है; चंद्रमा मन का प्रतीक है।"
    else:
        s3 = (f"{name} वालों पर 2027 में {HI['sade_sati']} लागू नहीं होती: शनि चंद्र राशि से {HI['house']} 12, 1 या 2 में कभी नहीं "
              f"रहता।")
    s4 = (f"बदलाव की तारीख़ें 25 जनवरी, 3 जून, 26 जून, 20 अक्टूबर और 26 नवंबर हैं, जब गुरु या शनि भाव बदलता है; राहु आपकी चंद्र राशि "
          f"से {HI['house']} {f['rahu']} {HI['in']} और केतु {HI['house']} {f['ketu']} {HI['in']} पूरे वर्ष रहता है।")
    return [s1, s2, s3, s4]


def _hi_raman_frame(kind: str, house: int) -> str:
    """`kind` is Saturn, Jupiter or "nodes". The Hindi gloss is dropped (subset rule); a missing (kind, house) is a
    KeyError, never an empty quote. Never names which node, and adds no reading: the quote is the classical text's."""
    quote = _HI_RAMAN[(kind, house)]
    if kind == "nodes":
        frame = f'शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची {HI["house"]} {house} के लिए "{quote}" बताती है। {_HI_FRAME_TAIL}'
    else:
        frame = f'शास्त्रीय ग्रंथ में {HI["house"]} {house} {HI["in"]} {HI[kind]} का फल "{quote}" बताया गया है। {_HI_FRAME_TAIL}'
    if (kind, house) in _RAMAN_MIXED:
        frame += " " + _HI_MIXED.format(v=HI[_verdict(house, _FRAME_FAV[kind])])
    return frame


def _hi_raman_frames(o: dict, houses: tuple) -> list[str]:
    """One frame per (planet, house) placed in the area's houses, in the page's planet order, the same selection as the
    English `_raman_frames`. Saturn in the 10th for two windows is ONE frame."""
    only, out, nodes = set(houses), [], 0
    for name, stretches, _ in _planets(o):
        for house in _groups(stretches, only):
            nodes += name in ("Rahu", "Ketu")
            out.append(_hi_raman_frame("nodes" if name in ("Rahu", "Ketu") else name, house))
    assert nodes <= 1, "both nodes in one block: the frame would have to say which is which"
    return out


def _hi_source_fold(o: dict, houses: tuple, rule: bool) -> list[str]:
    inner = [f"      <p>{frame}</p>" for frame in _hi_raman_frames(o, houses)]
    if rule:
        inner.append(f"      <p>{_HI_RULE_LINE}</p>")
    return ['    <details class="mb-2">',
            f'      <summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">{_HI_SOURCE_SUMMARY}</summary>',
            *inner, "    </details>"]


def _hi_section(i: int) -> str:
    """One sign: the h3 (no id), the summary, then six x (h4, the readings, one closed Source fold). The choice of what each
    block says is the English `_block_items`; only the wording is Hindi. Never catches: an unknown key is a KeyError."""
    moon = ZODIAC[i]
    o = _oracle(moon)
    out = [f'    <h3 class="{_HI_H3_CLASS}">{_hindi_name(moon)} {HI["rashi"]}</h3>',
           f'    <h4 class="{_HI_H4_CLASS}">{_hi_summary_heading(moon)}</h4>',
           f"    <p>{' '.join(_hi_summary_parts(moon, o))}</p>"]
    for label, houses in _AUDITOR_AREAS:
        b = _block_items(moon, o, label, houses)
        out.append(f'    <h4 class="{_HI_H4_CLASS}">{_hi_area_heading(label, houses)}</h4>')
        out.append(f"    <p>{' '.join(_hi_render_item(item) for item in b['items'])}</p>")
        out.extend(_hi_source_fold(o, houses, b["rule"]))
    return "\n".join(out)


def _hi_key_line(label: str, houses: tuple) -> str:
    parts = [f"{HI['house']} {h} (" + ", ".join(_HI_GLOSS[w] for w in _AUDITOR_GLOSS[label][h]
                                              if w not in _HI_GLOSS_DROPPED) + ")" for h in houses]
    return f"{_HI_LABELS[label]}: चंद्र राशि से {f' {HI['and']} '.join(parts)}।"


def _hi_areas_html() -> str:
    """Everything after the typed h2 and intro: the key, the section lead, then 12 x (h3 + summary + six readings)."""
    items = "\n".join(f"      <li>{_hi_key_line(label, houses)}</li>" for label, houses in _AUDITOR_AREAS)
    key = f'    <ul class="list-disc pl-6 space-y-2">\n{items}\n    </ul>\n\n    <p>{_HI_SECTION_LEAD}</p>'
    return key + "\n\n" + "\n\n".join(_hi_section(i) for i in range(12))


def _hi_intro_html() -> str:
    return (f'    <h2 class="font-marcellus text-2xl text-bhagya-ink pt-4">{_HI_H2}</h2>\n\n'
            + "\n\n".join(f"    <p>{p}</p>" for p in _HI_INTRO))


def _main() -> None:
    print("<!-- TABLE ROWS -->")
    print("\n".join(_hi_row_html(i) for i in range(12)))
    print("<!-- SADE SATI GLANCE -->")
    print(_hi_glance())
    print("<!-- INTRO -->")
    print(_hi_intro_html())
    print("<!-- LIFE AREAS -->")
    print(_hi_areas_html())


# --------------------------------------------------------------------------- page parsing

def _gate():
    spec = importlib.util.spec_from_file_location("verify_hindi_surface", ROOT / "scripts" / "verify_hindi_surface.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _hi_html(client) -> str:
    r = client.get(HI_PATH, follow_redirects=False)
    assert r.status_code == 200, (r.status_code, r.headers.get("location"))
    return strip_stories(r.text)        # the stories have their own checks (test_rashi_story.py)


def _main_region(html: str) -> str:
    assert len(re.findall(r'<main\b[^>]*\bid="main-content"', html)) == 1, "one <main id=main-content>"
    return re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S).group(1)


def _hi_table(html: str) -> dict[str, dict]:
    """English sign -> {'names': (hindi, english, sanskrit), 'Saturn': [line, ...], 'Jupiter': [...], 'nodes': [...]}."""
    body = re.search(r"<tbody>(.*?)</tbody>", _main_region(html), re.S)
    assert body, "no <tbody> in the Hindi hub table"
    out = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body.group(1), re.S):
        th = re.search(r'<th scope="row"[^>]*>\s*([^<]+?)\s*<br>\s*<span[^>]*>([A-Za-z]+) · ([A-Za-z]+)</span>\s*</th>', tr)
        assert th, tr[:160]
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        assert len(cells) == 3, (th.group(1), len(cells))
        split = lambda c: [_plain(x) for x in re.split(r"<br\s*/?>", c)]  # noqa: E731
        out[th.group(2)] = {"names": (th.group(1), th.group(2), th.group(3)), "Saturn": split(cells[0]),
                            "Jupiter": split(cells[1]), "nodes": split(cells[2])}
    return out


def _hi_line_rx() -> re.Pattern:
    return re.compile(rf"^{HI['house']} (\d+) ({HI['unfavourable']}|{HI['favourable']})"
                      rf"(?:, (\d{{1,2}}) ({_month_rx()}) {HI['from']})?(?:, (.*))?$")


def _flag_to_english(flag: str | None) -> str | None:
    """Hindi flag -> the English page's flag, so the two parsed tables can be compared for equality."""
    if flag is None:
        return None
    for phase in ("rising", "peak", "setting"):
        if flag == f"{HI['sade_sati']} {HI[phase]}":
            return f"Sade Sati {phase} phase"
    for name, hi in (("Ashtama Shani", HI["Ashtama Shani"]), ("Kantaka Shani", HI["Kantaka Shani"])):
        if flag == f"{HI['modern usage']}: {hi}":
            return f"modern usage: {name}"
    raise AssertionError(f"Hindi flag not in the pinned vocabulary: {flag!r}")


def _hi_parse_line(line: str) -> dict:
    """Same dict shape as `_parse_line` (house, verdict, start, flag), verdict and flag in English words."""
    m = _hi_line_rx().match(line)
    assert m, f"Hindi table line not in the pinned grammar: {line!r}"
    start = None
    if m.group(3):
        start = datetime(2027, list(_hindi_months()).index(m.group(4)), int(m.group(3)), tzinfo=IST)
    verdict = "favourable" if m.group(2) == HI["favourable"] else "unfavourable"
    return {"house": int(m.group(1)), "verdict": verdict, "start": start, "flag": _flag_to_english(m.group(5))}


_EN_NODE = re.compile(r"^(Rahu|Ketu) (\d+)(?:st|nd|rd|th) (favourable|unfavourable)$")


def _en_nodes(lines: list[str]) -> list[tuple]:
    return [(m.group(1), int(m.group(2)), m.group(3)) for m in (_EN_NODE.match(x) for x in lines)]


def _hi_nodes(lines: list[str]) -> list[tuple]:
    out = []
    for line in lines:
        m = re.match(rf"^({HI['Rahu']}|{HI['Ketu']}) {HI['house']} (\d+) ({HI['unfavourable']}|{HI['favourable']})$", line)
        assert m, f"Hindi node line not in the pinned grammar: {line!r}"
        out.append(("Rahu" if m.group(1) == HI["Rahu"] else "Ketu", int(m.group(2)),
                    "favourable" if m.group(3) == HI["favourable"] else "unfavourable"))
    return out


def _hindi_text(html: str) -> str:
    return _plain(_main_region(html))


# --------------------------------------------------------------------------- vocabulary

def test_every_hindi_term_is_the_repos_own():
    """Each word in `HI` is the string the repo already ships, or is named in UNREVIEWED."""
    from astro_ai.i18n import _PLANET_NAMES_HI, translate

    t = lambda k: translate("hi", k)  # noqa: E731
    assert HI["favourable"] == t("favorability_favorable")
    assert HI["sade_sati"] == t("sade_sati_title")
    assert HI["rising"] == t("sade_sati_rising_title")
    assert HI["peak"] == t("sade_sati_peak_title")
    assert HI["setting"] == t("sade_sati_setting_title")
    for en in ("Saturn", "Jupiter", "Rahu", "Ketu"):
        assert HI[en] == _PLANET_NAMES_HI[en], en
    assert t("bs_ashtama_shani").startswith(HI["Ashtama Shani"] + " ")
    assert t("bs_kantaka_shani").startswith(HI["Kantaka Shani"] + " ")
    assert HI["house"] in t("computed_for")
    assert "चंद्र राशि" in t("rashifal_unknown_msg") and HI["rashi"] in t("rashifal_unknown_msg")
    assert "राशियाँ" in t("rashifal_all_12")
    for word in (HI["outside"], HI["also"], HI["and"], HI["in"], HI["from"], HI["to"]):
        assert any(re.search(rf"(?<![ऀ-ॿ]){word}(?![ऀ-ॿ])", v) for v in _all_hindi_strings()), word
    # the two English words the English table pins, and the i18n keys behind the 12 sign names
    assert [translate("en", f"rashi_name_{z.lower()}") for z in ZODIAC] == ZODIAC
    # a phrase is either the repo's or declared unreviewed: nothing else may be new
    assert set(UNREVIEWED) == {HI["unfavourable"], HI["modern usage"], HI["faq heading"], HI["faq q1"], HI["faq q2"],
                               HI["faq q3"], HI["counted from moon"], HI["moon sign defined"], HI["true node clause"],
                               HI["profession"], HI["body"], HI["mother"], HI["purva punya"]}
    # #1978: the other life-area words are the repo's own, as whole words (धन is not a hit inside धनु)
    for word in (HI["or"], "धन", "कर्म", "सेवा", "आय", "लाभ", "विवाह", "साझेदारी", "परिवार", "वाणी", "भाग्य", "स्वास्थ्य"):
        assert any(re.search(rf"(?<![ऀ-ॿ]){word}(?![ऀ-ॿ])", v) for v in _all_hindi_strings()), word
    for phrase in UNREVIEWED:
        assert not any(phrase in v for v in _all_hindi_strings()), f"{phrase!r} now has a precedent: drop it from UNREVIEWED"


def _all_hindi_strings() -> list[str]:
    from astro_ai import i18n

    return list(i18n._HI.values())


def test_months_are_the_repos_hindi_months():
    months = _hindi_months()
    assert len(months) == 13 and months[0] == ""
    assert months[1] == "जनवरी" and months[6] == "जून" and months[10] == "अक्टूबर" and months[11] == "नवंबर"


# --------------------------------------------------------------------------- the table

def test_hindi_table_has_twelve_rows_in_zodiac_order_with_the_i18n_names(client):
    table = _hi_table(_hi_html(client))
    assert list(table) == ZODIAC
    for i, sign in enumerate(ZODIAC):
        assert table[sign]["names"] == (_hindi_name(sign), sign, SANSKRIT[i]), (sign, table[sign]["names"])


def test_every_hindi_saturn_and_jupiter_period_matches_the_ephemeris(client):
    """12 signs x (3 Saturn + 4 Jupiter) stretches: house, verdict and each change date (+-1 day), straight from the sky."""
    table = _hi_table(_hi_html(client))
    for moon in ZODIAC:
        for planet, fav in (("Saturn", SATURN_FAVOURABLE), ("Jupiter", JUPITER_FAVOURABLE)):
            want = _oracle(moon)[planet]
            got = [_hi_parse_line(x) for x in table[moon][planet]]
            assert len(got) == len(want), f"{moon} {planet}: {len(got)} stretches on the page, {len(want)} in the sky"
            for g, (start, house) in zip(got, want):
                assert g["house"] == house, f"{moon} {planet}: page house {g['house']}, ephemeris {house}"
                assert g["verdict"] == _verdict(house, fav), f"{moon} {planet} house {house}: {g['verdict']}"
                if start is None:
                    assert g["start"] is None, f"{moon} {planet}: first stretch carries a date"
                else:
                    assert g["start"] is not None and _within_a_day(g["start"], _dt(start)), (
                        f"{moon} {planet}: page {g['start']}, ephemeris {start}")


def test_hindi_rahu_ketu_cells_are_the_ephemeris_houses_with_table_verdicts(client):
    table = _hi_table(_hi_html(client))
    for moon in ZODIAC:
        rahu, ketu = _oracle(moon)["nodes"]
        assert _hi_nodes(table[moon]["nodes"]) == [("Rahu", rahu, _verdict(rahu, RAHU_FAVOURABLE)),
                                                    ("Ketu", ketu, _verdict(ketu, RAHU_FAVOURABLE))], moon


def test_hindi_sade_sati_and_modern_flags_follow_saturns_house(client):
    table = _hi_table(_hi_html(client))
    for moon in ZODIAC:
        for line in table[moon]["Saturn"]:
            g = _hi_parse_line(line)
            h = g["house"]
            if h in _PHASE_BY_HOUSE:
                assert g["flag"] == f"Sade Sati {_PHASE_BY_HOUSE[h]} phase", (moon, line)
            elif h in _MODERN:
                assert g["flag"] == f"modern usage: {_MODERN[h]}", (moon, line)
            else:
                assert g["flag"] is None, f"{moon}: flag on a house-{h} stretch: {line!r}"
        for line in table[moon]["Jupiter"]:
            assert _hi_parse_line(line)["flag"] is None, (moon, line)
    # the modern names never stand without the label that says they are not classical
    text = _hindi_text(_hi_html(client))
    for sentence in re.split(r"[।.]", text):
        if re.search(f"{HI['Ashtama Shani']}|{HI['Kantaka Shani']}", sentence):
            assert HI["modern usage"] in sentence, f"modern name presented as classical: {sentence!r}"
    for line in (x for rows in table.values() for x in rows["Saturn"]):
        if re.search(f"{HI['Ashtama Shani']}|{HI['Kantaka Shani']}", line):
            assert HI["modern usage"] in line, line


def test_the_hindi_table_says_what_the_english_table_says(client):
    """The same 12 x 9 cells on both pages: a house, verdict, date or flag edited on one page only goes red."""
    hi = _hi_table(_hi_html(client))
    en = _table(_page(client, SLUG))
    assert list(hi) == list(en) == ZODIAC
    for moon in ZODIAC:
        for planet in ("Saturn", "Jupiter"):
            assert [_hi_parse_line(x) for x in hi[moon][planet]] == [_parse_line(x) for x in en[moon][planet]], (moon, planet)
        assert _hi_nodes(hi[moon]["nodes"]) == _en_nodes(en[moon]["nodes"]), moon
    # #2082: the table intro is the astro-auditor's wording; the old "...गिनती हैं, घटनाओं का पूर्वानुमान नहीं" is gone
    text = _hindi_text(_hi_html(client))
    assert text.count("अनुकूल या अनुकूल नहीं का अर्थ केवल इतना है कि शास्त्रीय तालिका उस भाव को ऐसा गिनती है; यह घटनाओं का पूर्वानुमान नहीं है।") == 1
    assert "तालिका की भावों की गिनती हैं, घटनाओं का पूर्वानुमान नहीं" not in text


def test_three_typed_hindi_rows_equal_the_auditor_table(client):
    """Aries, Leo, Pisces typed from the astro-auditor ruling on #1920, in Hindi, independent of every helper."""
    table = _hi_table(_hi_html(client))
    typed = {
        "Aries": {
            "Saturn": ["भाव 12 अनुकूल नहीं, साढ़े साती आरोही चरण",
                       "भाव 1 अनुकूल नहीं, 3 जून से, साढ़े साती मध्य चरण",
                       "भाव 12 अनुकूल नहीं, 20 अक्टूबर से, साढ़े साती आरोही चरण"],
            "Jupiter": ["भाव 5 अनुकूल", "भाव 4 अनुकूल नहीं, 25 जनवरी से", "भाव 5 अनुकूल, 26 जून से",
                        "भाव 6 अनुकूल नहीं, 26 नवंबर से"],
            "nodes": ["राहु भाव 10 अनुकूल नहीं", "केतु भाव 4 अनुकूल नहीं"]},
        "Leo": {
            "Saturn": ["भाव 8 अनुकूल नहीं, आधुनिक प्रचलन: अष्टम शनि", "भाव 9 अनुकूल नहीं, 3 जून से",
                       "भाव 8 अनुकूल नहीं, 20 अक्टूबर से, आधुनिक प्रचलन: अष्टम शनि"],
            "Jupiter": ["भाव 1 अनुकूल नहीं", "भाव 12 अनुकूल नहीं, 25 जनवरी से", "भाव 1 अनुकूल नहीं, 26 जून से",
                        "भाव 2 अनुकूल, 26 नवंबर से"],
            "nodes": ["राहु भाव 6 अनुकूल", "केतु भाव 12 अनुकूल नहीं"]},
        "Pisces": {
            "Saturn": ["भाव 1 अनुकूल नहीं, साढ़े साती मध्य चरण",
                       "भाव 2 अनुकूल नहीं, 3 जून से, साढ़े साती अवरोही चरण",
                       "भाव 1 अनुकूल नहीं, 20 अक्टूबर से, साढ़े साती मध्य चरण"],
            "Jupiter": ["भाव 6 अनुकूल नहीं", "भाव 5 अनुकूल, 25 जनवरी से", "भाव 6 अनुकूल नहीं, 26 जून से",
                        "भाव 7 अनुकूल, 26 नवंबर से"],
            "nodes": ["राहु भाव 11 अनुकूल", "केतु भाव 5 अनुकूल नहीं"]},
    }
    for moon, rows in typed.items():
        for key, lines in rows.items():
            assert table[moon][key] == lines, f"{moon} {key}: {table[moon][key]} != {lines}"


# --------------------------------------------------------------------------- the Sade Sati sentence

_GLANCE = re.compile(rf"2027 {HI['in']} (\d+) {HI['moon_signs']} किसी न किसी समय {HI['sade_sati']} {HI['in']} हैं: "
                     rf"([^।]*)।")


def test_the_hindi_page_pins_who_is_in_sade_sati_in_one_sentence(client):
    # the article only: the FAQ under it (#1979) repeats this sentence, and a copy there must not vouch for the body
    text = _plain(_main_region(_hi_html(client)).split("</article>")[0])
    m = _GLANCE.search(text)
    assert m, "the Sade Sati glance sentence is missing or reworded"
    names = {n: z for z in ZODIAC for n in [_hindi_name(z)]}
    said = {names[tok] for tok in re.split(r"[\s,]+", m.group(2)) if tok in names}
    assert said == set(_sade_sati_signs()), (said, set(_sade_sati_signs()))
    assert int(m.group(1)) == len(said) == 4
    # Taurus is the one in it for only part of the year, and Aquarius the one out of it for part: the
    # windows are Saturn's two 2027 ingresses, read from the ephemeris and not from the emitter.
    days = [w for w, _ in _ingresses(swe.SATURN, 2027, 2028)]
    assert len(days) == 2
    d1, d2 = (f"{d.day} {_hindi_months()[d.month]}" for d in (days[0].date(), days[1].date()))
    assert (d1, d2) == ("3 जून", "20 अक्टूबर"), (d1, d2)
    assert f"{_hindi_name('Taurus')} {HI['rashi']} {d1} {HI['from']} {d2} {HI['to']}" in m.group(2), m.group(2)
    assert f"{d1} {HI['from']} {d2} {HI['to']} {_hindi_name('Aquarius')} {HI['rashi']} {HI['sade_sati']} {HI['from']} " \
           f"{HI['outside']} है।" in text
    # a sign named in the sentence as in it all year really is, and the two named by window really are not
    for z in said:
        runs = [h in _PHASE_BY_HOUSE for _, h in _oracle(z)["Saturn"]]
        assert any(runs), z
    assert [h for _, h in _oracle("Taurus")["Saturn"]] == [11, 12, 11]
    assert [h for _, h in _oracle("Aquarius")["Saturn"]] == [2, 3, 2]


# --------------------------------------------------------------------------- wording

# The Hindi list is written once, here. It is the English _BANNED set's counterpart (luck, remedy, career,
# gem, mantra, puja, prediction, guarantee, superlative) plus the auspicious/inauspicious words the page
# never uses because it claims nothing about auspiciousness. Word-start only, so साढ़े is not a hit for
# anything and धनु (Sagittarius) is not a hit for "धन".
_HI_BANNED = (r"शुभ", r"अशुभ", r"भाग्यशाली", r"दुर्भाग्य", r"उपाय", r"रत्न", r"करियर", r"कैरियर", r"मंत्र", r"पूजा",
              r"मुहूर्त", r"भविष्यवाणी", r"गारंटी", r"सर्वश्रेष्ठ", r"सर्वोत्तम", r"सबसे अच्छ")
_BRAND = "शुभ भाग्य"  # the site's own name (Shubh Bhagya) contains शुभ: not a claim


def test_hindi_wording_no_luck_remedy_career_or_auspiciousness_stem(client):
    text = _hindi_text(_hi_html(client)).replace(_BRAND, " ")
    # #1978 (Raman's results) and #2073: दुर्भाग्य is on _HI_BANNED and is the classical text's own word for Saturn in the 9th
    # (ruling 2026-12-22: keep it literal, never बदक़िस्मती, never edit the ban list). It may occur ONLY in four exact places: the
    # two Source frames and the two reading sentences for Saturn in the 9th (Cancer Luck and Leo Luck, from the sky). The word is
    # counted, each exact string is counted, and only then are exactly those strings stripped from the text that the unchanged
    # ban list runs over. A fifth occurrence, or one in a heading, summary, aspect sentence or overlay, stays red.
    saturn_9 = _t_hi_frame("Saturn", 9)
    reading = [m.group(0) for m in re.finditer(
        rf"आपकी चंद्र राशि से गिने भाव 9 में शनि {_hi_win_rx()}(?: {HI['and']} {_hi_win_rx()})* है; शास्त्रीय ग्रंथ इसे "
        rf"{re.escape(_T_HI_E1_SATURN_9)} से जोड़ता है।", text)]
    sky = [(m, label) for m in ZODIAC for label, houses in _AUDITOR_AREAS
           if 9 in houses and any(h == 9 for h, _ in _expected_area(m, houses).get("Saturn", []))]
    assert sky == [("Cancer", "Luck"), ("Leo", "Luck")], sky
    assert text.count("दुर्भाग्य") == 4 == text.count(saturn_9) + len(reading), (text.count("दुर्भाग्य"), text.count(saturn_9), reading)
    assert text.count(saturn_9) == 2 and len(reading) == len(sky) == 2
    text = text.replace(saturn_9, " ")
    for sentence in reading:
        text = text.replace(sentence, " ", 1)
    for stem in _HI_BANNED:
        hit = re.search(rf"(?<![ऀ-ॿ]){stem}", text)
        assert not hit, f"banned Hindi wording {hit.group(0)!r} near {text[max(0, hit.start() - 30):hit.end() + 30]!r}"
    for rx in _BANNED:
        hit = re.search(rx, text, re.I)
        assert not hit, f"banned English wording {hit.group(0)!r} on the Hindi page"
    for old in ("Arambha", "Madhya", "Uttara", "Madhyam", "आरंभ चरण", "उत्तर चरण"):
        assert old not in text, f"unsourced Sade Sati phase name {old!r} on the page"


# --------------------------------------------------------------------------- the page

def _canonical(html: str) -> str:
    return re.search(r'<link rel="canonical" href="([^"]*)', html).group(1)


def _alternates(html: str) -> list[tuple[str, str]]:
    return re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)"', html)


def test_hindi_page_head_is_hindi_and_self_canonical(client):
    html = _hi_html(client)
    gate = _gate()
    title = re.search(r"<title>([^<]*)", html).group(1)
    assert sum(1 for c in title if "ऀ" <= c <= "ॿ") >= 10, title
    meta = _htmllib.unescape(re.search(r'<meta name="description" content="([^"]*)"', html).group(1))
    assert 50 <= len(meta) <= 160, (len(meta), meta)
    assert gate._devanagari_share(meta) >= 0.5, meta
    # #2082: the description names the six life areas (the English description is the model), not only the table
    assert "छह जीवन क्षेत्रों" in meta and "साढ़े साती" in meta, meta
    h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.S)
    assert len(h1s) == 1, len(h1s)
    assert any("ऀ" <= c <= "ॿ" for c in _plain(h1s[0])), h1s[0]
    assert re.search(r'<html[^>]*lang="hi"', html)
    assert _canonical(html).endswith(HI_PATH), _canonical(html)
    assert _canonical(html)[: -len(HI_PATH)].startswith("http")


def test_hindi_and_english_hub_carry_identical_hreflang_with_slash_hrefs(client):
    en = _alternates(client.get(EN_PATH).text)
    hi = _alternates(_hi_html(client))
    assert en == hi, f"annotation sets differ:\n  en={en}\n  hi={hi}"
    got = dict(en)
    assert got.keys() == {"en-IN", "hi-IN", "x-default"}
    base = got["en-IN"][: -len(EN_PATH)]
    assert got["en-IN"] == base + EN_PATH and got["x-default"] == base + EN_PATH
    assert got["hi-IN"] == base + HI_PATH


def test_hindi_structured_data_claims_the_hindi_url_and_never_the_english_one(client):
    html = _hi_html(client)
    site = _canonical(html)[: -len(HI_PATH)]
    blocks = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    article = next((d for d in blocks if d.get("@type") == "Article"), None)
    assert article, [d.get("@type") for d in blocks]
    assert article["url"] == site + HI_PATH and article["mainEntityOfPage"]["@id"] == site + HI_PATH
    assert article["inLanguage"] == "hi"
    assert any("ऀ" <= c <= "ॿ" for c in article["headline"]), article["headline"]

    def strings(node):
        if isinstance(node, str):
            yield node
        elif isinstance(node, dict):
            for v in node.values():
                yield from strings(v)
        elif isinstance(node, list):
            for v in node:
                yield from strings(v)

    for d in blocks:
        assert site + EN_PATH not in set(strings(d)), f"{d.get('@type')} JSON-LD claims the English URL"


def test_hindi_main_has_no_english_prose_and_is_mostly_devanagari(client):
    gate = _gate()
    html = _hi_html(client)
    main = _main_region(html)
    visible = gate._visible(main)
    assert gate._english_prose(visible) == [], gate._english_prose(visible)[:2]
    assert not [s for s in gate.SENTINELS if s in visible]
    assert gate._devanagari_share(visible) >= 0.60, gate._devanagari_share(visible)
    assert len(re.findall(r"<h1\b", main)) == 1


# --------------------------------------------------------------------------- the FAQ (#1979)

def _hi_faq(html: str) -> tuple[list[tuple[str, str]], str]:
    """[(question, answer)] of the <details> after </article> inside <main>, and that region's HTML."""
    region = _main_region(html).split("</article>", 1)
    assert len(region) == 2, "the FAQ must sit after the article, inside <main>"
    after = region[1]
    # #1978: the twelve life-area folds are the only <details> allowed inside the article; any other one is still an accordion
    assert "<details" not in re.sub(r'<details class="mb-2">.*?</details>', "", region[0], flags=re.S), \
        "no accordion inside the article other than the life-area folds"
    found = re.findall(r"<details\b[^>]*>\s*<summary\b[^>]*>\s*<span>(.*?)</span>.*?</summary>\s*<div\b[^>]*>(.*?)</div>\s*</details>",
                       after, re.S)
    return [(_plain(q), _plain(a)) for q, a in found], after


def _hi_ld(html: str, kind: str) -> list[dict]:
    blocks = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    return [d for d in blocks if d.get("@type") == kind]


def _sign_names_in(text: str) -> list[str]:
    """English signs whose Hindi name occurs as a whole word in `text`, in zodiac order."""
    return [z for z in ZODIAC if re.search(rf"(?<![ऀ-ॿ]){_hindi_name(z)}(?![ऀ-ॿ])", text)]


def test_hindi_faq_is_three_entries_and_the_json_ld_says_exactly_the_visible_text(client):
    html = _hi_html(client)
    visible, after = _hi_faq(html)
    assert len(visible) == 3, visible
    assert f">{HI['faq heading']}</h2>" in after
    ld = _hi_ld(html, "FAQPage")
    assert len(ld) == 1, [d.get("@type") for d in ld]
    entities = ld[0]["mainEntity"]
    assert len(entities) == 3
    for (q, a), e in zip(visible, entities):
        assert e["@type"] == "Question" and e["acceptedAnswer"]["@type"] == "Answer"
        assert re.sub(r"\s+", " ", e["name"]).strip() == q
        assert re.sub(r"\s+", " ", e["acceptedAnswer"]["text"]).strip() == a
        assert "<" not in e["acceptedAnswer"]["text"], "the visible answer is plain text, so the JSON-LD one is too"
    assert [d["inLanguage"] for d in _hi_ld(html, "Article")] == ["hi"]
    assert HI["faq q1"] in visible[0][0] and HI["faq q2"] in visible[1][0] and HI["faq q3"] in visible[2][0]


def test_hindi_faq_q1_says_the_computed_sade_sati_signs(client):
    visible, _ = _hi_faq(_hi_html(client))
    answer = visible[0][1]
    assert _hi_glance() in answer, "the answer carries the ephemeris-computed glance sentence verbatim"
    assert _sign_names_in(answer) == [z for z in ZODIAC if z in _sade_sati_signs()]
    assert set(_sign_names_in(answer)) == {"Aries", "Taurus", "Aquarius", "Pisces"}
    assert HI["counted from moon"] in answer and "सूर्य राशि से नहीं" in answer


def test_hindi_faq_q3_signs_are_the_ephemeris_signs_and_it_carries_no_date(client):
    visible, _ = _hi_faq(_hi_html(client))
    answer = visible[2][1]
    rahu_signs, ketu_signs = set(), set()
    for i, moon in enumerate(ZODIAC):
        rahu_house, ketu_house = _oracle(moon)["nodes"]
        rahu_signs.add(ZODIAC[(i + rahu_house - 1) % 12])
        ketu_signs.add(ZODIAC[(i + ketu_house - 1) % 12])
    assert rahu_signs == {"Capricorn"} and ketu_signs == {"Cancer"}, (rahu_signs, ketu_signs)
    assert set(_sign_names_in(answer)) == {"Capricorn", "Cancer"}
    cap, can = _hindi_name("Capricorn"), _hindi_name("Cancer")
    assert re.search(rf"{HI['Rahu']} {cap} {HI['rashi']} {HI['in']} {HI['and']} {HI['Ketu']} {can} {HI['rashi']} {HI['in']}", answer), answer
    assert re.sub(r"2027", "", answer).strip() and not re.search(r"\d", answer.replace("2027", "")), "no date in the node answer"
    assert HI["true node clause"] in answer


def test_hindi_faq_dates_are_the_two_saturn_ingresses(client):
    _, after = _hi_faq(_hi_html(client))
    days = [w for w, _ in _ingresses(swe.SATURN, 2027, 2028)]
    allowed = {f"{d.day} {_hindi_months()[d.month]}" for d in (days[0].date(), days[1].date())}
    assert allowed == {"3 जून", "20 अक्टूबर"}
    said = set(re.findall(rf"\b(\d{{1,2}} (?:{_month_rx()}))", _plain(after)))
    assert said == allowed, said


def test_hindi_faq_is_a_subset_of_the_english_faq(client):
    visible, _ = _hi_faq(_hi_html(client))
    en = [(f["q"], f["a"]) for f in _article(SLUG).faqs]
    assert len(en) == len(visible) == 3
    # question for question, in order: the same sign sets, never a sign the English answer does not name
    en_signs = [{z for z in ZODIAC if re.search(rf"\b{z}\b", a)} for _, a in en]
    hi_signs = [set(_sign_names_in(a)) for _, a in visible]
    assert hi_signs[0] == en_signs[0] == {"Aries", "Taurus", "Aquarius", "Pisces"}
    assert hi_signs[2] == en_signs[2] == {"Capricorn", "Cancer"}
    assert hi_signs[1] == set() == en_signs[1]
    # nothing ahead of English: the English-only dates and the mean-node sentence stay English-only
    text = " ".join(a for _, a in visible)
    for banned in ("25 नवंबर", "24 मई", "5 दिसंबर", "2026", "2028", "mean node"):
        assert banned not in text, banned
    for needle in ("25 November 2026", "24 May 2028", "5 December 2026"):
        assert needle in en[2][1], "the English FAQ still carries the dates this Hindi FAQ omits"


def test_hindi_faq_q2_mirrors_the_english_needles(client):
    visible, _ = _hi_faq(_hi_html(client))
    answer = visible[1][1]
    en = {f["q"]: f["a"] for f in _article(SLUG).faqs}["Which Moon sign am I?"]
    assert "Janma Rashi" in en and "Sun sign" in en and "about every two and a quarter days" in en
    for needle in ("जन्म राशि", "सूर्य राशि", "सवा दो दिन", "जन्म तारीख़, समय और स्थान", "कुंडली", HI["moon sign defined"]):
        assert needle in answer, needle


def test_sitemap_lists_both_hub_urls_with_identical_hreflang_and_lastmod(client):
    xml = client.get("/sitemap.xml").text
    entries = {}
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>([^<]*)</loc>", block).group(1)
        if loc.endswith(EN_PATH):
            entries["en" if not loc.endswith("/hi" + EN_PATH) else "hi"] = block
    assert set(entries) == {"en", "hi"}, f"sitemap entries for the hub: {sorted(entries)}"
    link = lambda b: re.findall(r'<xhtml:link rel="alternate" hreflang="([^"]*)" href="([^"]*)"/>', b)  # noqa: E731
    mod = lambda b: re.findall(r"<lastmod>([^<]*)</lastmod>", b)  # noqa: E731
    assert link(entries["en"]) == link(entries["hi"]) and len(link(entries["en"])) == 3
    assert mod(entries["en"]) == mod(entries["hi"]) and len(mod(entries["en"])) == 1, (mod(entries["en"]), mod(entries["hi"]))
    assert _alternates(client.get(EN_PATH).text) == link(entries["en"])


# --------------------------------------------------------------------------- #1978: the six life areas (page tests)
#
# As in the English file, nothing below calls the emitter's `_hi_areas_html`: each test parses the PAGE and compares it
# with the sky, with the English page, or with strings typed here a second time from the astro-auditor's ruling. The
# emitter constants it does read (`_HI_INTRO`, `_HI_CAVEAT`, `_HI_H2`, `_HI_GLOSS`) are hand-typed prose, not output,
# and `test_hindi_gloss_...` re-types the gloss ruling so a wrong word in `_HI_GLOSS` cannot satisfy both sides.

_T_HEADINGS = ("व्यवसाय (चंद्र राशि से भाव 10 और 6)", "धन (चंद्र राशि से भाव 2 और 11)",
               "विवाह और रिश्ते (चंद्र राशि से भाव 7)", "स्वास्थ्य (चंद्र राशि से भाव 1 और 6)",
               "परिवार (चंद्र राशि से भाव 2 और 4)", "भाग्य (चंद्र राशि से भाव 9 और 5)")
_T_KEY_LINES = (
    "व्यवसाय: चंद्र राशि से भाव 10 (व्यवसाय, कर्म) और भाव 6 (सेवा)।",
    "धन: चंद्र राशि से भाव 2 (धन) और भाव 11 (आय, लाभ)।",
    "विवाह और रिश्ते: चंद्र राशि से भाव 7 (विवाह)।",
    "स्वास्थ्य: चंद्र राशि से भाव 1 (शरीर) और भाव 6 (स्वास्थ्य)।",
    "परिवार: चंद्र राशि से भाव 2 (परिवार, वाणी) और भाव 4 (माता)।",
    "भाग्य: चंद्र राशि से भाव 9 (भाग्य) और भाव 5 (पूर्वपुण्य)।",
)
# The astro-auditor's ruling (English word -> Hindi), typed a second time. `career` has no entry: करियर is barred.
_T_GLOSS_RULING = {"profession": "व्यवसाय", "karma": "कर्म", "service": "सेवा", "wealth": "धन", "income": "आय",
                   "gains": "लाभ", "marriage": "विवाह", "body": "शरीर", "health": "स्वास्थ्य", "family": "परिवार",
                   "speech": "वाणी", "mother": "माता", "fortune": "भाग्य", "purva punya": "पूर्वपुण्य"}
_T_PLANET_EN = {HI["Saturn"]: "Saturn", HI["Jupiter"]: "Jupiter", HI["Rahu"]: "Rahu", HI["Ketu"]: "Ketu"}
_T_FAV = {"Saturn": SATURN_FAVOURABLE, "Jupiter": JUPITER_FAVOURABLE, "Rahu": RAHU_FAVOURABLE, "Ketu": RAHU_FAVOURABLE}
# #2073: every sign is h3, a summary (h4 + p), then six x (h4, readings p, ONE closed Source <details>). Strict: markup outside
# this shape is a failure, not skipped.
_HI_ITEM_RX = re.compile(r'<h4 class="[^"]*">(.*?)</h4>\s*<p>(.*?)</p>(?:\s*(<details class="mb-2">.*?</details>))?', re.S)
_HI_DETAILS_RX = re.compile(r'<details class="mb-2">\s*<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">'
                            r'([^<]*)</summary>(.*?)</details>', re.S)
_HI_SIGN_RX = re.compile(r'<h3\b([^>]*)>([^<]*)</h3>(.*?)(?=<h3\b|<h2\b|\Z)', re.S)
_HI_AREA_WORDS = re.compile(r"(?<![ऀ-ॿ])(?:व्यवसाय|धन|विवाह|साझेदारी|स्वास्थ्य|परिवार|भाग्य|कर्म|सेवा|आय|लाभ|शरीर|वाणी|"
                            r"माता|पूर्वपुण्य)(?![ऀ-ॿ])")


# #1978 (Raman's results in Hindi): typed here a SECOND time from the astro-auditor's ruling (2026-12-22), never read from the
# emitter's `_HI_RAMAN`. (list, house) -> (the English quote section 2A-quater prints, the ruling's Hindi phrase). Houses 3, 8
# and 12 are in no area, so they have no entry. `data/` was absent when this was written: the English side is checked against
# section 2A-quater (`_raman_md`), never against the book.
_T_HI_RAMAN = {
    ("Jupiter", 1): ("Travelling and fear, rewards", "यात्रा और भय, पुरस्कार"),
    ("Jupiter", 2): ("profits and gain of money", "मुनाफ़ा और धन का लाभ"),
    ("Jupiter", 4): ("loss of money and expenses", "धन की हानि और व्यय"),
    ("Jupiter", 5): ("happiness, birth of children and pleasure", "सुख, संतान का जन्म और आनंद"),
    ("Jupiter", 6): ("grief and misery", "शोक और संताप"),
    ("Jupiter", 7): ("good health and fortune", "अच्छा स्वास्थ्य और भाग्य"),
    ("Jupiter", 9): ("access to wealth and risk of losing position and reputation",
                     "धन तक पहुँच और पद तथा प्रतिष्ठा खोने का जोखिम"),
    ("Jupiter", 10): ("separation, loss of health and wealth", "अलगाव, स्वास्थ्य और धन की हानि"),
    ("Jupiter", 11): ("profit and success in undertakings", "मुनाफ़ा और हाथ में लिए गए कार्यों में सफलता"),
    ("Saturn", 1): ("Danger and loss of money", "खतरा और धन की हानि"),
    ("Saturn", 2): ("sorrow and accidents", "दुख और दुर्घटनाएँ"),
    ("Saturn", 4): ("expenses, sickness and worry", "व्यय, बीमारी और चिंता"),
    ("Saturn", 5): ("grief and trouble", "शोक और परेशानी"),
    ("Saturn", 6): ("happiness and access to property", "सुख और संपत्ति तक पहुँच"),
    ("Saturn", 7): ("mental and physical affliction and great suffering", "मानसिक और शारीरिक पीड़ा तथा बड़ा कष्ट"),
    ("Saturn", 9): ("loss of money, ill-health and misfortune", "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य"),
    ("Saturn", 10): ("loss of wealth", "धन की हानि"),
    ("Saturn", 11): ("cruelty and access to money", "क्रूरता और धन तक पहुँच"),
    ("nodes", 1): ("Sickness and fear", "बीमारी और भय"),
    ("nodes", 2): ("loss of wealth, quarrelling and misunderstandings", "धन की हानि, झगड़े और ग़लतफ़हमियाँ"),
    ("nodes", 4): ("sickness, danger and sorrow", "बीमारी, खतरा और दुख"),
    ("nodes", 5): ("financial loss and worry", "आर्थिक हानि और चिंता"),
    ("nodes", 6): ("pleasure and happiness", "आनंद और सुख"),
    ("nodes", 7): ("loss and fear", "हानि और भय"),
    ("nodes", 9): ("quarrelling, mental worry and loss", "झगड़े, मानसिक चिंता और हानि"),
    ("nodes", 10): ("enmity", "शत्रुता"),
    ("nodes", 11): ("happiness and acquisition of money", "सुख और धन की प्राप्ति"),
}
_T_HI_FRAME_TAIL = "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।"
_T_HI_MIXED_HEAD, _T_HI_MIXED_TAIL = (
    "शास्त्रीय गोचर तालिका इस स्थिति को ",
    " गिनती है, पर उसी ग्रंथ का इसके लिए बताया गया फल दोनों ओर संकेत करता है; यह पृष्ठ दोनों में सामंजस्य नहीं बिठाता।")
_T_HI_E1_SATURN_9 = "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य"     # the one clause that carries दुर्भाग्य (ruling 3.1)
_T_HI_VERDICT = {"अनुकूल": "favourable", "अनुकूल नहीं": "unfavourable"}      # the page's word -> the English verdict
# The intro, typed a second time from the ruling of 2026-12-22 (section 2.10 and the disclosure of section 5). The Rahu/Ketu
# declaration is paragraph 3 and is typed below as `_T_RK_DECL`.
_T_HI_INTRO = (
    "हर क्षेत्र उस भाव या उन भावों से पढ़ा जाता है जो शास्त्रीय ग्रंथ उसे देते हैं, और भाव आपकी चंद्र राशि से गिने जाते हैं, "
    "कुंडली के लग्न से नहीं। हर क्षेत्र के नीचे के वाक्य बताते हैं कि 2027 में शनि, गुरु, राहु और केतु में से कौन उन भावों में है "
    "या उन पर दृष्टि डालता है, और यह कब बदलता है; ऊपर की तालिका हर स्थिति को आँकती है। हर क्षेत्र के नीचे \"स्रोत\" खोलकर "
    "शास्त्रीय ग्रंथ के फल पढ़े जा सकते हैं।",
    "उद्धरण चिह्नों में दिए वाक्यांश शास्त्रीय ग्रंथ के अंग्रेज़ी पाठ का हमारा हिंदी अनुवाद हैं, ग्रंथ की अपनी हिंदी पंक्तियाँ नहीं।",
    None,       # the Rahu/Ketu declaration
    "जन्म कुंडली और दशा पहले आती हैं, और यह पृष्ठ केवल चंद्र राशि का उपयोग करता है। केवल शनि, गुरु, राहु और केतु गिने जाते हैं: "
    "शास्त्रीय तालिका शेष पाँच ग्रहों को भी आँकती है, जिनका यहाँ उपयोग नहीं किया गया है।",
    "प्रयुक्त भाव, और शास्त्रीय ग्रंथ हर एक के बारे में क्या कहते हैं:",
)
_T_HI_SECTION_LEAD = ("“ग्रह दर ग्रह” के अंदर हर चंद्र राशि के लिए पहले उस वर्ष का संक्षेप है, फिर छह जीवन क्षेत्र, हर एक के साथ एक बंद स्रोत टिप्पणी; "
                      "उसे खोलकर पढ़ें।")
_T_HI_SOURCE_SUMMARY = "स्रोत (हिंदी अनुवाद)"
# The sentences the parser must recognise that are not a clause of the 27 / aspect tables, typed from the ruling (2.1, 2.5, 2.6, 2.7).
_T_HI_TAIL = "ग्रंथ इस स्थिति के लिए दोनों ओर संकेत करता है"
_T_HI_OVERLAY = {   # English overlay id -> the ruling's Hindi (the page adds the closing danda)
    "E3_JUPITER_IN_7": "शास्त्रीय परंपरा गुरु के भाव 7 में गोचर को विवाह के लिए देखे जाने वाले संकेतों में से एक गिनती है, दशा के साथ",
    "E3_JUPITER_LOOKS_AT_7": "शास्त्रीय परंपरा भाव 7 पर गुरु की दृष्टि को विवाह के लिए सहायक मानती है",
    "E3_SATURN_IN_7": "एक अन्य शास्त्रीय ग्रंथ शनि के भाव 7 में होने को ऐसा समय मानता है जिसमें किसी रिश्ते या विवाह पर दबाव पड़ सकता है",
    "E4_SATURN_IN_1": "एक अन्य शास्त्रीय ग्रंथ जोड़ता है कि चंद्र राशि पर शनि का गोचर कुंठा और निरुत्साह पैदा कर सकता है",
}
_T_HI_REST = "वर्ष के अन्य समय में शनि, गुरु, राहु या केतु में से कोई भी इन भावों में नहीं है और न ही उन पर दृष्टि डालता है।"
_T_HI_RULE_LINE = ('गोचर के लिए एक अन्य शास्त्रीय ग्रंथ का नियम: "गोचर में कोई ग्रह जिस राशि में स्थित होता है या जिस पर दृष्टि '
                   'डालता है, वह जन्म कुंडली में उस राशि में स्थित भावों और ग्रहों से सूचित विषयों को प्रभावित करता है।"')
_T_EN_OVERLAY_ID = {_EN_E3_J_IN_7: "E3_JUPITER_IN_7", _EN_E3_J_LOOKS_7: "E3_JUPITER_LOOKS_AT_7", _EN_E3_S_IN_7: "E3_SATURN_IN_7",
                    _EN_E4_S_IN_1: "E4_SATURN_IN_1"}
_T_RK_DECL = ("यह पृष्ठ राहु और केतु के लिए शास्त्रीय ग्रंथ की एक ही सूची को दोनों के लिए लेता है। एक अन्य ग्रंथ केतु को मंगल की "
              "तरह पढ़ता है; यहाँ केतु के लिए दिए शब्द केवल पहले ग्रंथ का अनुसरण करते हैं।")


def _t_hi_frame(kind: str, house: int) -> str:
    """The frame sentence WITHOUT its mixed sentence, built here from the typed table (never from the emitter)."""
    quote = _T_HI_RAMAN[(kind, house)][1]
    if kind == "nodes":
        return f'शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव {house} के लिए "{quote}" बताती है। {_T_HI_FRAME_TAIL}'
    return f'शास्त्रीय ग्रंथ में भाव {house} में {_HI_KIND_WORD[kind]} का फल "{quote}" बताया गया है। {_T_HI_FRAME_TAIL}'


_HI_KIND_WORD = {"Saturn": "शनि", "Jupiter": "गुरु"}
_HI_KIND_BY_WORD = {v: k for k, v in _HI_KIND_WORD.items()}
# Strict: a paragraph after a block's first one that is not EXACTLY one of these frames raises.
_HI_FRAME_RX = re.compile(
    r'^शास्त्रीय ग्रंथ में (?:भाव (\d+) में (शनि|गुरु) का फल "([^"]*)" बताया गया है|'
    r'राहु और केतु की एक ही सूची भाव (\d+) के लिए "([^"]*)" बताती है)। ' + re.escape(_T_HI_FRAME_TAIL)
    + "(?: " + re.escape(_T_HI_MIXED_HEAD) + "(अनुकूल नहीं|अनुकूल)" + re.escape(_T_HI_MIXED_TAIL) + ")?$")


def _hi_page_frames(blocks_tail: list[str]) -> list[list[tuple]]:
    """Each Source fold's paragraphs -> (kind, house, Hindi quote, the page's mixed verdict word or None); a paragraph that
    is neither an exact frame nor the transit-rule line raises (the rule line is read by `_hi_folds`)."""
    out = []
    for tail in blocks_tail:
        frames = []
        for p in re.findall(r"<p>(.*?)</p>", tail, re.S):
            text = _plain(p)
            if text == _T_HI_RULE_LINE:
                continue
            m = _HI_FRAME_RX.match(text)
            assert m, f"Source paragraph is neither an exact Hindi Raman frame nor the rule line: {text!r}"
            if m.group(2):
                frames.append((_HI_KIND_BY_WORD[m.group(2)], int(m.group(1)), m.group(3), m.group(6)))
            else:
                frames.append(("nodes", int(m.group(4)), m.group(5), m.group(6)))
        out.append(frames)
    return out


def _hi_article(html: str) -> str:
    return _main_region(html).split("</article>")[0]


def _hi_folds(html: str) -> dict[str, dict]:
    """Moon sign -> {'h3', 'attrs', 'summary_h4', 'summary', 'blocks': [(h4, readings), ...], 'sources': [fold summary text],
    'frames': [six lists of Raman frames], 'rules': [six bools: the transit-rule line is in the fold]} for the 12 signs.
    #2073: a sign is h3, summary h4 + p, then six x (h4, readings p, one closed Source fold). Anything else raises."""
    out = {}
    for attrs, h3, chunk in _HI_SIGN_RX.findall(_hi_article(html)):
        items = _HI_ITEM_RX.findall(chunk)
        rest = _HI_ITEM_RX.sub("", chunk)
        assert not rest.strip(), f"{h3}: markup that is not summary + six h4/p/details blocks: {rest[:80]!r}"
        assert len(items) == 7 and items[0][2] == "" and all(d for _, _, d in items[1:]), (h3, len(items))
        folds = [_HI_DETAILS_RX.fullmatch(d) for _, _, d in items[1:]]
        assert all(folds), h3
        paras = [[_plain(x) for x in re.findall(r"<p>(.*?)</p>", f.group(2), re.S)] for f in folds]
        sign = next((z for z in ZODIAC if h3 == f"{_hindi_name(z)} {HI['rashi']}"), None)
        assert sign and sign not in out, (h3, sign)
        assert all(p.count(_T_HI_RULE_LINE) <= 1 for p in paras), h3
        out[sign] = {"attrs": attrs, "h3": h3, "summary_h4": _plain(items[0][0]), "summary": _plain(items[0][1]),
                     "blocks": [(_plain(h), _plain(p)) for h, p, _ in items[1:]],
                     "sources": [f.group(1) for f in folds], "details": [d for _, _, d in items[1:]],
                     "frames": _hi_page_frames([f.group(2) for f in folds]),
                     "rules": [_T_HI_RULE_LINE in p for p in paras]}
    assert list(out) == ZODIAC, list(out)
    return out


def _hi_area_segment(html: str) -> str:
    """The life-area h2 with its intro and key, then the section of the 12 signs with its lead. The page shows the signs first
    since 2026-12-26 (the stories lead); they are joined here in the order the text was written in."""
    article = _hi_article(html)
    start = article.index(f">{_HI_H2}</h2>")
    signs = article.index(f">{_HI_SIGNS_H2}</h2>")
    return article[start: article.index("<h2", start)] + article[signs: article.index("<h2", signs)]


def _hi_date_parse(s: str) -> datetime:
    m = re.fullmatch(rf"(\d{{1,2}}) ({_month_rx()})", s)
    assert m, s
    return datetime(2027, list(_hindi_months()).index(m.group(2)), int(m.group(1)), tzinfo=IST)


def _hi_win_rx() -> str:
    d = rf"\d{{1,2}} (?:{_month_rx()})"
    return rf"(?:पूरे वर्ष|{d} {HI['from']} {d} {HI['to']}|{d} {HI['to']}|{d} {HI['from']})"


def _hi_windows(when: str) -> list[tuple]:
    """'3 जून तक और 20 अक्टूबर से' -> [(None, 3 Jun), (20 Oct, None)]; any other shape raises."""
    win = _hi_win_rx()
    assert re.fullmatch(rf"{win}(?: {HI['and']} {win})*", when), f"window list not in the pinned grammar: {when!r}"
    d = rf"(\d{{1,2}} (?:{_month_rx()}))"
    out = []
    for m in re.finditer(rf"(पूरे वर्ष)|{d} {HI['from']} {d} {HI['to']}|{d} {HI['to']}|{d} {HI['from']}", when):
        if m.group(1):
            out.append((None, None))
        elif m.group(2):
            out.append((_hi_date_parse(m.group(2)), _hi_date_parse(m.group(3))))
        elif m.group(4):
            out.append((None, _hi_date_parse(m.group(4))))
        else:
            out.append((_hi_date_parse(m.group(5)), None))
    return out


_HI_OCC_RX = re.compile(r"^आपकी चंद्र राशि से गिने भाव (\d+) में (शनि|गुरु) (.+) है; शास्त्रीय ग्रंथ इसे (.+) से जोड़ता है।$")
_HI_NODE_RX = re.compile(r"^आपकी चंद्र राशि से गिने भाव (\d+) में (राहु|केतु) पूरे वर्ष है; शास्त्रीय ग्रंथ की राहु और केतु की एक ही "
                         r"सूची इसे (.+) से जोड़ती है।$")
_HI_ASP_RX = re.compile(r"^(शनि|गुरु) की दृष्टि आपकी चंद्र राशि से गिने (.+) भी रहती है: (.+)।$")


def _hi_parse_area(moon: str, text: str) -> dict:
    """One readings paragraph -> its items in page order. A STRICT grammar (#2073): every sentence is an occupation, a node, an
    aspect, one of the four typed overlays, the rest sentence or the mixed tail (which belongs to the occupation before it);
    anything else raises, so a reworded or added sentence is red. Items: ("occ", planet, house, windows, clause, tail),
    ("asp", planet, ((target, gloss, windows), ...), clause), ("overlay", id), ("rest",)."""
    items: list[tuple] = []
    sentences = re.split(r"(?<=।) ", text)
    assert " ".join(sentences) == text and all(x.endswith("।") for x in sentences), (moon, text)
    win = _hi_win_rx()
    overlay_ids = {t + "।": i for i, t in _T_HI_OVERLAY.items()}
    for sentence in sentences:
        if m := _HI_OCC_RX.match(sentence):
            items.append(("occ", _T_PLANET_EN[m.group(2)], int(m.group(1)), _hi_windows(m.group(3)), m.group(4), False))
        elif m := _HI_NODE_RX.match(sentence):
            items.append(("occ", _T_PLANET_EN[m.group(2)], int(m.group(1)), [(None, None)], m.group(3), False))
        elif sentence == _T_HI_TAIL + "।":
            assert items and items[-1][0] == "occ" and not items[-1][5], (moon, "a mixed tail with no occupation before it")
            items[-1] = (*items[-1][:5], True)
        elif m := _HI_ASP_RX.match(sentence):
            target = rf"{HI['house']} \d+ \([^)]*\) पर {win}(?: {HI['and']} {win})*"
            assert re.fullmatch(rf"{target}(?:, {HI['and']} {target})*", m.group(2)), (moon, sentence)
            targets = tuple((int(t), g, _hi_windows(w)) for t, g, w in re.findall(
                rf"{HI['house']} (\d+) \(([^)]*)\) पर ({win}(?: {HI['and']} {win})*)", m.group(2)))
            items.append(("asp", _T_PLANET_EN[m.group(1)], targets, m.group(3)))
        elif sentence in overlay_ids:
            items.append(("overlay", overlay_ids[sentence]))
        elif sentence == _T_HI_REST:
            items.append(("rest",))
        else:
            raise AssertionError(f"{moon}: sentence not in the pinned grammar: {sentence!r}")
    return {"items": items}


def _en_block_items(secs: dict, moon: str, k: int) -> list[tuple]:
    """The ENGLISH page's items for block k of `moon`, in the same normal form as `_hi_parse_area` minus the Hindi-only
    fields: ("occ", planet, house, windows), ("asp", planet, ((target, windows), ...)), ("overlay", id), ("rest",)."""
    out = []
    for x in _en_items(secs[moon]["blocks"][list(secs[moon]["blocks"])[k]][0]):
        if m := _EN_OCC.match(x):
            out.append(("occ", m.group(1), int(m.group(2)), _en_dated(_en_when_windows(m.group(3)))))
        elif m := _EN_ASP.match(x):
            targets = []
            for part in re.split(r", and (?=the \d+\w\w house)", m.group(2)):
                t = _EN_TARGET.match(part)
                targets.append((int(t.group(1)), _en_dated(_en_when_windows(t.group(3)))))
            out.append(("asp", m.group(1), tuple(targets)))
        elif x in _T_EN_OVERLAY_ID:
            out.append(("overlay", _T_EN_OVERLAY_ID[x]))
        elif x == _EN_S_REST:
            out.append(("rest",))
        else:
            raise AssertionError(f"{moon}: English sentence outside the pinned grammar: {x!r}")
    return out


def _hi_block_items(moon: str, text: str) -> list[tuple]:
    """The Hindi items in the same normal form as `_en_block_items`."""
    out = []
    for it in _hi_parse_area(moon, text)["items"]:
        if it[0] == "occ":
            out.append(("occ", it[1], it[2], it[3]))
        elif it[0] == "asp":
            out.append(("asp", it[1], tuple((t, w) for t, _, w in it[2])))
        else:
            out.append(it)
    return out


def _same_items(a: list[tuple], b: list[tuple]) -> bool:
    """Equal item sequences, windows compared to the day (`_same_window`)."""
    def wins_equal(x, y):
        return len(x) == len(y) and all(_same_window(p, q) for p, q in zip(x, y))

    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x[0] in ("overlay", "rest"):
            if x != y:
                return False
            continue
        if x[0] != y[0] or x[1] != y[1]:
            return False
        if x[0] == "occ" and not (x[2] == y[2] and wins_equal(x[3], y[3])):
            return False
        if x[0] == "asp" and not (len(x[2]) == len(y[2]) and all(p[0] == q[0] and wins_equal(p[1], q[1])
                                                                  for p, q in zip(x[2], y[2]))):
            return False
    return True


def test_hindi_area_folds_are_twelve_in_order_each_after_its_own_sign_with_six_headings(client):
    html = _hi_html(client)
    main = _main_region(html)
    folds = _hi_folds(html)
    # #2073: 72 closed Source folds in the article and the three FAQ <details> after it, and nothing else that folds
    assert main.count("<details") == 75 and main.count('<details class="mb-2">') == 72, main.count("<details")
    assert _hi_article(html).count("<details") == 72 and main.split("</article>")[1].count("<details") == 3
    assert not re.search(r"<details\b[^>]*\bopen\b", main), "a Source fold is open on load"
    # each sign is the h3, then its own summary and six blocks (the strict parser needs them adjacent)
    assert [f["h3"] for f in folds.values()] == [f"{_hindi_name(z)} {HI['rashi']}" for z in ZODIAC]
    assert main.count("<h4") == 84 and len(re.findall(r"<h3\b", main)) == 12
    for moon, fold in folds.items():
        assert [h for h, _ in fold["blocks"]] == list(_T_HEADINGS), moon
        assert fold["summary_h4"] == f"{_hindi_name(moon)} {HI['rashi']} के रूप में आपका 2027", moon
        assert fold["sources"] == [_T_HI_SOURCE_SUMMARY] * 6, moon
        # the row ids are the twelve slugs on the table rows: the new h3s carry NO id, so ids.count(slug) stays 1
        assert "id=" not in fold["attrs"], f"{moon}: an id on the new h3 would duplicate the table row id"
    assert not re.search(r'<(?:h3|h4|details|summary|p)\b[^>]*\bid="', _hi_area_segment(html))
    # one table, and the signs come before it: the stories lead the page, the table and the key are the detail behind them
    assert main.count("<table") == 1
    assert (main.index(f">{_HI_SIGNS_H2}</h2>") < main.index(f">{_hindi_name('Aries')} {HI['rashi']}</h3>")
            < main.rindex("</details>", 0, main.index("</article>")) < main.index("<table")
            < main.index(f">{_HI_H2}</h2>") < main.index("व्यक्तिगत पठन"))


# Where an aspected house's gloss is typed here a second time from the ruling (section 2.3): the English words with `career` dropped.
_T_HI_ASPECT_GLOSS = {1: "शरीर", 2: "धन, परिवार, वाणी", 4: "माता", 5: "पूर्वपुण्य", 6: "सेवा, स्वास्थ्य", 7: "विवाह", 9: "भाग्य",
                      10: "व्यवसाय, कर्म", 11: "आय, लाभ"}


def test_every_hindi_area_placement_and_verdict_is_recomputed_from_the_ephemeris(client):
    """Name kept (the test-count floor and the mutation rows track it). #2073: a reading prints where each planet is and when,
    not the table's verdict (the table above carries that), so this recomputes every placement, every aspect target and every
    window from the ephemeris and the typed aspect table, and proves no reading carries a verdict word."""
    from test_rashifal_2027_readings_2073 import _expected as _en_expected

    folds = _hi_folds(_hi_html(client))
    n_rest = 0
    for moon in ZODIAC:
        for (label, houses), (_, text) in zip(_AUDITOR_AREAS, folds[moon]["blocks"]):
            ctx = (moon, label)
            items = _hi_parse_area(moon, text)["items"]
            want = _expected_area(moon, houses)
            flat = [(planet, h, wins) for planet, groups in want.items() for h, wins in groups]
            occ = [i for i in items if i[0] == "occ"]
            assert [(i[1], i[2]) for i in occ] == [(pl, h) for pl, h, _ in flat], (ctx, [(i[1], i[2]) for i in occ])
            for i, (_, h, wins) in zip(occ, flat):
                assert len(i[3]) == len(wins) and all(_same_window(a, b) for a, b in zip(i[3], wins)), (ctx, i[1], h, i[3], wins)
            exp = _en_expected(moon, label, houses)["aspects"]
            asp = [i for i in items if i[0] == "asp"]
            assert [i[1] for i in asp] == list(exp), (ctx, [i[1] for i in asp], list(exp))
            for i in asp:
                assert [t for t, _, _ in i[2]] == list(exp[i[1]]) == sorted(exp[i[1]]), (ctx, i[1])
                for (t, gloss, wins), (t2, ewins) in zip(i[2], exp[i[1]].items()):
                    ewins = _en_dated(ewins)
                    assert gloss == _T_HI_ASPECT_GLOSS[t], (ctx, t, gloss)
                    assert len(wins) == len(ewins) and all(_same_window(a, b) for a, b in zip(wins, ewins)), (ctx, i[1], t, wins, ewins)
            # order: occupations, then aspects, then at most one overlay, then at most one rest sentence
            kinds = "".join({"occ": "O", "asp": "A", "overlay": "V", "rest": "R"}[i[0]] for i in items)
            assert re.fullmatch(r"O*A*V?R?", kinds), (ctx, kinds)
            n_rest += kinds.endswith("R")
            # no verdict word in a reading: the table (and the summary) carry the favourable count, never a block
            assert HI["favourable"] not in text, ctx
    assert n_rest == 8, n_rest


def test_hindi_area_blocks_say_what_the_english_blocks_say_as_a_strict_subset(client):
    """Name kept. #2073: the Hindi block is the English block's item sequence, rendered in Hindi: the same planets, houses,
    aspect targets, overlays and windows in the same order, for all 72 blocks (the English side is parsed from the English PAGE
    by the English readings test's own grammar). Wording is not compared here; the concept lexicon of
    tests/test_rashifal_2027_hi_readings_2073.py does that."""
    hi = _hi_folds(_hi_html(client))
    en = _en_sections(client)
    assert list(hi) == list(en) == ZODIAC
    kinds: dict[str, int] = {}
    for moon in ZODIAC:
        for k, (label, _) in enumerate(_AUDITOR_AREAS):
            h, e = _hi_block_items(moon, hi[moon]["blocks"][k][1]), _en_block_items(en, moon, k)
            assert _same_items(h, e), (moon, label, h, e)
            for it in h:
                kinds[it[0]] = kinds.get(it[0], 0) + 1
    assert kinds["overlay"] == 11 and kinds["rest"] == 8 and kinds["asp"] > 100 and kinds["occ"] == 77, kinds


def test_hindi_nothing_to_report_is_exactly_the_auditors_nineteen_blocks_and_marriage_says_six(client):
    """Name kept. #2073 moves its meaning: no 'nothing to report' wording is left in the life-area region, all 72 blocks are
    non-empty readings, and the 19 signs with no slow planet IN the area's houses (the auditor's count, 6 of them under
    Marriage) are filled by an aspect sentence alone."""
    html = _hi_html(client)
    folds = _hi_folds(html)
    segment = _plain(_hi_area_segment(html))
    for retired in ("बताने को कुछ नहीं", "कथन नहीं", "अपने शब्द", "पूर्वानुमान", "किसी दूसरे भाव से नहीं भरा गया है",
                    "केवल इन्हीं चार ग्रहों को गिनता है", "12 में से"):
        assert retired not in segment, retired
    total = 0
    for k, (label, houses) in enumerate(_AUDITOR_AREAS):
        no_occ = set()
        for m in ZODIAC:
            text = folds[m]["blocks"][k][1]
            assert text.strip() and text.endswith("।"), (m, label)
            items = _hi_parse_area(m, text)["items"]
            if not any(i[0] == "occ" for i in items):
                no_occ.add(m)
                assert items[0][0] == "asp", (m, label)
        from_sky = {m for m in ZODIAC if not _expected_area(m, houses)}
        assert no_occ == from_sky == _AUDITOR_EMPTY[label], (label, no_occ, from_sky)
        total += len(no_occ)
    assert [len(_AUDITOR_EMPTY[label]) for label, _ in _AUDITOR_AREAS] == [3, 2, 6, 3, 2, 3] and total == 19, total


def test_three_typed_hindi_area_blocks_equal_the_auditor_table(client):
    """Aries Money (aspect only, one planet with one target and one with two plus add-ons), Gemini Marriage (two aspects and the
    Jupiter-gaze overlay), Capricorn Marriage (two occupations and the Jupiter-in-the-7th overlay) and Taurus Money (a mixed cell
    with its tail, and the one-target add-on), typed in Hindi from the ruling's templates and the ephemeris table, independent
    of every helper."""
    folds = _hi_folds(_hi_html(client))
    got = {(m, h.split(" (")[0]): t for m in ("Aries", "Gemini", "Capricorn", "Taurus") for h, t in folds[m]["blocks"]}
    assert got[("Aries", "धन")] == (
        "शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 2 (धन, परिवार, वाणी) पर 3 जून तक और 20 अक्टूबर से भी रहती है: शनि अनुशासन और "
        "देरी का प्रतीक है; इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं। गुरु की दृष्टि आपकी चंद्र राशि से गिने भाव 2 "
        "(धन, परिवार, वाणी) पर 26 नवंबर से, और भाव 11 (आय, लाभ) पर 25 जनवरी तक और 26 जून से 26 नवंबर तक भी रहती है: गुरु एक "
        "स्वाभाविक सौम्य ग्रह है; इन भावों पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है, और गुरु भाव 2 के लिए धन और परिवार "
        "का और भाव 11 के लिए लाभ का भी प्रतीक है।")
    assert got[("Gemini", "विवाह और रिश्ते")] == (
        "शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 7 (विवाह) पर 3 जून तक और 20 अक्टूबर से भी रहती है: शनि अनुशासन और देरी का "
        "प्रतीक है; इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं। गुरु की दृष्टि आपकी चंद्र राशि से गिने भाव 7 (विवाह) पर "
        "25 जनवरी तक और 26 जून से 26 नवंबर तक भी रहती है: गुरु एक स्वाभाविक सौम्य ग्रह है; इस भाव पर उसका प्रभाव शास्त्रीय रूप "
        "से सहायक माना जाता है। शास्त्रीय परंपरा भाव 7 पर गुरु की दृष्टि को विवाह के लिए सहायक मानती है।")
    assert got[("Capricorn", "विवाह और रिश्ते")] == (
        "आपकी चंद्र राशि से गिने भाव 7 में गुरु 25 जनवरी से 26 जून तक है; शास्त्रीय ग्रंथ इसे अच्छे स्वास्थ्य और अच्छे भाग्य से जोड़ता "
        "है। आपकी चंद्र राशि से गिने भाव 7 में केतु पूरे वर्ष है; शास्त्रीय ग्रंथ की राहु और केतु की एक ही सूची इसे हानि और बेचैनी से "
        "जोड़ती है। शास्त्रीय परंपरा गुरु के भाव 7 में गोचर को विवाह के लिए देखे जाने वाले संकेतों में से एक गिनती है, दशा के साथ।")
    assert got[("Taurus", "धन")] == (
        "आपकी चंद्र राशि से गिने भाव 11 में शनि 3 जून तक और 20 अक्टूबर से है; शास्त्रीय ग्रंथ इसे कठोरता से, और साथ ही धन तक पहुँच "
        "से जोड़ता है। ग्रंथ इस स्थिति के लिए दोनों ओर संकेत करता है। शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 2 (धन, परिवार, "
        "वाणी) पर 3 जून से 20 अक्टूबर तक भी रहती है: शनि अनुशासन और देरी का प्रतीक है; इस भाव से जुड़े विषय अधिक धीमी गति से आगे "
        "बढ़ सकते हैं। गुरु की दृष्टि आपकी चंद्र राशि से गिने भाव 11 (आय, लाभ) पर 25 जनवरी से 26 जून तक और 26 नवंबर से भी रहती है: "
        "गुरु एक स्वाभाविक सौम्य ग्रह है; इस भाव पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है, और गुरु लाभ का भी प्रतीक है।")


def test_hindi_area_gloss_words_are_the_auditors_ruling_in_key_order_and_nothing_else(client):
    html = _hi_html(client)
    # the emitter's map is the ruling: a word changed there cannot satisfy both this file and the page
    assert _HI_GLOSS == _T_GLOSS_RULING and _HI_GLOSS_DROPPED == ("career",)
    assert "करियर" not in "".join(_HI_GLOSS.values()) and "career" not in _HI_GLOSS
    inverse = {hi: en for en, hi in _HI_GLOSS.items()}
    assert len(inverse) == len(_HI_GLOSS), "two English words map to one Hindi word"
    items = [_plain(x) for x in re.findall(r"<li>(.*?)</li>", _hi_area_segment(html), re.S)]
    assert items == list(_T_KEY_LINES), items
    labels = [h.split(" (")[0] for h in _T_HEADINGS]
    for (label, houses), hi_label, line in zip(_AUDITOR_AREAS, labels, items):
        m = re.fullmatch(rf"{hi_label}: चंद्र राशि से (.*)।", line)
        assert m, line
        parts = re.findall(rf"{HI['house']} (\d+) \(([^)]*)\)", m.group(1))
        assert [int(h) for h, _ in parts] == list(houses), line
        assert m.group(1) == f" {HI['and']} ".join(f"{HI['house']} {h} ({w})" for h, w in parts), line
        for house, words in parts:
            said = [inverse[w] for w in words.split(", ")]      # KeyError = a Hindi word with no ruling entry
            want = [w for w in _AUDITOR_GLOSS[label][int(house)] if w != "career"]
            assert said == want, (label, house, said, want)
    # the English words behind the Hindi gloss are in both sources (the English test re-reads houses.md and Rao 7.2)
    sections, rao = _house_sources()
    for label, houses in _AUDITOR_AREAS:
        for h in houses:
            for w in _AUDITOR_GLOSS[label][h]:
                assert re.search(rf"\b{w}\b", sections[h]) and re.search(rf"\b{w if w != 'purva punya' else 'poorvapunya'}\b",
                                                                         rao[h]), (label, h, w)


def test_hindi_area_fixed_strings_appear_exactly_as_often_as_they_should(client):
    html = _hi_html(client)
    text = _hindi_text(html)
    intro = [p if p is not None else _T_RK_DECL for p in _T_HI_INTRO]
    for fixed in (*intro, _T_HI_SECTION_LEAD, *_T_KEY_LINES):
        assert text.count(fixed) == 1, (text.count(fixed), fixed)
    # the intro is what the emitter's typed tuple says, in order (a word changed in one copy is red)
    assert list(_HI_INTRO) == intro
    # every frame carries the one-result-for-the-whole-house sentence once: 77 frames (the English page's count)
    assert text.count(_T_HI_FRAME_TAIL) == 77, text.count(_T_HI_FRAME_TAIL)
    assert html.count(f">{_HI_H2}</h2>") == 1 and html.count(f">{_T_HI_SOURCE_SUMMARY}</summary>") == 72
    assert text.count(_T_HI_REST) == 8, "the 'at other times' sentence is the eight one-item blocks, no more"
    # the transit-rule line is in exactly the folds of the blocks that print an aspect or an overlay
    folds = _hi_folds(html)
    want = sum(any(i[0] in ("asp", "overlay") for i in _hi_parse_area(m, t)["items"]) for m in ZODIAC for _, t in folds[m]["blocks"])
    assert sum(sum(f["rules"]) for f in folds.values()) == want == text.count(_T_HI_RULE_LINE) > 50, want
    # no reason is given for any verdict: the table's house list is the whole claim (QA 2026-12-20)
    assert "उपचय" not in text


_HI_AREA_STRINGS = {s: 12 for s in _T_HEADINGS}
_HI_AREA_STRINGS.update({line: 1 for line in _T_KEY_LINES})


def _hi_frame_strings() -> dict[str, int]:
    """Every exact Hindi frame sentence (mixed sentence excluded) with the number of blocks that must carry it, from the
    sky and the typed table. The quotes name area words (धन, भाग्य, स्वास्थ्य ...) because the classical text does; the
    word list is not loosened, these exact strings are what the stripping removes, each asserted by count."""
    counts: dict[tuple, int] = {}
    for moon in ZODIAC:
        for _, houses in _AUDITOR_AREAS:
            for planet, groups in _expected_area(moon, houses).items():
                for house, _ in groups:
                    key = ("nodes" if planet in ("Rahu", "Ketu") else planet, house)
                    counts[key] = counts.get(key, 0) + 1
    return {_t_hi_frame(k, h): n for (k, h), n in counts.items()}


def _hi_approved_sentences() -> dict[str, int]:
    """Every approved reading and summary sentence with the number of times the page must carry it, built from the oracle
    through the emitter's own sentence builders. The independent check that those builders say what the auditor ruled is
    tests/test_rashifal_2027_hi_readings_2073.py, which types the tables a second time."""
    counts: dict[str, int] = {}
    for moon in ZODIAC:
        o = _oracle(moon)
        for label, houses in _AUDITOR_AREAS:
            for item in _block_items(moon, o, label, houses)["items"]:
                sentence = _hi_render_item(item)
                counts[sentence] = counts.get(sentence, 0) + 1
        s1, s2, _, s4 = _hi_summary_parts(moon, o)
        for sentence in (s1, s2, s4):
            counts[sentence] = counts.get(sentence, 0) + 1
    return counts


def _strip_hi_area_strings(text: str) -> str:
    """Remove the exact strings that must name an area or a gloss word (headings, key lines, the Raman frames and the approved
    reading and summary sentences), each asserted to occur exactly as often as it should first. Longest first, so a clause never
    leaves half of a longer sentence behind. The word list is NOT loosened."""
    strings = {**_HI_AREA_STRINGS, **_hi_frame_strings(), **_hi_approved_sentences()}
    for string in sorted(strings, key=len, reverse=True):
        assert text.count(string) == strings[string], (text.count(string), strings[string], string)
        text = text.replace(string, " ")
    return text


def test_no_area_or_gloss_word_in_any_hindi_per_sign_paragraph_or_elsewhere_in_the_section(client):
    html = _hi_html(client)
    # #2073: a reading names an area word only inside one of the approved sentences (each counted), a heading, a key line or a frame
    rest = _strip_hi_area_strings(_plain(_hi_area_segment(html)))
    hit = _HI_AREA_WORDS.search(rest)
    assert not hit, f"{hit.group(0)!r} near {rest[max(0, hit.start() - 40):hit.end() + 40]!r}"
    # धन must not be a hit inside धनु (Sagittarius), which the h3 and the summaries carry
    assert "धनु राशि" in _plain(_hi_area_segment(html)) and not _HI_AREA_WORDS.search("धनु राशि के लिए")


# Barred in the new section: a prediction, a probability, an outcome, a score, a hedge, or the Lagna reading. "आपके भाव N"
# would say the house is the reader's own (counted from the Lagna); the table rates a planet's house from the MOON.
_HI_BARRED_AREA = (r"होगा", r"होगी", r"होंगे", r"संभावना", r"देगा", r"देगी", r"मिलेगा", r"मिलेगी", rf"{HI['favourable']} (?:नहीं )?के लिए",
                   r"मिश्रित", r"संतुलित", r"सुधार", r"रक्षा", r"सुरक्षा", r"आपके भाव \d+", r"आपका भाव", r"अवसाद")      # अवसाद (clinical depression) is never the Hindi of low spirits (ruling 2026-12-22)


def test_no_barred_hindi_wording_in_the_life_area_section(client):
    html = _hi_html(client)
    text = _plain(_hi_area_segment(html))
    assert len(text) > 10_000, len(text)        # the whole section, so a segment that silently shrank is red too
    for rx in _HI_BARRED_AREA:
        hit = re.search(rf"(?<![ऀ-ॿ]){rx}", text)
        assert not hit, f"barred Hindi wording {hit.group(0)!r} near {text[max(0, hit.start() - 40):hit.end() + 40]!r}"
    # the barred forms are caught by the same list when they are present (the list is not vacuous)
    for sample in ("आगे अच्छा होगा।", "सुधार की संभावना", "गुरु अनुकूल के लिए", "आपके भाव 10 में"):
        assert any(re.search(rf"(?<![ऀ-ॿ]){rx}", sample) for rx in _HI_BARRED_AREA), sample


# --------------------------------------------------------------------------- #1978: Raman's per-house results, in Hindi
#
# As above, nothing here calls an emitter: each test parses the PAGE and compares it with the sky, with the English page,
# with section 2A-quater (re-read by heading) or with strings typed a second time from the astro-auditor's ruling of
# 2026-12-22 (`_T_HI_RAMAN`, `_T_HI_INTRO_NEW`, `_T_RK_DECL`). The Hindi is UNREVIEWED by a native reader: every phrase and
# frame in `_T_HI_RAMAN`, plus the intro sentences and the declaration. Higher doubt (ruling): पुरस्कार, दुर्दशा, अलगाव,
# "तक पहुँच", मुनाफ़ा beside लाभ, उपक्रमों, बड़ा कष्ट, खराब स्वास्थ्य, आनंद, "अनुकूल नहीं गिनती है".

_T_HI_RULING_BARRED = ("वियोग", "महान", "घोर", "प्रयास", "संकट", "पैसा", "दुश्मनी", "कलह", "मिश्रित", "भविष्यवाणी", "होगा")
# The ruling's no-precedent words. Whole-word, because the existing UNREVIEWED check is a plain substring test and पद, सुख
# and जोखिम sit inside longer repo words, so adding them there would go red wrongly.
UNREVIEWED_FRAME_WORDS = (
    "भय", "हानि", "खतरा", "दुख", "शोक", "संताप", "कष्ट", "पीड़ा", "परेशानी", "चिंता", "झगड़े", "ग़लतफ़हमियाँ", "शत्रुता",
    "अलगाव", "क्रूरता", "दुर्घटनाएँ", "मुनाफ़ा", "आनंद", "संतान", "आर्थिक", "प्राप्ति", "संपत्ति", "पहुँच", "प्रतिष्ठा", "पद",
    "कार्यों", "सफलता", "खराब", "सुख", "जोखिम",
    # #2073 (Hindi readings), the ruling's section 4 plus the words measured here to have no whole-word i18n precedent (the ruling
    # calls दृष्टि and परंपरा precedented; as whole words they are not, only दृष्टिकोण is) and "अनुवाद", the #2075 disclosure
    "कठोरता", "बेचैनी", "उदासी", "अप्रसन्नता", "मनमुटाव", "कहासुनी", "निरुत्साह", "कुंठा", "सौम्य", "प्रतीक", "रिश्ते",
    "हाथ में लिए", "सूचित", "के रूप में धन के बाहर जाने", "साथ ही", "बदलाव की तारीख़ें", "काफ़ी", "दृष्टि", "परंपरा", "देरी",
    "बोझ", "मन", "अनुवाद")
_HI_FRAME_PRECEDENT = ("यात्रा", "पुरस्कार", "व्यय", "बीमारी", "मानसिक", "शारीरिक", "अच्छा", "फल", "ग्रंथ", "सूची",
                       "सामंजस्य", "संकेत", "मंगल", "तथा", "कठिनाई", "सहायक", "स्वाभाविक", "दबाव", "स्रोत", "अंग्रेज़ी", "प्रभाव",
                       "शून्य", "अच्छे", "अनुशासन")
_HI_WHOLE = r"(?<![ऀ-ॿ]){}(?![ऀ-ॿ])"


def _hi_frame_paragraphs(html: str) -> list[str]:
    """Every frame paragraph on the page as plain text, in page order (planet frames and nodes frames)."""
    return [_plain(x) for x in re.findall(r"<p>(शास्त्रीय ग्रंथ में .*?)</p>", _hi_area_segment(html), re.S)]


def _hi_segment_paragraphs(html: str) -> list[str]:
    return [_plain(x) for x in re.findall(r"<p>(.*?)</p>", _hi_area_segment(html), re.S)]


def test_hindi_raman_table_equals_vedic_reference_2a_quater_through_the_typed_map(client):
    quotes = _raman_md()[0]
    houses = (1, 2, 4, 5, 6, 7, 9, 10, 11)          # 3, 8 and 12 are in no area, so they are never printed
    assert set(_T_HI_RAMAN) == {(k, h) for k in ("Jupiter", "Saturn", "nodes") for h in houses}
    for (kind, house), (english, hindi) in _T_HI_RAMAN.items():
        assert english == quotes[kind][house], (kind, house, english, quotes[kind][house])
        assert not any(re.search(_HI_WHOLE.format(w), hindi) for w in _T_HI_RULING_BARRED), (kind, house, hindi)
        assert not re.search(r"[A-Za-z]", hindi), (kind, house, hindi)
    for kind in ("Jupiter", "Saturn", "nodes"):
        hindis = [hi for (k, _), (_, hi) in _T_HI_RAMAN.items() if k == kind]
        assert len(set(hindis)) == len(hindis) == 9, (kind, hindis)
    # the emitter's typed dict is the ruling: a phrase changed there cannot satisfy both this file and the page
    assert _HI_RAMAN == {k: hi for k, (_, hi) in _T_HI_RAMAN.items()}
    # दुर्भाग्य is in exactly one phrase (Saturn 9th), the classical text's word, kept literal
    assert [k for k, (_, hi) in _T_HI_RAMAN.items() if "दुर्भाग्य" in hi] == [("Saturn", 9)]
    seen = set()
    for fold in _hi_folds(_hi_html(client)).values():
        for frames in fold["frames"]:
            for kind, house, quote, _ in frames:
                assert quote == _T_HI_RAMAN[(kind, house)][1], (kind, house, quote)
                seen.add((kind, house))
    assert seen == set(_T_HI_RAMAN), sorted(set(_T_HI_RAMAN) - seen)


def test_hindi_frames_are_the_english_frames_block_for_block_through_the_typed_map(client):
    hi = _hi_folds(_hi_html(client))
    en = _en_page_frames(_page(client, SLUG))
    assert list(hi) == list(en) == ZODIAC
    verdict_hi = {v: k for k, v in _T_HI_VERDICT.items()}
    total = nonempty = 0
    where: dict[tuple, set[str]] = {}
    for moon in ZODIAC:
        assert len(hi[moon]["frames"]) == len(en[moon]) == 6
        for k, (label, _) in enumerate(_AUDITOR_AREAS):
            want = []
            for kind, house, _, quote, mv in en[moon][k]:
                assert quote == _T_HI_RAMAN[(kind, house)][0], (moon, label, kind, house, quote)
                want.append((kind, house, _T_HI_RAMAN[(kind, house)][1], verdict_hi[mv] if mv else None))
            have = hi[moon]["frames"][k]
            assert have == want, (moon, label, have, want)
            total += len(have)
            nonempty += bool(have)
            for kind, house, *_ in have:
                where.setdefault((kind, house), set()).add(label)
            # a frame is its own <p> inside the block's Source fold, never in the reading above it (#2073)
            assert not any(x in hi[moon]["blocks"][k][1] for x in ('"', "बताया गया है", "बताती है")), (moon, label)
            if label in _AUDITOR_EMPTY and moon in _AUDITOR_EMPTY[label]:
                assert have == [], (moon, label)
    assert (total, nonempty) == (77, 53), (total, nonempty)
    # the same frames, folded: every area has exactly one closed Source fold, even the 19 with no occupation (rule line only)
    assert all(len(fold["frames"]) == len(fold["details"]) == 6 for fold in hi.values())
    # not filtered to a "relevant" area: the 2nd-house frame under BOTH Money and Family, the 6th under BOTH Career and
    # Health, for at least one sign each, so this cannot pass vacuously
    assert any({"Money", "Family"} <= where.get((k, 2), set()) for k in ("Jupiter", "Saturn", "nodes"))
    assert any({"Career", "Health"} <= where.get((k, 6), set()) for k in ("Jupiter", "Saturn", "nodes"))


def test_hindi_mixed_sentence_is_on_exactly_jupiter_1_jupiter_9_saturn_11(client):
    html = _hi_html(client)
    want = {(k, h): _T_HI_VERDICT_BY_EN[v] for (k, h), v in _AUDITOR_MIXED.items()}
    assert want == {("Jupiter", 1): "अनुकूल नहीं", ("Jupiter", 9): "अनुकूल", ("Saturn", 11): "अनुकूल"}
    n = 0
    for moon, fold in _hi_folds(html).items():
        for frames in fold["frames"]:
            for kind, house, _, word in frames:
                assert word == want.get((kind, house)), (moon, kind, house, word)
                n += word is not None
    assert n == 8, n
    text = _hindi_text(html)
    # two distinct sentences, 8 each: the frame's own ("उसी ग्रंथ का ... फल दोनों ओर संकेत करता है", in the Source fold) and the
    # reading's fixed tail (#2073, "ग्रंथ इस स्थिति के लिए दोनों ओर संकेत करता है"), one per mixed occupation sentence
    assert text.count("बताया गया फल दोनों ओर संकेत करता है") == 8 and text.count("सामंजस्य नहीं बिठाता") == 8
    assert text.count(_T_HI_TAIL + "।") == 8 and text.count("दोनों ओर संकेत करता है") == 16
    assert "मिश्रित" not in text


_T_HI_VERDICT_BY_EN = {v: k for k, v in _T_HI_VERDICT.items()}


def test_hindi_rahu_ketu_declaration_once_and_ketu_is_never_a_subject(client):
    html = _hi_html(client)
    text = _hindi_text(html)
    # Ketu as the doer, which the classical text never says. Checked first and on the whole page, so it is the regex that
    # trips on "केतु का फल" and not the frame grammar behind it.
    assert not re.search(r"केतु (?:देता|देती|लाता|करता|का फल)", text)
    assert text.count(_T_RK_DECL) == 1 and _hi_segment_paragraphs(html)[2] == _T_RK_DECL
    assert not re.search(r"रमन|अध्याय|\bBV\b|[A-Za-z]", _T_RK_DECL), "the declaration names no author or book"
    nodes = re.findall(r"<p>(शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची.*?)</p>", _hi_area_segment(html), re.S)
    assert nodes, "no nodes frame on the page: this test would pass vacuously"
    for p in nodes:
        p = _plain(p)
        assert p.count("राहु") == 1 and p.count("केतु") == 1 and "की एक ही सूची" in p, p
    for p in re.findall(r"<p>(शास्त्रीय ग्रंथ में भाव \d+ में .*?)</p>", _hi_area_segment(html), re.S):
        assert "राहु" not in p and "केतु" not in p, p
    # every frame is one or the other, and the page's nodes frames are exactly the typed nodes entries
    assert len(_hi_frame_paragraphs(html)) == 77
    assert sum(1 for fold in _hi_folds(html).values() for fr in fold["frames"] for k, *_ in fr if k == "nodes") == len(nodes)


def test_hindi_intro_changes_are_the_rulings_exact_sentences(client):
    html = _hi_html(client)
    text = _hindi_text(html)
    paras = _hi_segment_paragraphs(html)
    intro = [p if p is not None else _T_RK_DECL for p in _T_HI_INTRO]
    # #2073: the five old intro paragraphs are replaced, not kept beside the new ones; the order is the ruling's
    assert paras[:5] == intro, paras[:5]
    assert paras[5] == _T_HI_SECTION_LEAD, paras[5]
    for gone in ("हर खंड में बताया गया है", "तालिका ग्रह के भाव का आकलन करती है", "शास्त्रीय ग्रंथ के अपने शब्द",
                 "व्याख्या जोड़े बिना", "पूर्वानुमान नहीं हैं"):
        assert gone not in text, gone
    # #2075: the disclosure that the quotes are a rendering of the English text, in the intro AND in every Source summary
    assert "अनुवाद" in paras[1] and text.count("अनुवाद") >= 1 + 72, text.count("अनुवाद")
    assert "अपने शब्द" not in text


def test_hindi_frames_name_no_author_book_chapter_or_page_and_use_no_barred_word(client):
    html = _hi_html(client)
    frames = _hi_frame_paragraphs(html)
    assert len(frames) == 77
    # the frames, the whole intro and section lead, and (#2073) every summary and reading on the page
    intro = _hi_segment_paragraphs(html)[:6]
    readings = [x for fold in _hi_folds(html).values() for x in (fold["summary"], *(t for _, t in fold["blocks"]))]
    assert len(readings) == 84
    checked = frames + intro + readings

    def problems(text: str) -> list[str]:
        found = [w for w in ("रमन", "अध्याय", "पृ.", "Raman") if w in text]
        found += re.findall(r"[A-Za-z]+", text)
        found += re.findall(r"पृष्ठ\s*\d+|(?<!यह )पृष्ठ", text)        # "यह पृष्ठ" (this page) is the mixed sentence's own words
        found += [w for w in _T_HI_RULING_BARRED if re.search(_HI_WHOLE.format(w), text)]
        return found

    for text in checked:
        assert not problems(text), (problems(text), text)
    # the same checks are not vacuous: each barred shape trips them
    for sample in ("रमन के अनुसार", "अध्याय 12", "BV 12", "पृष्ठ 98", "वियोग", "फल होगा", "भविष्यवाणी"):
        assert problems(sample), sample


def test_hindi_frame_words_are_whole_word_unreviewed_or_the_repos_own(client):
    strings = _all_hindi_strings()
    hits = lambda w: sum(1 for v in strings if re.search(_HI_WHOLE.format(w), v))  # noqa: E731
    for w in _HI_FRAME_PRECEDENT:
        assert hits(w) >= 1, f"{w!r} no longer has a precedent in i18n: move it to UNREVIEWED_FRAME_WORDS"
    for w in UNREVIEWED_FRAME_WORDS:
        assert hits(w) == 0, f"{w!r} now has a whole-word precedent in i18n: move it to _HI_FRAME_PRECEDENT"
    # and each unreviewed word is actually on the page, in the new frames or intro, so the list names real wording
    html = _hi_html(client)
    folds = _hi_folds(html)
    new_text = " ".join(_hi_frame_paragraphs(html) + _hi_segment_paragraphs(html)[:6] + [_T_HI_RULE_LINE]
                        + [x for f in folds.values() for x in (f["summary"], *(f"{h} {t}" for h, t in f["blocks"]), *f["sources"])])
    for w in UNREVIEWED_FRAME_WORDS:
        assert w in new_text, w


def test_hindi_json_ld_date_modified_is_not_older_than_the_sitemap_lastmod(client):
    html = _hi_html(client)
    article = _hi_ld(html, "Article")[0]
    xml = client.get("/sitemap.xml").text
    lastmods = {re.search(r"<loc>([^<]*)</loc>", b).group(1): re.search(r"<lastmod>([^<]*)</lastmod>", b).group(1)
                for b in re.findall(r"<url>(.*?)</url>", xml, re.S) if re.search(rf"<loc>[^<]*{re.escape(EN_PATH)}</loc>", b)}
    assert len(lastmods) == 2 and len(set(lastmods.values())) == 1, lastmods
    stamp = next(iter(lastmods.values()))
    # ISO dates compare as strings. A Hindi stamp that lags the shared sitemap stamp claims the page is older than we say.
    assert article["dateModified"] >= stamp, (article["dateModified"], stamp)
    assert article["datePublished"] <= article["dateModified"]


if __name__ == "__main__":
    _main()
