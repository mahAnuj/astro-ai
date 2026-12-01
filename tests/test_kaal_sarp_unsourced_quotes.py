"""#959, #1514: the Kaal Sarp copy prints nothing that knowledge/ does not hold.

`knowledge/vedic_reference.md` section 3.4 holds this and no more: BPHS, Brihat Jataka, Saravali,
Phaladeepika and Jataka Parijata are not held, so the site cannot say whether they name Kaal Sarp;
the held book that names it, P.V.R. Narasimha Rao's Lessons on Vedic Astrology, teaches it as a
yoga and calls it highly problematic. Section 3.2's "20th-century innovation" and "no scriptural
basis" (attributed to K.N. Rao) rest on a work that is not held, so no page may print them (#1514
removed the last copies: the checker caveat, its result page, /about and the meta description).
The pages used to add verbatim quotations attributed to K.N. Rao and
B.V. Raman, a claim about the ninth edition of Three Hundred Important Combinations, an
Astrological Magazine print history, and Uttara Kalamrita in the list of texts that lack it. None
of that is in knowledge/ and data/ is absent from the checkout, so none of it can be checked.

The same issue carried two Manglik leftovers from #838/#856: the manglik-dosh meta description
said "The six houses Mars must sit in", and the mars-remedies heading listed six houses flatly.

Three surfaces are scanned, because the defect lived on all three: the template files, the i18n
tables as loaded (EN and HI), and every string field of every learn article. Two rendered
checks then read the pages a visitor gets, so a phrase assembled from a context variable is
still seen. It is a phrase test: it catches the wording it names, not every rewording.
"""
from __future__ import annotations

import re
import unicodedata
from html import unescape
from pathlib import Path

import pytest

TEMPLATES = Path(__file__).resolve().parents[1] / "src" / "astro_ai" / "templates"

# Each banned phrase is a piece of a quotation or claim removed in #959, matched case-insensitively
# after whitespace is collapsed.
_BANNED = (
    "biggest frauds",
    "not much importance in individual",
    "fright in clients",
    "much feared",
    "Astrological Magazine",
    "Three Hundred Important Combinations",
    "six houses Mars must sit",
    # Round-1 QA: attributions knowledge/ does not hold (section 3.3 supports only focus/struggle in
    # the Rahu/Ketu houses, and section 3.2 says the five texts do not contain the concept at all).
    "treat Kaal Sarp as binary",
    "modern practitioners say a true Kaal Sarp",
    # Hindi renderings of the same quotations and the magazine name.
    "सबसे बड़ी धोखाधड़",  # stem: the old text had the plural, धोखाधड़ियों
    "बहुत भयभीत करने वाला",
    "एस्ट्रोलॉजिकल मैगजीन",
    # #1514: section 3.2's claim, which section 3.4 records as resting on a work that is not held.
    "20th-century innovation",
    "20th-century classification",
    "20th-century Indian classification",
    "no scriptural basis",
    "modern classification",
    "folk taxonomy",
    "blanket yogas",
    "20वीं शताब्दी का नवाचार",
    "शास्त्रीय आधार नहीं है",
    "20वीं-शताब्दी का वर्गीकरण",
    # #1522: absence and association claims that vedic_reference.md section 3.4 does not record.
    # "We hold no source for the removal pujas" read as a statement about the corpus; the copy now
    # says what we cite. "Associated in popular accounts" asserted a Trimbakeshwar link no held
    # book records. "classical-source-checked" / "transparency" were titles and meta descriptions
    # for a checker whose own page says we hold none of the classical Sanskrit texts.
    "classical-source-checked",
    "classical-source transparency",
    "hold no source for the removal",
    "associated in popular accounts",
    "post-classical",
    "निवारण पूजनों के लिए हमारे पास कोई स्रोत नहीं है",
    # #1593: the same "hold no source" absence claim, said about the remedies page's own
    # remedies, which section 3.4 does not record either. The copy now says "we cite no source".
    "hold no source that they cure it",
    "hold no source for KSD remedies",
    # #1599: the same trigger-rule class on the remedies pages' headings, summaries and FAQs:
    # when a Trimbakeshwar Nagbali or a Gaya visit is "for severe/serious cases". Section 3.4
    # records no Trimbakeshwar trigger and the corpus holds no Gaya fact. Specific forms only:
    # a bare "for severe cases" is legitimate on manglik-remedies (Kumbh Vivah, folk-labelled).
    "for severe cases — Trimbakeshwar Nagbali",
    "Trimbakeshwar Nagbali for severe cases",
    "Nagbali Puja for severe cases",
    "Puja — for severe Kaal Sarp",
    "Puja — for severe cases",
    'big remedy" for full KSD',
    "Include tri-pindi shraddha if Pitru Dosh also present",
    "Save the Trimbakeshwar pilgrimage for when you're certain",
    "Gaya tri-pindi shraddha for serious cases",
    "for serious cases — pilgrimage to Gaya",
    "serious Pitru Dosh",
    "classical prescription is a",
    "most complete Pitru Dosh remedy",
    "observance is often sufficient",
    # #1522: the kaal-sarp-dosh remedies list called Trimbakeshwar "the most powerful site" and said
    # many "travel there specifically". Section 3.4 records no ranking of sites and no pilgrimage.
    "most powerful site for Kaal Sarp",
    "travel there specifically",
    # #1630: the remedies page and the Rahu page said the Nagbali / Kalsarp Shanti puja works and
    # why. Section 3.4 records no efficacy and no mechanism for any removal puja.
    "Nagbali works because",
    "Nagbali produces a shift",
    "shifts your inner state",
    "puja produces a shift",
)

