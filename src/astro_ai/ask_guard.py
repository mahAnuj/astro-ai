"""What /ask may not print, taken out by code (#2466; audit 2026-12-22..28: planet names 20 of 23 answers, period outcomes 13,
exact dates 6, a different language from the question's 4).

The prompt already asks for each of these and the model does it anyway, so a check runs on the answer. Each dropper returns its
input unchanged when nothing matches, or when what would be left is too short to read: this route has no second try. Rules:
`docs/decisions/2026-12-30-readings-match-the-chart.md`. The period-outcome rule rests on vedic_reference.md 5.4-5.5 (a period
"supports" a matter only when its lord relates to that house; marriage needs Venus, Jupiter or the 7th house; "Sun Mahadasha is
not a marriage period unless an Antardasha activates Venus or the 7th lord"). Code cannot know the house, so it drops the
DEFINITE claim and leaves the hedged one.
"""
from __future__ import annotations

import logging
import re
import unicodedata
from typing import Final

from . import reading_guard as _rg

_log = logging.getLogger(__name__)

#: Below this the reader is left with nothing; the answer is kept whole instead (as `llm._guard_ask_answer` does).
ENOUGH: Final = 100

# One group per planet, so a question that names Saturn spares Shani and Sade Sati. Unverified gap: Hindi "मंगल" and "गुरु" are
# also ordinary words (auspicious, teacher), so they are not listed and an answer naming Mars that way passes.
_PLANETS: Final = {
    "sun": r"\bsun\b|\bsurya\b|सूर्य",
    "moon": r"\bmoon\b|\bchandra\b|चंद्र|चन्द्र",
    "mars": r"\bmars\b|\bmangal\b",
    "mercury": r"\bmercury\b|\bbudh\b|बुध",
    "jupiter": r"\bjupiter\b|\bguru\b|\bbrihaspati\b|बृहस्पति",
    "venus": r"\bvenus\b|\bshukra\b|शुक्र",
    "saturn": r"\bsaturn\b|\bshani\b|शनि",
    "rahu": r"\brahu\b|राहु",
    "ketu": r"\bketu\b|केतु",
}
_SIGNS: Final = (r"\b(?:aries|taurus|gemini|cancer|leo|virgo|libra|scorpio|sagittarius|capricorn|aquarius|pisces"
                 r"|mesha|vrishabha|mithuna|karka|simha|vrischika|dhanus|makara|kumbha|meena)\b"
                 r"|मेष|वृषभ|मिथुन|कर्क|वृश्चिक|मकर|कुंभ|कुम्भ|मीन")
_PLANET_RE: Final = {k: re.compile(v, re.I) for k, v in _PLANETS.items()}
_SIGN_RE: Final = re.compile(_SIGNS, re.I)
# Sade Sati itself is an allowed concept name (ask.txt) and is judged by reading_guard against the chart; a question naming it spares Saturn.
_ASKED_SATURN: Final = re.compile(r"\bsade\s*sati\b|\bs(?:h)?ani\b|साती|शनि", re.I)

_MONTH: Final = (r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?"
                 r"|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)")
# A day of a month. A month and year ("March 2027"), a year, or an age range ("between 28 and 31") is the window the prompt wants.
_EXACT_DATE: Final = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}[/.]\d{1,2}[/.]\d{4}\b"
    rf"|\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?{_MONTH}\b|\b{_MONTH}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?\b(?!\s*(?:years?|yrs?|और|and))",
    re.I)

_PERIOD: Final = re.compile(r"\bmaha\s*dasha\b|\bantar\s*dasha\b|\bdasha\b|\bthis period\b|\bsub-?period\b|महादशा|अंतर्दशा|दशा", re.I)
_OUTCOME: Final = re.compile(
    r"\bjob\b|\bpromotion\b|\bforeign\b|\babroad\b|\bwealth\b|\bmoney\b|\bbuy\b|\bpurchase\b|\bproperty\b|\bhouse\b|\bvehicle\b|"
    r"\bmarriage\b|\bmarry\b|\bmarried\b|नौकरी|विदेश|धन|विवाह|शादी|संपत्ति|मकान|गाड़ी", re.I)
