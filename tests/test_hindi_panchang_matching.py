"""Panchang and Kundli Matching read in Hindi for Hindi readers, and two wrong English lines are right (owner, 2026-12-27).

The owner's words, to a list of three (these two pages, the 15 April example on /kundli, and "unlimited" saved charts): "Do all
three".

Two halves. The page half reads the RENDERED page: no English word may be left in <main> outside a short list of names, and the
values are the ones the English page prints. The rule half reads the tables in chart.py, muhurat.py and matching.py, so a name or
a note added there with no Hindi form fails here. Nothing calls a model.
"""
from __future__ import annotations

import html
import itertools
import re
from types import SimpleNamespace

import pytest

from astro_ai import chart, matching, matching_hi, muhurat, panchang_hi
from astro_ai.session import MAX_CHARTS

# English on the Hindi pages by design: a book written in English, a file type, and the place as the reader typed it.
NAMES = re.compile(r"\bMuhurtha\b|\bPDF\b|\bPune\b|\bTromso\b")
TROMSO = (69.6496, 18.9560, "Europe/Oslo")
FESTIVALS_DAY = "2026-01-14"      # two festivals on one day
READING_HI = "## कुल मेल\n" + "यह रिश्ता धैर्य से आगे बढ़ता है। " * 40
READING_EN = "## Overall Compatibility\n" + "A canned narrative body for the stub. " * 20
# The second person's date. Between them: 5/9, 6/8 and 2/12, a shared nadi, one nakshatra for both, and no dosha at all.
BRIDES = [f"1990-01-{day:02d}" for day in range(1, 29, 2)]


def _get(client, path: str, status: int = 200) -> str:
    r = client.get(path)
    assert r.status_code == status, (path, r.status_code)
    return r.text


def _main(page: str) -> str:
    return page.split('<main id="main-content"', 1)[1].split(">", 1)[1].split("</main>", 1)[0]


def _said(fragment: str) -> list[str]:
    body = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", fragment, flags=re.S)
    said = re.findall(r'\b(?:alt|title|aria-label|placeholder)="([^"]*)"', body)
    return [html.unescape(s).strip() for s in said + re.sub(r"<[^>]+>", "\n", body).split("\n") if s.strip()]


def _english(fragment: str) -> list[str]:
    return [s for s in _said(fragment) if re.search(r"[A-Za-z]{2,}", NAMES.sub(" ", s))]


def _head(page: str) -> str:
    title = re.search(r"<title>(.*?)</title>", page, re.S).group(1)
    return title + " " + re.search(r'<meta name="description" content="(.*?)">', page, re.S).group(1)


def _match(client, stub_llm, bride: str, lang: str, reading: str | None = None, **over) -> str:
    stub_llm(reading or (READING_HI if lang == "hi" else READING_EN))
    r = client.post(f"/matching?lang={lang}", data={
        "g_name": "", "g_birth_date": "1990-01-01", "g_birth_time": "10:00", "g_birth_place": "Pune",
        "b_name": "", "b_birth_date": bride, "b_birth_time": "10:00", "b_birth_place": "Pune", **over})
    assert r.status_code == 200, r.status_code
    return r.text


# --- the Panchang page --------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("path", ["/panchang", f"/panchang/{FESTIVALS_DAY}", "/panchang/2026-11-08", "/panchang/2027-06-20"])
def test_the_hindi_panchang_page_has_no_english_left_in_it(client, path):
    page = _get(client, f"{path}?lang=hi")
    assert _english(_main(page)) == []
    assert not re.search(r"[A-Za-z]{2,}", _head(page)), _head(page)
    for said in ("वार और स्वामी", "राहु काल (वर्जित)", "गुलिक काल (वर्जित)", "चौघड़िया: दिन के 8 भाग", "पंचांग क्या है?", 'value="मुंबई, भारत"'):
        assert said in page, said


@pytest.mark.parametrize("path", ["/panchang/2026-05-17", "/panchang/2026-06-24", "/panchang/2026-12-24"])
def test_a_polar_day_is_explained_in_hindi(client, monkeypatch, path):
    """The days that have no ordinary daylight, or no moonrise: the notes the page prints there and nowhere else."""
    monkeypatch.setattr(chart, "geocode_place", lambda place: TROMSO)
    main = _main(_get(client, f"{path}?lang=hi&city=Tromso"))
    assert _english(main) == []