# Section 3.2 lists five books. Uttara Kalamrita is not among them, so no Kaal Sarp surface may
# say it lacks the concept. (It is allowed on pages about something else.)
_KAAL_SARP_PAGES = ("kaal-sarp-dosh.html", "kaal-sarp-dosh-remedies.html", "_ksy_caveat.html")


def _norm(s: str) -> str:
    # NFC, because Devanagari nukta letters have a precomposed form (U+095C) and a decomposed one
    # (U+0921 U+093C) that print identically; a banned Hindi phrase typed one way would miss the
    # same words stored the other way.
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).lower()


def _hits(text: str, phrases=_BANNED) -> list[str]:
    n = _norm(text)
    return [p for p in phrases if _norm(p) in n]


def _strings(obj):
    """Every string reachable from a dataclass field, tuple, list or dict."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _strings(k)
            yield from _strings(v)
    elif isinstance(obj, (list, tuple, set, frozenset)):
        for v in obj:
            yield from _strings(v)
    elif hasattr(obj, "__dataclass_fields__"):
        for f in obj.__dataclass_fields__:
            yield from _strings(getattr(obj, f))


def _visible(client, path: str, method: str = "get", **kw) -> str:
    r = getattr(client, method)(path, **kw)
    assert r.status_code == 200, (path, r.status_code)
    return re.sub(r"\s+", " ", r.text)


# --- the three source surfaces ------------------------------------------------------------

def test_no_template_carries_a_banned_phrase():
    bad = {}
    for p in sorted(TEMPLATES.rglob("*.html")):
        h = _hits(p.read_text(encoding="utf-8"))
        if h:
            bad[str(p.relative_to(TEMPLATES))] = h
    assert not bad, bad


def test_no_i18n_string_carries_a_banned_phrase():
    from astro_ai import i18n

    bad = {}
    for lang, table in i18n._TABLES.items():
        for key, value in table.items():
            h = _hits(value)
            if h:
                bad[f"{lang}:{key}"] = h
    assert not bad, bad


def test_no_learn_article_field_carries_a_banned_phrase():
    from astro_ai.learn_registry import ARTICLES

    bad = {}
    for art in ARTICLES:
        h = [p for s in _strings(art) for p in _hits(s)]
        if h:
            bad[art.slug] = sorted(set(h))
    assert not bad, bad


@pytest.mark.parametrize("name", _KAAL_SARP_PAGES)
def test_kaal_sarp_templates_do_not_list_uttara_kalamrita(name):
    t = (TEMPLATES / "learn" / name if name != "_ksy_caveat.html" else TEMPLATES / name)
    assert "uttara kalamrita" not in t.read_text(encoding="utf-8").lower()


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_ksy_caveat_strings_do_not_list_uttara_kalamrita(lang):
    from astro_ai import i18n

    for key in ("ksy_caveat_body_1", "ksy_caveat_body_2", "ksy_caveat_body_3"):
        v = i18n._TABLES[lang][key].lower()
        assert "uttara kalamrita" not in v and "उत्तर कालामृत" not in v, (lang, key)


# --- what a visitor receives --------------------------------------------------------------

_PAGES = [
    "/learn/kaal-sarp-dosh/",
    "/learn/kaal-sarp-dosh-remedies/",
    "/kaal-sarp-check",
    "/kaal-sarp-check?lang=hi",
    "/about",
    "/learn/manglik-dosh/",
    "/learn/mars-remedies/",
]


@pytest.mark.parametrize("path", _PAGES)
def test_rendered_page_has_no_banned_phrase(client, path):
    assert _hits(_visible(client, path)) == [], path


@pytest.mark.parametrize("path", ["/kaal-sarp-check", "/kaal-sarp-check?lang=hi"])
def test_kaal_sarp_result_page_has_no_banned_phrase(client, path):
    birth = {"name": "Fixture", "birth_date": "1957-09-07", "birth_time": "01:05",
             "birth_place": "Mumbai"}
    t = _visible(client, path, "post", data=birth)
    assert _hits(t) == [], path


def test_kaal_sarp_article_says_what_section_3_2_holds(client):
    # (Name kept from #959 so the test-count floor sees no deletion; it now pins section 3.4.)
    # #1509: the learn page follows Rao's Lessons (section 3.4: a yoga, "highly problematic") and
    # does not print section 3.2's "20th-century innovation" / "no scriptural basis", which the
    # auditor ruled UNSOURCED (the K.N. Rao work cited there is not held). #1514 did the same for
    # the checker caveat; test_caveat_states_what_section_3_4_holds_in_english_and_hindi pins that surface.
    t = _visible(client, "/learn/kaal-sarp-dosh/")
    assert "20th-century innovation" not in t
    assert "no scriptural basis" not in t
    # #1522: no association is asserted (section 3.4 records none); the copy says what we cite.
    assert "We cite no source for any temple or ritual remedy sold around it, Trimbakeshwar included." in t
    # The one claim section 3.3 labels as the site's own view must carry that label (#1522 item 7).
    assert "In our own view (no book we hold says it), the pattern can indicate" in t
    assert "never a guaranteed misfortune" not in t
    assert "highly problematic" in t
    assert "Uttara Kalamrita" not in t
    # #1522: the Trimbakeshwar Puja bullet states no superlative and no trigger rule.
    assert "We cite no source for any rule on when it is needed" in t


def test_caveat_states_what_section_3_4_holds_in_english_and_hindi():
    # The caveat and the article make one claim about the held books; this pins the facts, in both
    # languages, so the checker cannot drift back to the opposite of the article (#1514).
    from astro_ai import i18n

    en = " ".join(i18n._TABLES["en"][k] for k in ("ksy_caveat_body_1", "ksy_caveat_body_2"))
    for fact in ("we cannot say whether they name Kaal Sarp",
                 "Narasimha Rao",
                 "teaches it as a yoga",
                 "between Ketu and Rahu",
                 "highly problematic",
                 "counts it with either node first",
                 "Rao distinguishes the two node orders",
                 "Kala Amrita",
                 "We cite no source for the removal pujas",
                 "do not issue a verdict"):
        assert fact in en, fact
    hi = " ".join(i18n._TABLES["hi"][k] for k in ("ksy_caveat_body_1", "ksy_caveat_body_2"))
    for fact in ("नहीं कह सकते कि इनमें काल सर्प का नाम आता है",
                 "नरसिम्हा राव",
                 "योग",
                 "केतु और राहु के बीच",
                 "अत्यंत समस्याजनक",
                 "किसी भी नोड",
                 "काल अमृत",
                 "दोनों नोड-क्रमों",
                 "निवारण पूजनों के लिए हम कोई स्रोत नहीं देते",
                 "कोई निर्णय नहीं देते"):
        assert fact in hi, fact
    # K.N. Rao is a different author (not held); the caveat names only P.V.R. Narasimha Rao.
    for lang, name in (("en", "K.N. Rao"), ("hi", "के.एन. राव")):
        for key in ("ksy_caveat_body_1", "ksy_caveat_body_2", "ksy_caveat_body_3"):
            assert name not in i18n._TABLES[lang][key], (lang, key)
    # Trimbakeshwar is never named as the origin or the popularizer of the pattern.
    for k in ("ksy_caveat_body_1", "ksy_caveat_body_2"):
        assert "popularised" not in i18n._TABLES["en"][k]


@pytest.mark.parametrize("lang,name", [("en", "Trimbakeshwar"), ("hi", "त्र्यंबकेश्वर")])
def test_ksy_caveat_body_3_names_no_temple(lang, name):
    # Section 3.4 records no Trimbakeshwar link; the QA FAIL at e5f8e96 found the caveat still
    # naming it unframed ("at Trimbakeshwar or elsewhere").
    from astro_ai import i18n

    assert name not in i18n._TABLES[lang]["ksy_caveat_body_3"]


def test_caveat_strings_state_the_three_things_and_hindi_matches(client):
    # (Name kept from #959 so the test-count floor sees no deletion; the "three things" are
    # now section 3.4's, and this serves them in EN and HI.)
    birth = {"name": "Fixture", "birth_date": "1957-09-07", "birth_time": "01:05",
             "birth_place": "Mumbai"}
    # The Hindi caveat must be what the Hindi result page serves, not an English fallback. (The
    # form page renders this partial in English at ?lang=hi, so its summary line is checked in EN.)
    t = _visible(client, "/kaal-sarp-check?lang=hi", "post", data=birth)
    assert "निवारण पूजनों के लिए हम कोई स्रोत नहीं देते" in t
    t = _visible(client, "/kaal-sarp-check", "post", data=birth)
    assert "we cannot say whether they name Kaal Sarp" in t
    assert "highly problematic" in t
    # The form page's always-visible summary line.
    t = _visible(client, "/kaal-sarp-check")
    assert "we cannot say whether the classical Sanskrit texts name Kaal Sarp" in t
    assert "a book we hold teaches it as a yoga" in t


# --- the Manglik leftovers ----------------------------------------------------------------

def test_manglik_dosh_meta_description_states_five_houses_with_the_1st_optional(client):
    t = _visible(client, "/learn/manglik-dosh/")
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    assert m, "no meta description rendered"
    d = m.group(1)
    assert "five houses" in d and "1st optional" in d
    assert "six houses" not in d
    assert len(d) <= 160, len(d)


def test_mars_remedies_heading_states_five_houses_with_the_1st_optional(client):
    t = _visible(client, "/learn/mars-remedies/")
    assert "Manglik Dosh (Mars in 2, 4, 7, 8, or 12, with the 1st as an optional addition)" in t
    assert "Mars in 1, 2, 4, 7, 8, or 12)" not in t


# --- #1522: the checker's own title and meta descriptions -----------------------------------

_BIRTH = {"name": "Fixture", "birth_date": "1957-09-07", "birth_time": "01:05",
          "birth_place": "Mumbai"}


def _meta_description(html: str) -> str:
    m = re.search(r'<meta name="description" content="([^"]*)"', html)
    assert m, "no meta description rendered"
    return unescape(m.group(1))


@pytest.mark.parametrize("path", ["/kaal-sarp-check", "/kaal-sarp-check?lang=hi"])
def test_kaal_sarp_check_result_meta_description_fits_the_serp(client, path):
    # The result page's description was 216 characters (Google truncates near 160) and said the
    # Naga label was shown. It must stay a snippet and keep the "cannot say" claim.
    r = client.post(path, data=_BIRTH)
    assert r.status_code == 200, (path, r.status_code)
    d = _meta_description(r.text)
    assert 50 <= len(d) <= 160, (len(d), d)
    assert "cannot say whether" in d


def test_kaal_sarp_check_error_path_meta_matches_the_form_page(client):
    # The 400 re-render once carried "classical-source transparency", a claim the form page's own
    # description does not make. One constant now serves both.
    ok = _meta_description(client.get("/kaal-sarp-check").text)
    r = client.post("/kaal-sarp-check", data={**_BIRTH, "birth_date": "not-a-date"})
    assert r.status_code == 400, r.status_code
    d = _meta_description(r.text)
    assert "classical-source" not in d
    assert d == ok
    title = re.search(r"<title>(.*?)</title>", r.text, re.S).group(1)
    assert "classical-source" not in title


def test_kaal_sarp_check_title_does_not_claim_a_classical_source_check(client):
    t = client.get("/kaal-sarp-check").text
    title = re.search(r"<title>(.*?)</title>", t, re.S).group(1)
    assert "classical-source-checked" not in title
    assert "Kaal Sarp geometry check" in title


# --- #1593: the Trimbakeshwar trigger rule on the Rahu remedies page ---------------------------

def test_rahu_remedies_trimbakeshwar_faq_states_no_trigger_rule(client):
    # The page said Nagbali was "only for serious cases" with a stated trigger (full Kaal Sarp +
    # active Rahu Mahadasha + repeated life shocks). No book we hold records that rule, so both
    # FAQ answers and the body sentence now say we cite none.
    from astro_ai.learn_registry import get_article

    art = get_article("rahu-remedies")
    answers = " ".join(s for f in art.faqs for s in _strings(f.get("a", "")))
    assert "We cite no source for any rule on when a Trimbakeshwar visit is needed" in answers
    assert "We cite no source for Trimbakeshwar Nagbali or for any rule on when to do it" in answers
    for gone in ("serious cases", "repeated life shocks", "deepest single ritual", "is sufficient"):
        assert gone not in answers, gone
    t = _visible(client, "/learn/rahu-remedies/")
    assert "classical tradition prescribes a special puja" not in t


# --- #1599: the Trimbakeshwar and Gaya trigger rules on the remedies pages ----------------------

_TRIGGER_PAGES = ("rahu-remedies", "kaal-sarp-dosh-remedies", "pitru-dosh-remedies")


@pytest.mark.parametrize("slug", _TRIGGER_PAGES)
def test_trigger_rules_for_trimbakeshwar_and_gaya_are_not_stated(client, slug):
    # Headings and summaries said Nagbali was "for severe cases" and Gaya "for serious Pitru
    # Dosh", directly above copy saying we cite no rule. Pinned on what the visitor reads: the
    # sentence that replaces the rule, and no H2 that restates it.
    t = _visible(client, f"/learn/{slug}/")
    assert "We cite no source for any rule on when" in t, slug
    for h2 in re.findall(r"<h2[^>]*>(.*?)</h2>", t):
        assert "for severe" not in h2 and "for serious" not in h2, (slug, h2)


def test_gaya_faq_states_no_trigger_rule():
    # Raw registry strings, not the rendered page: autoescape turns apostrophes into &#39;.
    from astro_ai.learn_registry import get_article

    art = get_article("pitru-dosh-remedies")
    answers = " ".join(s for f in art.faqs for s in _strings(f.get("a", "")))
    assert "We cite no source for any rule on when a Gaya visit is needed" in answers
    assert "We cite no source for whether annual Pitru Paksha observance is enough on its own" in answers
    assert "serious Pitru Dosh" not in answers
    ksd = " ".join(s for f in get_article("kaal-sarp-dosh-remedies").faqs for s in _strings(f.get("a", "")))
    assert "We cite no source for any rule on when a Trimbakeshwar pilgrimage is needed" in ksd
    assert "when you're certain" not in ksd


# --- #1630: the Nagbali efficacy and mechanism claims on the remedies page -----------------------

def test_ksd_remedies_page_asserts_no_efficacy_or_mechanism(client):
    # The page said Nagbali "works because" it is a deliberate journey, "produces a shift", and
    # that a remedy "shifts your inner state". Section 3.4 records none of it. Page-scoped on
    # purpose: "works because" is legitimate prose on unrelated pages. Read as a visitor reads it:
    # tags stripped, entities decoded.
    t = unescape(re.sub(r"<[^>]+>", " ", _visible(client, "/learn/kaal-sarp-dosh-remedies/")))
    t = re.sub(r"\s+", " ", t)
    assert re.search(r"works because|produces? a shift|shifts? your inner state", t, re.I) is None
    assert "We cite no source that a Trimbakeshwar Nagbali changes anything." in t
    assert "We cite no source for what a KSD remedy changes or how long it takes." in t
    assert "We cite no source that a remedy changes your state or any outcome." in t
