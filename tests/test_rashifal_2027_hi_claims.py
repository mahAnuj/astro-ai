"""#1926: /hi/learn/rashifal-2027/ says in Hindi exactly what /learn/rashifal-2027/ says, and nothing else.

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

#1978 adds six life-area blocks per sign, behind one <details> fold per sign, under a new h2 (see `_HI_INTRO`
and `_hi_areas_html`). Each Hindi block is a strict SUBSET of the English block it translates: the same houses,
verdicts and date windows, in fixed sentence frames; the English "X are in neither the 10th nor the 6th" sentence is
not carried. The gloss words come from the astro-auditor's ruling (`_HI_GLOSS`); `career` has no Hindi gloss because
करियर is on `_HI_BANNED`. Five terms have no precedent in i18n (UNREVIEWED): शरीर, माता, पूर्वपुण्य, व्यवसाय, उपचय.
The sentence frames are new sentences built from repo words: same native review.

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
  * JSON-LD: an `Article` whose `url` and `mainEntityOfPage.@id` are `{site}/hi/learn/rashifal-2027/`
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
from test_rashifal_2027_claims import (  # noqa: E402  helpers only, never test functions
    IST, SANSKRIT, ZODIAC, _BANNED, _PHASE_BY_HOUSE, _MODERN, _article, _dt, _ingresses, _oracle, _page,
    _parse_line, _plain, _sade_sati_signs, _table, _verdict, _windows, _within_a_day,
    JUPITER_FAVOURABLE, RAHU_FAVOURABLE, SATURN_FAVOURABLE, SLUG,
)
from test_rashifal_2027_claims import (  # noqa: E402,F401  #1978: the life-area helpers and the auditor's typed tables
    _AUDITOR_AREAS, _AUDITOR_EMPTY, _AUDITOR_GLOSS, _expected_area, _groups, _house_sources, _planets, _same_window,
    _folds as _en_folds, _parse_area as _en_parse_area,
)

ROOT = Path(__file__).resolve().parent.parent
HI_PATH = f"/hi/learn/{SLUG}/"
EN_PATH = f"/learn/{SLUG}/"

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
    # without one (astro-auditor ruling on the Hindi gloss, plus उपचय in the caveat) are UNREVIEWED.
    "or": "या",                        # i18n has it as a whole word
    "profession": "व्यवसाय",            # NO precedent as a whole word (UNREVIEWED); the label and the 10th-house gloss
    "body": "शरीर",                    # NO precedent (UNREVIEWED)
    "mother": "माता",                  # NO precedent (UNREVIEWED)
    "purva punya": "पूर्वपुण्य",         # NO precedent (UNREVIEWED)
    "upachaya": "उपचय",                # NO precedent (UNREVIEWED); the caveat's reason the 6th is table-favourable
}
UNREVIEWED = ("अनुकूल नहीं", "आधुनिक प्रचलन", HI["faq heading"], HI["faq q1"], HI["faq q2"], HI["faq q3"],
              HI["counted from moon"], HI["moon sign defined"], HI["true node clause"],
              HI["profession"], HI["body"], HI["mother"], HI["purva punya"], HI["upachaya"])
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

_HI_LABELS = {"Career": HI["profession"], "Money": "धन", "Marriage and partnerships": "विवाह और साझेदारी",
              "Health": "स्वास्थ्य", "Family": "परिवार", "Luck": "भाग्य"}
# English gloss word -> Hindi, from the astro-auditor ruling. `career` is dropped (करियर is barred), never replaced:
# dropping a word keeps the Hindi a subset of the English, adding one with no English counterpart would not.
_HI_GLOSS = {"profession": HI["profession"], "karma": "कर्म", "service": "सेवा", "wealth": "धन", "income": "आय",
             "gains": "लाभ", "marriage": "विवाह", "body": HI["body"], "health": "स्वास्थ्य", "family": "परिवार",
             "speech": "वाणी", "mother": HI["mother"], "fortune": "भाग्य", "purva punya": HI["purva punya"]}
_HI_GLOSS_DROPPED = ("career",)
# Typed once. The 6th is "an upachaya" in knowledge/houses.md (3, 6, 10, 11); the table (and this page's own text)
# counts Saturn, Rahu and Ketu favourable in the 3rd, 6th and 11th.
_HI_UPACHAYA = (f"शनि, राहु और केतु भाव 6 में तालिका के अनुसार अनुकूल हैं, क्योंकि भाव 6 {HI['upachaya']} भाव है।")
_HI_CAVEAT = f"नीचे का हर आकलन शास्त्रीय तालिका द्वारा ग्रह के भाव का आकलन है, उस क्षेत्र के बारे में कथन नहीं। {_HI_UPACHAYA}"
_HI_SUMMARY = "छह जीवन क्षेत्र"
_HI_H2 = "जीवन के छह क्षेत्र, चंद्र राशि से पढ़े गए"
_HI_INTRO = (
    "हर क्षेत्र उस भाव या उन भावों से पढ़ा जाता है जो शास्त्रीय ग्रंथ उसे देते हैं, और भाव आपकी चंद्र राशि से "
    "गिने जाते हैं, कुंडली के लग्न से नहीं।",
    "हर खंड में बताया गया है कि 2027 में शनि, गुरु, राहु और केतु में से कौन उस भाव में है, किस तारीख़ को "
    "बदलता है, और शास्त्रीय गोचर तालिका उस स्थिति को क्या गिनती है।",
    f"तालिका ग्रह के भाव का आकलन करती है, क्षेत्र का नहीं, और किसी घटना का वर्णन नहीं करती। {_HI_UPACHAYA}",
)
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


def _hi_area_paragraph(moon: str, o: dict, houses: tuple) -> str:
    only = set(houses)
    name = f"{_hindi_name(moon)} {HI['rashi']} के लिए"
    present = [(n, st, fav, _groups(st, only)) for n, st, fav in _planets(o) if _groups(st, only)]
    if not present:
        four = _hi_join([HI[n] for n, _, _ in _planets(o)])
        where = f" {HI['or']} ".join(str(h) for h in houses)
        return (f"{name}, {four} {HI['in']} {HI['from']} कोई भी 2027 {HI['in']} {HI['house']} {where} {HI['in']} नहीं है, इसलिए "
                f"इसके लिए बताने को कुछ नहीं है। यह पृष्ठ केवल इन्हीं चार ग्रहों को गिनता है।")
    placed, rated = [], []
    for k, (n, st, fav, groups) in enumerate(present):
        clauses = _hi_join([f"{_hi_when(w)} {HI['house']} {h} {HI['in']}" for h, w in groups.items()])
        placed.append((f"{name}, " if not placed else "") + f"{HI[n]} {clauses} है।")
        verdicts = _hi_join([f"{HI['house']} {h} {HI['in']} {HI[_verdict(h, fav)]} ({_hi_when(w)})"
                             for h, w in groups.items()])
        rated.append(f"{'शास्त्रीय गोचर तालिका' if k == 0 else 'वही तालिका'} {HI[n]} को {verdicts} गिनती है।")
    return " ".join(placed + rated)


def _hi_fold(i: int) -> str:
    moon = ZODIAC[i]
    o = _oracle(moon)
    out = [f'    <h3 class="{_HI_H3_CLASS}">{_hindi_name(moon)} {HI["rashi"]}</h3>',
           '    <details class="mb-2">',
           f'      <summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">{_HI_SUMMARY}</summary>',
           f'      <p class="text-sm text-bhagya-muted">{_HI_CAVEAT}</p>']
    for label, houses in _AUDITOR_AREAS:
        out.append(f'      <h4 class="{_HI_H4_CLASS}">{_hi_area_heading(label, houses)}</h4>')
        out.append(f"      <p>{_hi_area_paragraph(moon, o, houses)}</p>")
    out.append("    </details>")
    return "\n".join(out)


def _hi_key_line(label: str, houses: tuple) -> str:
    parts = [f"{HI['house']} {h} (" + ", ".join(_HI_GLOSS[w] for w in _AUDITOR_GLOSS[label][h]
                                              if w not in _HI_GLOSS_DROPPED) + ")" for h in houses]
    return f"{_HI_LABELS[label]}: चंद्र राशि से {f' {HI['and']} '.join(parts)}।"


def _hi_marriage_empty() -> int:
    """How many of the 12 Moon signs have none of the four planets in the 7th, counted from the sky."""
    return sum(1 for m in ZODIAC if not any(_groups(st, {7}) for _, st, _ in _planets(_oracle(m))))


def _hi_areas_html() -> str:
    """Everything after the typed h2 and intro: the key, the Marriage-count paragraph, then 12 x (h3 + fold)."""
    items = "\n".join(f"      <li>{_hi_key_line(label, houses)}</li>" for label, houses in _AUDITOR_AREAS)
    count = (f"    <p>{_HI_LABELS['Marriage and partnerships']} के लिए केवल {HI['house']} 7 गिना गया है, और 2027 "
             f"{HI['in']} शनि, गुरु, राहु और केतु {HI['in']} से कोई भी 12 {HI['in']} से {_hi_marriage_empty()} "
             f"चंद्र राशियों के लिए {HI['house']} 7 {HI['in']} नहीं है। उन खंडों में बताने को कुछ नहीं है, "
             f"और उन्हें किसी दूसरे भाव से नहीं भरा गया है।</p>")
    key = f'    <ul class="list-disc pl-6 space-y-2">\n{items}\n    </ul>\n\n{count}'
    return key + "\n\n" + "\n\n".join(_hi_fold(i) for i in range(12))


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
    return r.text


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
                               HI["profession"], HI["body"], HI["mother"], HI["purva punya"], HI["upachaya"]}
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
               "विवाह और साझेदारी (चंद्र राशि से भाव 7)", "स्वास्थ्य (चंद्र राशि से भाव 1 और 6)",
               "परिवार (चंद्र राशि से भाव 2 और 4)", "भाग्य (चंद्र राशि से भाव 9 और 5)")
_T_KEY_LINES = (
    "व्यवसाय: चंद्र राशि से भाव 10 (व्यवसाय, कर्म) और भाव 6 (सेवा)।",
    "धन: चंद्र राशि से भाव 2 (धन) और भाव 11 (आय, लाभ)।",
    "विवाह और साझेदारी: चंद्र राशि से भाव 7 (विवाह)।",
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
_T_EMPTY_TRACKS = "यह पृष्ठ केवल इन्हीं चार ग्रहों को गिनता है।"
_T_LEAD, _T_NEXT = "शास्त्रीय गोचर तालिका", "वही तालिका"
_HI_FOLD = re.compile(r'<h3\b([^>]*)>([^<]*)</h3>\s*<details class="mb-2">\s*<summary class="[^"]*">([^<]*)</summary>'
                      r'(.*?)</details>', re.S)
_HI_AREA_WORDS = re.compile(r"(?<![ऀ-ॿ])(?:व्यवसाय|धन|विवाह|साझेदारी|स्वास्थ्य|परिवार|भाग्य|कर्म|सेवा|आय|लाभ|शरीर|वाणी|"
                            r"माता|पूर्वपुण्य)(?![ऀ-ॿ])")


def _hi_article(html: str) -> str:
    return _main_region(html).split("</article>")[0]


def _hi_folds(html: str) -> dict[str, dict]:
    """Moon sign -> {'h3': text, 'summary': text, 'caveat': text, 'blocks': [(h4, paragraph), ...]} for the 12 folds."""
    out = {}
    for attrs, h3, summary, body in _HI_FOLD.findall(_hi_article(html)):
        caveat = re.match(r'\s*<p class="[^"]*">(.*?)</p>', body, re.S)
        assert caveat, h3
        pairs = re.findall(r'<h4 class="[^"]*">(.*?)</h4>\s*<p>(.*?)</p>', body, re.S)
        rest = re.sub(r'<h4 class="[^"]*">.*?</h4>\s*<p>.*?</p>', "", body[caveat.end():], flags=re.S)
        assert not rest.strip(), f"{h3}: markup in the fold that is neither the caveat nor an h4 + p pair: {rest[:80]!r}"
        sign = next((z for z in ZODIAC if h3 == f"{_hindi_name(z)} {HI['rashi']}"), None)
        assert sign and sign not in out, (h3, sign)
        out[sign] = {"attrs": attrs, "h3": h3, "summary": summary, "caveat": _plain(caveat.group(1)),
                     "blocks": [(_plain(h), _plain(p)) for h, p in pairs]}
    assert list(out) == ZODIAC, list(out)
    return out


def _hi_area_segment(html: str) -> str:
    """From the new h2 to the next h2 after the last fold: the h2, the intro, the key, the count and the 12 folds."""
    article = _hi_article(html)
    start = article.index(f">{_HI_H2}</h2>")
    end = article.index("<h2", article.rindex("</details>"))
    return article[start:end]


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


def _hi_parse_area(moon: str, text: str) -> dict:
    """The page's own sentences for one block -> placements, verdicts, the nothing-sentence and the order of sentence
    kinds. A STRICT grammar: any sentence outside the five pinned frames raises, so a reworded or added sentence is red."""
    name = f"{_hindi_name(moon)} {HI['rashi']} के लिए"
    got = {"placed": {}, "verdicts": {}, "nothing": None, "tracks": False, "leads": [], "order": ""}
    sentences = re.split(r"(?<=।) ", text)
    assert " ".join(sentences) == text and all(s.endswith("।") for s in sentences), (moon, text)
    win = _hi_win_rx()
    planet = "|".join(_T_PLANET_EN)
    for sentence in sentences:
        if m := re.fullmatch(rf"{name}, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव (\d+(?: या \d+)?) में नहीं है, "
                             rf"इसलिए इसके लिए बताने को कुछ नहीं है।", sentence):
            got["nothing"] = [int(x) for x in m.group(1).split(" या ")]
            got["order"] += "N"
        elif sentence == _T_EMPTY_TRACKS:
            got["tracks"] = True
            got["order"] += "T"
        elif m := re.fullmatch(rf"(?:{name}, )?({planet}) (.*) है।", sentence):
            clause = rf"{win}(?: {HI['and']} {win})* {HI['house']} \d+ {HI['in']}"
            assert re.fullmatch(rf"{clause}(?: {HI['and']} {clause})*", m.group(2)), (moon, sentence)
            parsed = []
            for cm in re.finditer(rf"({win}(?: {HI['and']} {win})*) {HI['house']} (\d+) {HI['in']}", m.group(2)):
                parsed.append((int(cm.group(2)), _hi_windows(cm.group(1))))
            got["placed"][_T_PLANET_EN[m.group(1)]] = parsed
            got["order"] += "P"
        elif m := re.fullmatch(rf"({_T_LEAD}|{_T_NEXT}) ({planet}) को (.*) गिनती है।", sentence):
            clause = rf"{HI['house']} \d+ {HI['in']} (?:{HI['unfavourable']}|{HI['favourable']}) \([^)]*\)"
            assert re.fullmatch(rf"{clause}(?: {HI['and']} {clause})*", m.group(3)), (moon, sentence)
            got["leads"].append(m.group(1))
            got["verdicts"][_T_PLANET_EN[m.group(2)]] = [
                ("unfavourable" if v == HI["unfavourable"] else "favourable", int(h), _hi_windows(w))
                for h, v, w in re.findall(rf"{HI['house']} (\d+) {HI['in']} ({HI['unfavourable']}|{HI['favourable']}) "
                                          rf"\(([^)]*)\)", m.group(3))]
            got["order"] += "V"
        else:
            raise AssertionError(f"{moon}: sentence not in the pinned grammar: {sentence!r}")
    return got


def test_hindi_area_folds_are_twelve_in_order_each_after_its_own_sign_with_six_headings(client):
    html = _hi_html(client)
    main = _main_region(html)
    folds = _hi_folds(html)
    # twelve folds in the article and the three FAQ <details> after it, and nothing else that folds
    assert main.count("<details") == 15 and main.count('<details class="mb-2">') == 12, main.count("<details")
    assert _hi_article(html).count("<details") == 12 and main.split("</article>")[1].count("<details") == 3
    # each fold is the element straight after its own sign's h3 (the regex needs h3, details, summary adjacent)
    assert [f["h3"] for f in folds.values()] == [f"{_hindi_name(z)} {HI['rashi']}" for z in ZODIAC]
    assert main.count("<h4") == 72 and len(re.findall(r"<h3\b", main)) == 12
    for moon, fold in folds.items():
        assert [h for h, _ in fold["blocks"]] == list(_T_HEADINGS), moon
        assert fold["summary"] == _HI_SUMMARY and fold["caveat"] == _HI_CAVEAT, moon
        # the row ids are the twelve slugs on the table rows: the new h3s carry NO id, so ids.count(slug) stays 1
        assert "id=" not in fold["attrs"], f"{moon}: an id on the new h3 would duplicate the table row id"
    assert not re.search(r'<(?:h3|h4|details|summary|p)\b[^>]*\bid="', _hi_area_segment(html))
    # one table, and the folds sit after it and before the closing paragraphs
    assert main.count("<table") == 1
    assert main.index("</table>") < main.index(f">{_HI_H2}</h2>") < main.index(f">{_hindi_name('Aries')} {HI['rashi']}</h3>")
    assert main.rindex("</details>", 0, main.index("</article>")) < main.index("व्यक्तिगत पठन")


def test_every_hindi_area_placement_and_verdict_is_recomputed_from_the_ephemeris(client):
    folds = _hi_folds(_hi_html(client))
    for moon in ZODIAC:
        for (label, houses), (_, text) in zip(_AUDITOR_AREAS, folds[moon]["blocks"]):
            want = _expected_area(moon, houses)
            got = _hi_parse_area(moon, text)
            ctx = (moon, label)
            assert list(got["placed"]) == list(want), (ctx, list(got["placed"]), list(want))
            assert list(got["verdicts"]) == list(want), ctx
            for planet, groups in want.items():
                assert [h for h, _ in got["placed"][planet]] == [h for h, _ in groups], (ctx, planet)
                assert [h for _, h, _ in got["verdicts"][planet]] == [h for h, _ in groups], (ctx, planet)
                for (h, wins), (ph, pwins), (verdict, vh, vwins) in zip(groups, got["placed"][planet],
                                                                         got["verdicts"][planet]):
                    assert verdict == _verdict(h, _T_FAV[planet]), (ctx, planet, h, verdict)
                    for page_wins in (pwins, vwins):
                        assert len(page_wins) == len(wins) and all(_same_window(a, b) for a, b in zip(page_wins, wins)), (
                            ctx, planet, h, page_wins, wins)
            if want:
                n = len(want)
                # every placement sentence first, then every verdict sentence; the first leads with the table, the rest 'वही'
                assert got["order"] == "P" * n + "V" * n, (ctx, got["order"])
                assert got["leads"] == [_T_LEAD] + [_T_NEXT] * (n - 1), ctx
                assert got["nothing"] is None and not got["tracks"], ctx
                assert text.startswith(f"{_hindi_name(moon)} {HI['rashi']} के लिए, "), ctx
                assert text.count("के लिए,") == 1, ctx
            else:
                assert got["order"] == "NT" and got["nothing"] == list(houses) and got["tracks"], (ctx, got["order"])
                assert not got["placed"] and not got["verdicts"] and not got["leads"], ctx


def test_hindi_area_blocks_say_what_the_english_blocks_say_as_a_strict_subset(client):
    """The same planets, houses, verdicts and windows block for block; the English 'neither the Nth nor the Mth'
    sentence is the one thing the Hindi drops (it is the only English sentence with no Hindi counterpart)."""
    hi = _hi_folds(_hi_html(client))
    en = _en_folds(_page(client, SLUG))
    assert list(hi) == list(en) == ZODIAC
    dropped = 0
    for moon in ZODIAC:
        assert len(hi[moon]["blocks"]) == len(en[moon]["blocks"]) == 6
        for (label, houses), (_, htext), (_, etext) in zip(_AUDITOR_AREAS, hi[moon]["blocks"], en[moon]["blocks"]):
            h, e = _hi_parse_area(moon, htext), _en_parse_area(moon, etext)
            ctx = (moon, label)
            assert list(h["placed"]) == list(e["placed"]) and list(h["verdicts"]) == list(e["verdicts"]), ctx
            assert h["placed"] == e["placed"] and h["verdicts"] == e["verdicts"], ctx
            assert bool(h["nothing"]) == bool(e["nothing"]) and h["tracks"] == bool(e.get("tracks")), ctx
            dropped += bool(e["absent"])
    assert dropped > 0, "no English block carries the 'neither' sentence, so the subset claim tests nothing"


def test_hindi_nothing_to_report_is_exactly_the_auditors_nineteen_blocks_and_marriage_says_six(client):
    html = _hi_html(client)
    folds = _hi_folds(html)
    total = 0
    for k, (label, houses) in enumerate(_AUDITOR_AREAS):
        on_page = {m for m in ZODIAC if _hi_parse_area(m, folds[m]["blocks"][k][1])["nothing"] is not None}
        from_sky = {m for m in ZODIAC if not _expected_area(m, houses)}
        assert on_page == from_sky == _AUDITOR_EMPTY[label], (label, on_page, from_sky)
        total += len(on_page)
    # the auditor's per-area counts are 3 + 2 + 6 + 3 + 2 + 3; the plan said 20 and the ruling's own table sums to 19
    assert [len(_AUDITOR_EMPTY[label]) for label, _ in _AUDITOR_AREAS] == [3, 2, 6, 3, 2, 3] and total == 19, total
    text = _plain(_hi_article(html))
    n = re.search(rf"12 {HI['in']} से (\d+) चंद्र राशियों के लिए {HI['house']} 7 {HI['in']} नहीं है", text)
    assert n and int(n.group(1)) == len(_AUDITOR_EMPTY["Marriage and partnerships"]) == 6
    assert text.count("12 में से") == 1


def test_three_typed_hindi_area_blocks_equal_the_auditor_table(client):
    """Gemini Career (one planet, two stretches), Gemini Family (Jupiter in BOTH houses, Ketu all year) and Aries
    Marriage (nothing to report), typed in Hindi from the ruling's ephemeris table and independent of every helper."""
    folds = _hi_folds(_hi_html(client))
    gemini = dict(folds["Gemini"]["blocks"])
    assert gemini["व्यवसाय (चंद्र राशि से भाव 10 और 6)"] == (
        "मिथुन राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 10 में है। शास्त्रीय गोचर तालिका शनि को भाव 10 में "
        "अनुकूल नहीं (3 जून तक और 20 अक्टूबर से) गिनती है।")
    assert gemini["परिवार (चंद्र राशि से भाव 2 और 4)"] == (
        "मिथुन राशि के लिए, गुरु 25 जनवरी से 26 जून तक भाव 2 में और 26 नवंबर से भाव 4 में है। केतु पूरे वर्ष भाव 2 में है। "
        "शास्त्रीय गोचर तालिका गुरु को भाव 2 में अनुकूल (25 जनवरी से 26 जून तक) और भाव 4 में अनुकूल नहीं (26 नवंबर से) "
        "गिनती है। वही तालिका केतु को भाव 2 में अनुकूल नहीं (पूरे वर्ष) गिनती है।")
    aries = dict(folds["Aries"]["blocks"])
    assert aries["विवाह और साझेदारी (चंद्र राशि से भाव 7)"] == (
        "मेष राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 7 में नहीं है, इसलिए इसके लिए बताने को कुछ "
        "नहीं है। यह पृष्ठ केवल इन्हीं चार ग्रहों को गिनता है।")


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
    for fixed in (*_HI_INTRO, *_T_KEY_LINES):
        assert text.count(fixed) == 1, (text.count(fixed), fixed)
    assert text.count(_HI_CAVEAT) == 12
    assert html.count(f">{_HI_H2}</h2>") == 1 and html.count(f">{_HI_SUMMARY}</summary>") == 12
    assert text.count(_T_EMPTY_TRACKS) == 19, "the 'only these four planets' sentence is the nineteen empty blocks, no more"
    marriage = "विवाह और साझेदारी के लिए केवल भाव 7 गिना गया है"
    assert text.count(marriage) == 1 and text.count("उन्हें किसी दूसरे भाव से नहीं भरा गया है") == 1
    # the upachaya reason is the caveat's: once per fold plus once in the third intro paragraph
    assert text.count(_HI_UPACHAYA) == 13
    # Ketu is named beside Saturn and Rahu because the table's list for the nodes covers both (RAHU_FAVOURABLE)
    assert RAHU_FAVOURABLE == SATURN_FAVOURABLE and "केतु" in _HI_UPACHAYA