@pytest.mark.parametrize("iso", [FESTIVALS_DAY, "2026-02-03", "2026-05-17", "2026-11-08"])
def test_the_hindi_panchang_prints_the_same_values(client, iso):
    """The same clock times in the same order, and the same festivals and links: only the words differ."""
    en, hi = _main(_get(client, f"/panchang/{iso}?lang=en")), _main(_get(client, f"/panchang/{iso}?lang=hi"))
    times = [re.findall(r"\b\d\d:\d\d\b", " ".join(_said(m))) for m in (en, hi)]
    assert times[0] == times[1] and len(times[0]) > 20
    links = [[h.removeprefix("/hi") for h in re.findall(r'href="([^"]*)"', m)] for m in (en, hi)]
    assert links[0] == links[1]
    for tag in ("<h1", "<h2", "<h3", "<li>", "<tr"):
        assert en.count(tag) == hi.count(tag), tag


def test_the_hindi_sentence_under_the_heading_carries_the_day(client):
    said = re.search(r"data-answer-sentence>(.*?)</p>", _get(client, "/panchang/2026-11-08?lang=hi")).group(1)
    assert re.fullmatch(r"मुंबई, भारत में रविवार, 8 नवंबर 2026: सूर्योदय पर कृष्ण \S+, चंद्र .+ नक्षत्र में, राहु काल \d\d:\d\d–\d\d:\d\d।", said), said


def test_the_english_panchang_keeps_its_words(client):
    page = _get(client, "/panchang/2026-02-03?lang=en")
    main = _main(page)
    for said in ("Day &amp; Lord", "Ruled by <strong>Mars</strong>. Favourable color: Red", "Computed for <strong>Mumbai, India</strong>",
                 "Choghadiya — 8 daytime windows", "What is Panchang?", 'value="Mumbai, India"', "Previous day"):
        assert said in main, said
    assert not re.search(r"[ऀ-ॿ]", " ".join(_said(main)) + _head(page))


def test_a_city_that_is_not_found_and_a_date_that_is_not_one_are_said_in_hindi(client, monkeypatch):
    from astro_ai.routes import panchang as route

    real = route.compute_chart

    def stub(d, t, place):
        if place == "Nowhereland":
            raise chart.ChartError("no such place", kind="place", place=place)
        return real(d, t, place)

    monkeypatch.setattr(route, "compute_chart", stub)
    page = _get(client, "/panchang?lang=hi&city=Nowhereland")
    assert "नाम की जगह नहीं मिली, इसलिए मुंबई का पंचांग दिखाया जा रहा है।" in page and "Couldn't geocode" not in page
    for path, status, title in (("/panchang/not-a-date", 404, "तारीख़ सही नहीं है"), ("/panchang/1700-01-01", 400, "इस तारीख़ का पंचांग नहीं है")):
        page = _get(client, f"{path}?lang=hi", status)
        assert f"{title}</h1>" in page and '<html lang="hi"' in page
        assert title not in _get(client, f"{path}?lang=en", status)


def test_every_name_and_note_on_the_panchang_page_has_a_hindi_form():
    names = [*chart._NITYA_YOGA_NAMES], [*chart._MOVABLE_KARANA_NAMES, *chart._FIXED_TAIL_KARANA_NAMES, chart._FIRST_KARANA_NAME], \
        [*muhurat._CHOGHADIYA_AUSPICIOUSNESS]
    notes = [*chart._TITHI_SIGNIFICANCE.values(), *chart._NITYA_YOGA_SIGNIFICANCE.values(), *chart._KARANA_SIGNIFICANCE.values(),
             *muhurat._CHOGHADIYA_AUSPICIOUSNESS.values()]
    assert [len(group) for group in names] == [27, 11, 7]
    for word in [*itertools.chain(*names), *notes]:
        assert not re.search(r"[A-Za-z]", panchang_hi.panchang_text(word, "hi")), word
        assert panchang_hi.panchang_text(word, "en") == word
    for group in names:
        assert len({panchang_hi.panchang_text(n, "hi") for n in group}) == len(group), "two names share one Hindi form"


