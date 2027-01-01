"""A daily reading is in the reader's language, all of it (owner, 2027-01-01: "Only fix the Hindi").

The defect: /rashifal/aries on 2027-01-01 was English down to its eight lines and Hindi from there,
and Scorpio opened in Hindi. On 2026-12-18 it was 10 of the 12 English readings. Both days were the
backup writer's, whose English instructions also listed the eight Hindi line labels, and nothing on
the path could tell a reading in two languages from a good one.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from astro_ai import chart, llm                                  # noqa: E402
from astro_ai.providers import AllProvidersExhausted             # noqa: E402
from astro_ai.rashifal_quality import wrong_language             # noqa: E402
from astro_ai.routes.deps import RASHIFAL_PROMPT_PATH            # noqa: E402

EN = "A steady day for measured work. " * 12
HI = "आज का दिन शुभ है। " * 20
#: The shape served on 2027-01-01: English paragraphs, Hindi lines.
MIXED = EN + "\n\nकाम: आज गति धीमी रहेगी।\nपैसा: सावधानी बरतें।"
NAMES = ["Aries / Mesha", "Taurus / Vrishabha", "Gemini / Mithuna", "Cancer / Karka", "Leo / Simha",
         "Virgo / Kanya", "Libra / Tula", "Scorpio / Vrishchika", "Sagittarius / Dhanu",
         "Capricorn / Makara", "Aquarius / Kumbha", "Pisces / Meena"]
DEVANAGARI = re.compile(r"[\u0900-\u097F]")


def _day(bodies: dict[int, str], rest: str) -> str:
    return "\n\n".join(f"## {n}\n{bodies.get(i, rest)}" for i, n in enumerate(NAMES))


@pytest.fixture
def bucket(monkeypatch, today_iso):
    """Put a day's text where the nightly job puts it."""
    from astro_ai import storage
    from astro_ai.rashifal_derive import combined_keys

    blobs: dict[str, str] = {}
    monkeypatch.setattr(storage, "get", lambda key: blobs.get(key))
    monkeypatch.setattr(storage, "put", lambda key, value, **_k: blobs.__setitem__(key, value) or True)
    return lambda text, lang="en": blobs.__setitem__(combined_keys(lang, today_iso)[1], text)


@pytest.fixture
def transit():
    return chart.compute_transit_snapshot(chart.compute_chart("2000-01-01", "12:00", chart.RASHIFAL_REFERENCE_PLACE))


@pytest.fixture
def admin_headers():
    from astro_ai.main import app
    from astro_ai.routes.deps import require_admin

    app.dependency_overrides[require_admin] = lambda: None
    yield {}
    app.dependency_overrides.pop(require_admin, None)


# --- the check ----------------------------------------------------------------

@pytest.mark.parametrize("body,lang,found", [
    (EN, "en", ""),
    (HI, "hi", ""),
    (MIXED, "en", "काम आज गति"),
    ("काम: Finish old tasks.", "en", "काम"),                       # a Hindi label on an English line (Taurus, Dec 18)
    (HI + "साथी के लिए छोटे gestures अच्छे रहेंगे।", "hi", "gestures"),
    (EN, "hi", "steady day for"),
    ("## Aries / Mesha\n" + HI, "hi", ""),                         # the heading is the same in both languages
    (HI + "UPI से भुगतान में जल्दी न करें।", "hi", ""),
    ("", "en", ""),
    (MIXED, "", ""),
])
def test_wrong_language_names_the_first_words_that_do_not_belong(body, lang, found):
    assert wrong_language(body, lang) == found


# --- the cause: Hindi inside the English instructions -------------------------

def test_the_english_instructions_hold_no_hindi_and_the_hindi_ones_keep_their_labels():
    raw = RASHIFAL_PROMPT_PATH.read_text(encoding="utf-8")
    en, hi = (llm._system_prompt(RASHIFAL_PROMPT_PATH, lang) for lang in ("en", "hi"))

    assert DEVANAGARI.search(raw), "the prompt lists no Hindi labels any more: this test proves nothing"
    assert not DEVANAGARI.search(en) and "In Hindi" not in en
    assert "Single and looking to marry. After each label write" in en, "the rule around the labels must survive whole"
    assert hi.startswith(raw)


def test_the_english_messages_hold_no_hindi(stub_llm, monkeypatch, transit, today_iso):
    sent: list[str] = []
    monkeypatch.setattr(llm.providers, "chat",
                        lambda messages, **_k: sent.extend(m["content"] for m in messages) or "## X\n" + EN)
    llm.generate_rashifal(transit, today_iso, RASHIFAL_PROMPT_PATH, lang="en")
    assert len(sent) == 24
    assert not [s for s in sent if DEVANAGARI.search(s)]


# --- the writer ---------------------------------------------------------------

@pytest.mark.parametrize("lang,bad,good,word", [("en", MIXED, EN, "English"), ("hi", EN, HI, "Hindi")])
def test_a_reading_in_two_languages_is_asked_for_once_more(monkeypatch, transit, today_iso, lang, bad, good, word):
    asked: list[str] = []
    monkeypatch.setattr(llm.providers, "chat", lambda messages, **_k: (
        asked.append(messages[1]["content"]) or f"## Aries / Mesha\n{bad if len(asked) == 1 else good}"))

    got = llm.generate_rashifal_for_rashi(0, transit, today_iso, RASHIFAL_PROMPT_PATH, lang=lang)

    assert len(asked) == 2 and not wrong_language(got, lang)
    reminder = f"Write every word in {word}"
    assert reminder not in asked[0], "a normal day pays nothing for the reminder"
    assert reminder in asked[1]