# A promise, not a tendency. Any hedge in the sentence keeps it: "supports", "may", "likely" are the wording the ruling asks for.
_PROMISE: Final = re.compile(
    r"\bwill (?!not\b)\w*\s?(?:bring|give|grant|deliver|lead|result|get|receive|find|buy|marry|be married|get married|come)|"
    r"\b(?:is|are) (?:sure|certain|guaranteed|bound)\b|\bguarantee[sd]?\b|\bdefinitely\b|\bcertainly\b|\bfor sure\b|"
    r"\bwill definitely\b|निश्चित|ज़रूर|जरूर|पक्का", re.I)
_HEDGE: Final = re.compile(
    r"\bmay\b|\bmight\b|\bcould\b|\blikely\b|\btends?\b|\bsupports?\b|\bsuggests?\b|\bdoes not single\b|\bcannot\b|\bcan't\b|"
    r"\bno (?:promise|certainty)|संभव|शायद", re.I)


def _keep_enough(before: str, after: str) -> str:
    return after if len(after) >= ENOUGH else before


def _logged(rule: str, n: int) -> None:
    if n:
        # Count only: an answer is about a person.
        _log.warning("ask guard: %d sentence(s) taken out, rule=%s route=ask", n, rule)


def without_planet_names(answer: str, question: str = "") -> str:
    """The answer without sentences that name a planet or a sign, except a planet the question itself named."""
    q = question or ""
    spared = {k for k, rx in _PLANET_RE.items() if rx.search(q)}
    if _ASKED_SATURN.search(q):
        spared.add("saturn")
    live = [rx for k, rx in _PLANET_RE.items() if k not in spared] + [_SIGN_RE]
    out, n = _rg.drop_sentences(answer, lambda s: any(rx.search(s) for rx in live))
    _logged("planet_names", n)
    return _keep_enough(answer, out)


def without_exact_dates(answer: str) -> str:
    """The answer without sentences that give a day of a month. A year, a month and year, or an age range stays."""
    out, n = _rg.drop_sentences(answer, _EXACT_DATE.search)
    _logged("exact_date", n)
    return _keep_enough(answer, out)


def _promises_an_outcome(text: str) -> bool:
    # drop_sentences asks of the whole text first, so a hedge in another sentence must not excuse this one.
    return any(_PERIOD.search(s) and _OUTCOME.search(s) and _PROMISE.search(s) and not _HEDGE.search(s) for s in _rg.sentences(text))


def without_dasha_effect_claims(answer: str) -> str:
    """The answer without a sentence that promises what a period brings (job, a move abroad, wealth, a purchase, marriage).

    Narrow by design: a period word, an outcome word and a definite promise with no hedge in the one sentence. Whether a hedged
    "supports marriage" is TRUE depends on the chart's houses, which this cannot see, so that part stays with the prompt.
    """
    out, n = _rg.drop_sentences(answer, _promises_an_outcome)
    _logged("dasha_effect", n)
    return _keep_enough(answer, out)


def _script_of(text: str) -> str | None:
    """The script most letters of `text` are in, by Unicode name; None when it has fewer than 8 letters."""
    counts: dict[str, int] = {}
    for ch in text:
        if ch.isalpha():
            name = unicodedata.name(ch, "").split(" ")[0]
            counts[name] = counts.get(name, 0) + 1
    if sum(counts.values()) < 8:
        return None
    return max(counts, key=counts.get)


def answer_language_differs(question: str, answer: str) -> bool:
    """True when the answer is mostly in another script from the question. Latin Hinglish against Latin English cannot be told."""
    q, a = _script_of(question or ""), _script_of(answer or "")
    return bool(q and a and q != a)


def warn_if_language_differs(question: str, answer: str) -> None:
    """Log only. No second model call is on this route and a translated answer is not ours to write."""
    if answer_language_differs(question, answer):
        _log.warning("ask guard: answer script differs from question script, rule=answer_language route=ask")