def test_the_hindi_choghadiya_text_says_what_the_table_beside_it_says(client):
    """The English text calls Udveg neutral while the table marks it "Avoid". The Hindi text goes by the table."""
    main = _main(_get(client, "/panchang?lang=hi"))
    by_rating: dict[str, set[str]] = {}
    for name, rating in muhurat._CHOGHADIYA_AUSPICIOUSNESS.items():
        by_rating.setdefault({"best": "शुभ", "good": "शुभ"}.get(rating, rating), set()).add(panchang_hi.panchang_text(name, "hi"))
    intro = re.search(r"<strong>([^<]*)</strong> शुभ हैं; <strong>([^<]*)</strong> वर्जित हैं; <strong>([^<]*)</strong> सामान्य है।", main)
    below = re.search(r"जिनके नाम ([^(]*) \(शुभ\), ([^(]*) \(वर्जित\) और ([^(]*) \(सामान्य\) हैं।", main)
    for found in (intro, below):
        assert [set(g.split(" / ")) for g in found.groups()] == [by_rating["शुभ"], by_rating["avoid"], by_rating["neutral"]]


# --- the Kundli Matching form -------------------------------------------------------------------------------------------


def test_the_hindi_matching_form_has_no_english_left_in_it(client):
    page = _get(client, "/matching?lang=hi")
    assert _english(_main(page)) == [] and not re.search(r"[A-Za-z]{2,}", _head(page)), _head(page)
    for said in ("जन्म तिथि", "जैसे दिल्ली, भारत", "गणना हो रही है", "अष्टकूट गुण मिलान क्या है?", "आठ कूट", "इससे जुड़े लेख"):
        assert said in page, said


def test_the_matching_page_is_the_same_page_in_both_languages(client):
    """The form's fields, the pages linked, and how many headings and points there are."""
    en, hi = _main(_get(client, "/matching?lang=en")), _main(_get(client, "/matching?lang=hi"))

    def fields(main):
        return [sorted(re.findall(r'\b(type|name|id|maxlength|autocomplete)="([^"]*)"', tag)) + [" required" in tag]
                for tag in re.findall(r"<(?:input|button)\b[^>]*>", main)]

    assert fields(en) == fields(hi) and len(fields(en)) == 11
    assert re.findall(r'href="([^"]*)"', en) == re.findall(r'href="([^"]*)"', hi)
    for tag in ("<h1", "<h2", "<h3", "<li>"):
        assert en.count(tag) == hi.count(tag) > 0, tag
    for said in ("Birth date", "Computing&hellip;", "What is Ashtakoot Guna Milan?", "The 8 kootas"):
        assert said in en, said
    assert not re.search(r"[ऀ-ॿ]", " ".join(_said(en)))


def test_a_reader_with_saved_charts_picks_one_in_hindi(client, saved_chart):
    saved_chart(name="", birth_place="Pune")
    main = _main(_get(client, "/matching?lang=hi"))
    assert _english(main) == []
    assert main.count("सहेजी हुई कुंडली चुनें") == 2 and main.count("सहेजी हुई कुंडली &middot;") == 2


def test_the_hindi_page_promises_no_nadi_points_that_the_scoring_does_not_give(client):
    """The English list still names two Nadi "cancellations". matching.py applies neither to the score (#170)."""
    same = matching._nadi("Ashwini", "Ashwini")
    d = matching._nadi_dosha(SimpleNamespace(pada=1), SimpleNamespace(pada=2), "Ashwini", "Ashwini")
    assert same.awarded == 0.0 and d.present and d.alpa
    assert not matching._nadi_dosha(SimpleNamespace(pada=1), SimpleNamespace(pada=1), "Ashwini", "Bharani").mitigations
    line = next(li for li in _main(_get(client, "/matching?lang=hi")).split("<li>") if "नाड़ी (8 अंक)" in li)
    assert "अल्प मानती है" in line and "अंक इससे नहीं बदलते" in line


# --- the Kundli Matching result -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("bride", BRIDES)
def test_the_hindi_matching_result_has_no_english_left_in_it(client, stub_llm, bride):
    page = _match(client, stub_llm, bride, "hi")
    main = _main(page)
    assert _english(main) == [] and not re.search(r"[A-Za-z]{2,}", _head(page)), _head(page)
    for said in ("वर्ण", "ग्रह मैत्री", "नाड़ी", "36 में से", "ग्रह स्थिति:"):
        assert said in main, said


@pytest.mark.parametrize("bride", BRIDES[::3])
def test_the_hindi_result_prints_the_same_numbers(client, stub_llm, bride):
    """Scores, degrees and distances. Whole notes are compared one by one in the rule half below."""
    en, hi = (_main(_match(client, stub_llm, bride, lang)) for lang in ("en", "hi"))
    scores = [re.findall(r"\b\d+\.\d\b", " ".join(_said(m))) for m in (en, hi)]
    assert scores[0] == scores[1] and len(scores[0]) >= 10
    degrees = [re.findall(r"\d+°", " ".join(_said(m))) for m in (en, hi)]
    assert degrees[0] == degrees[1] and len(degrees[0]) >= 18


