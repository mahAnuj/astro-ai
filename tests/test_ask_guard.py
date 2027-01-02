"""ask_guard (#2466): what /ask may not print is taken out by code. Text only; no app, chart or model."""
from __future__ import annotations

from astro_ai import ask_guard as G
from astro_ai import llm

PAD = " The chart suggests a steady stretch for learning and patience over the coming years, so keep your routine."


def test_a_planet_name_goes_and_the_plain_sentence_stays():
    out = G.without_planet_names("Jupiter looks kind to you now. Work is steady this year." + PAD, "How is my work?")
    assert "Jupiter" not in out and "Work is steady" in out


def test_a_devanagari_planet_and_sign_go():
    a = "शनि की वजह से देरी है। आपका काम इस साल स्थिर रहेगा और धैर्य रखना अच्छा रहेगा, आगे चलकर सुधार दिखेगा, और परिवार का साथ भी आपको आने वाले वर्षों में मज़बूत बनाए रखेगा, इसलिए नियमित रहिए। मेष राशि अच्छी है।"
    out = G.without_planet_names(a, "मेरा काम कैसा है")
    assert "शनि" not in out and "मेष" not in out and "स्थिर" in out


def test_a_planet_the_question_names_is_spared():
    a = "Saturn's stretch is not running for you. Your chart shows no Sade Sati now." + PAD
    assert G.without_planet_names(a, "Am I in Sade Sati?") == a
    b = "Jupiter is kind to you now. Work is steady this year." + PAD
    assert G.without_planet_names(b, "Is Jupiter good for me?") == b


def test_planet_names_are_kept_when_too_little_would_remain():
    a = "Saturn rules this. Jupiter helps."
    assert G.without_planet_names(a, "?") == a


def test_exact_dates_go_but_years_months_and_ages_stay():
    a = ("It may happen on 12 March 2027. Also 2027-03-12 or March 12. The years 2027 to 2029 look supportive, "
         "and ages 28 to 31 tend to favour it, especially around March 2028." + PAD)
    out = G.without_exact_dates(a)
    assert "12 March" not in out and "2027-03-12" not in out and "March 12" not in out
    assert "2027 to 2029" in out and "28 to 31" in out and "March 2028" in out


def test_a_definite_period_promise_goes():
    a = "This Mahadasha will bring a job abroad. Work feels steady for now." + PAD
    out = G.without_dasha_effect_claims(a)
    assert "will bring" not in out and "Work feels steady" in out


def test_a_hedged_period_sentence_stays():
    a = "This period supports marriage, though the chart does not promise it." + PAD
    assert G.without_dasha_effect_claims(a) == a


def test_language_mismatch_is_seen_by_script_and_the_answer_is_not_touched(caplog):
    q, a = "मेरी शादी कब होगी", "Your marriage looks supported in the coming years."
    assert G.answer_language_differs(q, a)
    assert not G.answer_language_differs("When will I marry?", a)
    with caplog.at_level("WARNING"):
        G.warn_if_language_differs(q, a)
    assert "answer_language" in caplog.text and "marriage" not in caplog.text


def test_the_ask_route_guard_applies_all_three():
    a = ("Saturn is heavy now. Your Antardasha will definitely bring a job. It lands on 5 May 2027. "
         "Work feels steady and the coming years look supportive for slow, careful progress." + PAD)
    out = llm._guard_ask_answer(a, "Will I get a job?", None)
    assert "Saturn" not in out and "definitely" not in out and "5 May" not in out and "Work feels steady" in out