def test_a_reading_wrong_twice_is_refused(stub_llm, transit, today_iso):
    calls = stub_llm(f"## Aries / Mesha\n{MIXED}")
    with pytest.raises(llm.WrongLanguage):
        llm.generate_rashifal_for_rashi(0, transit, today_iso, RASHIFAL_PROMPT_PATH)
    assert calls["n"] == 2


def test_one_refused_sign_leaves_the_other_eleven_their_day(monkeypatch, transit, today_iso):
    def chat(messages, **_k):
        name = re.search(r"- Name: (.+)", messages[1]["content"]).group(1)
        return f"## {name}\n{MIXED if name.startswith('Scorpio') else EN}"

    monkeypatch.setattr(llm.providers, "chat", chat)
    text = llm.generate_rashifal(transit, today_iso, RASHIFAL_PROMPT_PATH, lang="en")

    assert [t for t, _ in llm.parse_sectioned_reading(text)] == [n for n in NAMES if not n.startswith("Scorpio")]
    assert not wrong_language(text, "en")


def test_a_day_with_no_clean_sign_is_an_error_and_never_an_empty_reading(stub_llm, transit, today_iso):
    stub_llm(f"## Aries / Mesha\n{MIXED}")
    with pytest.raises(llm.WrongLanguage):
        llm.generate_rashifal(transit, today_iso, RASHIFAL_PROMPT_PATH, lang="en")


# --- a mixed reading already in the bucket is not shown -----------------------

def test_the_sign_page_writes_a_stored_mixed_reading_afresh(client, stub_llm, bucket):
    bucket(_day({0: MIXED}, EN))
    calls = stub_llm(f"## Aries / Mesha\nFRESHLYWRITTEN {EN}")

    page = client.get("/rashifal/aries")

    assert page.status_code == 200 and "FRESHLYWRITTEN" in page.text and "गति धीमी" not in page.text
    assert client.get("/rashifal/taurus").status_code == 200
    assert calls["n"] == 1, "only the mixed sign is written again"


def test_the_hub_leaves_a_stored_mixed_reading_out(client, stub_llm, bucket):
    def no_call(_n):
        raise AllProvidersExhausted("the hub never calls the writer")
    stub_llm(no_call)
    bucket(_day({7: MIXED}, EN))

    page = client.get("/rashifal").text

    assert "गति धीमी" not in page
    assert page.count('<article id="') == 11 and '<article id="scorpio"' not in page


def test_a_mixed_reading_in_this_instances_own_cache_is_written_afresh(client, stub_llm, today_iso):
    from astro_ai import daily_cache

    daily_cache.put("rashifal_single", "aries-en", {"body": MIXED}, today_iso)
    stub_llm(f"## Aries / Mesha\nFRESHLYWRITTEN {EN}")
    assert "FRESHLYWRITTEN" in client.get("/rashifal/aries").text


def test_a_sign_refused_twice_is_not_tried_again_on_every_view(client, stub_llm):
    calls = stub_llm(f"## Aries / Mesha\n{MIXED}")
    first, second = client.get("/rashifal/aries"), client.get("/rashifal/aries")

    assert first.status_code == 502 and second.status_code == 503
    assert "गति धीमी" not in first.text + second.text
    assert calls["n"] == 2, "the second view must wait out the cooldown, not spend two more calls"


# --- the nightly job ----------------------------------------------------------

def test_the_nightly_job_refuses_a_reading_in_two_languages():
    import publish_rashifal as pr

    def complaints(body, lang):
        return [f for f in pr.validate(_day({0: body}, EN if lang == "en" else HI), lang=lang) if "language" in f]

    assert complaints(MIXED, "en") == ["Aries: not all in the page's language (en): 'काम आज गति'"]
    assert complaints(EN, "en") == []
    assert len(complaints(EN, "hi")) == 1 and complaints(HI, "hi") == []


def test_the_nightly_job_tells_the_check_which_language_it_is_publishing(tmp_path, monkeypatch, capsys):
    import publish_rashifal as pr

    text = tmp_path / "day.txt"
    text.write_text(_day({0: MIXED}, EN), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["publish_rashifal.py", "--lang", "en", "--file", str(text), "--dry-run"])
    assert pr.main() == 1
    assert "Aries: not all in the page's language (en)" in capsys.readouterr().out


def test_the_warm_job_counts_a_mixed_reading_as_missing(client, stub_llm, bucket, monkeypatch, admin_headers):
    from astro_ai.routes import subscribe

    alerts: list[str] = []
    monkeypatch.setattr(subscribe, "_fire_error_alert", lambda _r, err, _where: alerts.append(str(err)))
    bucket(_day({0: MIXED}, EN))
    got = client.post("/admin/warm-rashifal?lang=en", headers=admin_headers).json()
    assert got["single_pages"] == 11 and not got["ok"]
    assert alerts == ["warm en: only 11/12 single pages derivable"]