def test_the_english_result_keeps_its_words(client, stub_llm):
    main = _main(_match(client, stub_llm, BRIDES[4], "en"))
    for said in ("Graha Maitri", "ग्रह मैत्री", "Mangal Dosh compatibility", "Su&nbsp;", "Koota-by-Koota breakdown"):
        assert said in main, said


def test_a_hindi_reading_shows_no_marks_and_links_the_article_in_hindi(client, stub_llm):
    reading = ("## **कुल मेल**\n" + "यह रिश्ता **धैर्य** से बढ़ता है। " * 40
               + "\nLearn more about Mangal Dosha → /learn/manglik-dosh/")
    main = _main(_match(client, stub_llm, "1990-01-03", "hi", reading))
    assert "**" not in main and "Learn more" not in main and ">कुल मेल</h2>" in main
    assert re.search(r'विस्तार से पढ़ें: <a href="/learn/manglik-dosh/"[^>]*>हमारा लेख \(अंग्रेज़ी में\)</a>', main)
    plain = _main(_match(client, stub_llm, "1990-01-05", "hi", "यह रिश्ता धैर्य से बढ़ता है। " * 40))
    assert ">मिलान का फल</h2>" in plain and ">Reading</h2>" not in plain


def test_the_terms_the_model_leaves_in_english_are_shown_in_hindi(client, stub_llm):
    """The line is the one the live page showed on 2026-12-27. The names typed and the article's address stay as they are."""
    reading = ("## वैवाहिक आधार\n" + "Tara और Guna का रिश्ता धैर्य से बढ़ता है। " * 30
               + "यहाँ पर Bhakoot dosha का ध्यान रखें। Nadi dosha है। Manglik के कारण कोई समस्या नहीं है।"
               + "\nLearn more about Mangal Dosha → /learn/manglik-dosh/")
    main = _main(_match(client, stub_llm, "1990-01-07", "hi", reading))
    for said in ("यहाँ पर भकूट दोष का ध्यान रखें। नाड़ी दोष है। मांगलिक के कारण", "Tara और Guna का रिश्ता", 'href="/learn/manglik-dosh/"',
                 "विस्तार से पढ़ें: <a"):
        assert said in main, said
    english = _main(_match(client, stub_llm, "1990-01-07", "en", "## Foundation\n" + "Bhakoot dosha is present here. " * 30))
    assert "Bhakoot dosha is present here." in english and "भकूट दोष is" not in english


def test_a_place_that_is_not_found_is_said_in_hindi(client, monkeypatch):
    from astro_ai.routes import matching as route

    def stub(d, t, place):
        raise chart.ChartError(f"Couldn't find the place {place!r}.", kind="place", place=place)

    monkeypatch.setattr(route, "compute_chart", stub)
    data = {f"{side}_{field}": value for side in "gb" for field, value in
            (("birth_date", "1990-01-01"), ("birth_time", "10:00"), ("birth_place", "Nowhereland"))}
    hi, en = (client.post(f"/matching?lang={lang}", data=data) for lang in ("hi", "en"))
    assert hi.status_code == en.status_code == 400
    assert "नाम की जगह नहीं मिली।" in hi.text and "कुंडली की गणना नहीं हो सकी</h1>" in hi.text
    assert "Couldn&#39;t compute the charts</h1>" in en.text and "Couldn&#39;t find the place" in en.text


# --- the notes ----------------------------------------------------------------------------------------------------------