_HI_AREA_STRINGS = {s: 12 for s in _T_HEADINGS}
_HI_AREA_STRINGS.update({line: 1 for line in _T_KEY_LINES})
_HI_AREA_STRINGS["विवाह और साझेदारी के लिए केवल भाव 7 गिना गया है"] = 1


def _strip_hi_area_strings(text: str) -> str:
    """Remove the exact strings that must name an area or a gloss word (headings, key lines, the Marriage count's
    opening), each asserted to occur exactly as often as it should first. The word list is NOT loosened."""
    for string, times in _HI_AREA_STRINGS.items():
        assert text.count(string) == times, (text.count(string), times, string)
        text = text.replace(string, " ")
    return text


def test_no_area_or_gloss_word_in_any_hindi_per_sign_paragraph_or_elsewhere_in_the_section(client):
    html = _hi_html(client)
    for moon, fold in _hi_folds(html).items():
        for heading, text in fold["blocks"]:
            hit = _HI_AREA_WORDS.search(text)
            assert not hit, f"{moon} / {heading}: {hit.group(0)!r} in the placement or verdict paragraph"
    # the whole section once headings and key lines are taken out: the intro, caveat, count and paragraphs name no area
    rest = _strip_hi_area_strings(_plain(_hi_area_segment(html)))
    hit = _HI_AREA_WORDS.search(rest)
    assert not hit, f"{hit.group(0)!r} near {rest[max(0, hit.start() - 40):hit.end() + 40]!r}"
    # धन must not be a hit inside धनु (Sagittarius), which the h3 and the paragraphs carry
    assert "धनु राशि" in _plain(_hi_area_segment(html)) and not _HI_AREA_WORDS.search("धनु राशि के लिए")


# Barred in the new section: a prediction, a probability, an outcome, a score, a hedge, or the Lagna reading. "आपके भाव N"
# would say the house is the reader's own (counted from the Lagna); the table rates a planet's house from the MOON.
_HI_BARRED_AREA = (r"होगा", r"होगी", r"होंगे", r"संभावना", r"देगा", r"देगी", r"मिलेगा", r"मिलेगी", rf"{HI['favourable']} (?:नहीं )?के लिए",
                   r"मिश्रित", r"संतुलित", r"सुधार", r"रक्षा", r"सुरक्षा", r"आपके भाव \d+", r"आपका भाव")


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


if __name__ == "__main__":
    _main()