def _every_note() -> set[str]:
    """Every note matching.py can write: all sign pairs, all nakshatra pairs, all four statuses at all three severities."""
    m, notes = matching, set()

    def koota(name, awarded, top=8):
        return m.KootaScore(name=name, sanskrit="", max_points=top, awarded=awarded, note="")

    for g, b in itertools.product(range(12), repeat=2):
        notes |= {m._varna(g, b).note, m._graha_maitri(g, b).note, m._bhakoot(g, b).note}
        notes |= {m._vashya(g, b, x, y).note for x, y in itertools.product((1.0, 20.0), repeat=2)}
        for v, t, n in itertools.product((0, 1), (0, 1.5), (0, 8)):
            d = m._bhakoot_dosha(g, b, (koota("Vashya", v), koota("Tara", t), koota("Nadi", n)))
            notes |= {d.note, d.name, *d.pariharas, *d.unevaluated}
    for g, b in itertools.product(chart.NAKSHATRAS, repeat=2):
        notes |= {m._tara(g, b).note, m._yoni(g, b).note, m._gana(g, b).note, m._nadi(g, b).note}
        for p, q in itertools.product(range(1, 5), repeat=2) if g == b else [(1, 1)]:
            d = m._nadi_dosha(SimpleNamespace(pada=p), SimpleNamespace(pada=q), g, b)
            notes |= {d.note, d.nadi, *d.mitigations, *d.unevaluated}
    people = [SimpleNamespace(effective_status=s, severity=v)
              for s in ("none", "cancelled", "mitigated", "present") for v in ("low", "moderate", "high")]
    notes |= {m.mangal_dosh_verdict(g, b).note for g, b in itertools.product(people, repeat=2)}
    return notes - {""}


def test_every_matching_note_has_a_hindi_form_with_the_same_numbers():
    notes = _every_note()
    assert len(notes) > 400
    for note in notes:
        hindi = matching_hi.match_text(note, "hi")
        assert not re.search(r"[A-Za-z]", hindi), (note, hindi)
        assert sorted(re.findall(r"\d+", hindi)) == sorted(re.findall(r"\d+", note)), (note, hindi)
        assert matching_hi.match_text(note, "en") == note


def test_a_hindi_note_keeps_what_the_page_says_about_its_own_rules():
    """Where the English says a rule is Bhagya's own, or that something is not applied or not evaluated, so does the Hindi."""
    kept = {"Bhagya's own": "अपनी", "not a classical grade": "शास्त्रीय श्रेणी नहीं", "we do not apply": "लागू नहीं करते",
            "We do not apply": "लागू नहीं करते", "not evaluated": "जाँची नहीं गई", "reduced, not removed": "हटा नहीं",
            "does not change this score": "इस अंक को नहीं बदल", "does not add points": "कुछ नहीं जोड़ता"}
    seen = set()
    for note in _every_note():
        for en, hi in kept.items():
            if en in note:
                seen.add(en)
                assert hi in matching_hi.match_text(note, "hi"), (en, note)
    assert seen == set(kept)


def test_a_reading_keeps_every_word_that_is_not_a_term():
    show = matching_hi.reading_text
    assert show("Nadia, Koota-like, /learn/kundali-matching-ashtakoot/ और /learn/manglik-dosh/", "hi") == (
        "Nadia, Koota-like, /learn/kundali-matching-ashtakoot/ और /learn/manglik-dosh/")
    assert show("Bhakoot Dosh, sade sati, Mangal Dosha, Kundli, Manglikता", "hi") == "भकूट दोष, साढ़े साती, मंगल दोष, कुंडली, मांगलिकता"
    assert show("Bhakoot dosha", "en") == "Bhakoot dosha"


def test_a_note_with_one_unknown_sentence_stays_whole_in_english():
    known = "Neither partner is Manglik. No Mangal Dosh concerns indicated."
    assert not re.search(r"[A-Za-z]", matching_hi.match_text(known, "hi"))
    assert matching_hi.match_text(known + " A new rule applies.", "hi") == known + " A new rule applies."


# --- the two wrong English lines ----------------------------------------------------------------------------------------


def test_the_english_kundli_example_has_the_sun_where_it_says(client):
    """It said 15 April, when the Sun is already in sidereal Aries. On 5 April it is in Pisces every year."""
    page = _get(client, "/kundli?lang=en")
    day = int(re.search(r'born on (\d+) April with a "Western Aries Sun" typically has their sidereal Sun in <strong>Pisces', page).group(1))
    for year in range(1930, 2027, 8):
        ch = chart.compute_chart(f"{year}-04-{day:02d}", "12:00", "New Delhi")
        assert next(p for p in ch.planets if p.name == "Sun").rashi.startswith("Pisces"), year


def test_the_english_sign_in_box_promises_only_the_charts_an_account_holds(client, monkeypatch):
    from astro_ai.routes.deps import templates

    monkeypatch.setitem(templates.env.globals, "google_client_id", "test-client")
    page = _get(client, "/?lang=en")
    assert f"Save up to {MAX_CHARTS} charts (family, friends, clients)." in page and "unlimited charts" not in page
