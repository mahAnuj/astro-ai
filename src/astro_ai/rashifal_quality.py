"""The rashifal output rules, in ONE place, checked by both paths (#513).

A prompt rule is a request. `llm._strip_inline_markdown` already says so in
this codebase -- "told not to, the model still bolded a term in 1 of 4 Hindi
generations" -- and the rashifal measurements say it louder: across 252
published readings over 21 days, the prompt's ban on naming planets was
violated in **31.0%** of them, while its ban on "may feel" openings held at
**2.0%**. Same prompt, same model. The rules are enforceable; one of them was
simply never checked.

So the checks live here, in `src/`, rather than in the publishing script:

- `scripts/publish_rashifal.py` runs them as a GATE. The nightly Claude job
  publishes all 24 readings or none, so a refusal costs nothing -- Groq
  generates the day at 01:00 UTC instead.
- `llm._generate_rashifal_single` runs them as a MEASUREMENT on the Groq
  fallback path, logging what it finds and serving the reading anyway.

**Why the runtime path does not block, which is a deliberate choice and not an
omission.** Blocking there trades a known, cosmetic rule violation for an
unknown availability risk, on the one route in this product with a 21-day
silent outage in its history (2026-08-01..08-21). A reading that names a planet
is worse than one that does not; a reader with no reading at all is worse than
both. Regenerating instead of blocking would cost a second LLM call per
violation on a free tier whose ceiling is the reason this path exists.

What would change that: if the logged rate stays high after the nightly job is
live, the fallback is being used more than expected and blocking-with-retry
becomes worth its cost. That is a product decision with a number behind it,
which is why this module measures first.

The split between the two severities is the important part:

- `grounding` violations are FALSEHOODS ABOUT THE SKY -- a tithi or nakshatra
  the day does not have. They are verifiable against Swiss Ephemeris and there
  is no reading of them that is merely stylistic.
- `style` violations break a rule the prompt states but do not make the reading
  untrue.
"""
from __future__ import annotations

import re

__all__ = ["check_reading", "opening_repeats", "missing_reader_lines", "READER_LABELS",
           "tone_conflicts", "LINE_EVIDENCE", "wrong_language",
           "GROUNDING_RULES", "STYLE_RULES",
           "TITHIS", "NAKSHATRAS"]

TITHIS: tuple[str, ...] = (
    "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashthi",
    "Saptami", "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi",
    "Trayodashi", "Chaturdashi", "Purnima", "Amavasya",
)

NAKSHATRAS: tuple[str, ...] = (
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni",
    "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha",
    "Jyeshtha", "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana",
    "Dhanishta", "Shatabhisha", "Purva Bhadrapada", "Uttara Bhadrapada",
    "Revati",
)

# `Rahu` matches only when NOT followed by `Kaal`, so the window rule below
# reports it once rather than twice.
_PLANETS = re.compile(
    r"\b(Sun|Moon|Jupiter|Saturn|Mercury|Mars|Venus|Ketu)\b|\bRahu\b(?!\s+Kaal)")
# Hard clock times AND the soft clocks the pre-#513 prompt actively taught.
_CLOCK = re.compile(
    r"\b\d{1,2}\s*(?:[:.]\d{2})?\s*(?:am|pm|a\.m\.|p\.m\.)\b"
    r"|\b(?:mid[- ]morning|near midday|before noon|after noon|midday)\b", re.I)
_WINDOWS = re.compile(r"\bRahu\s+Kaal\b|\bAbhijit\b", re.I)
_MARKDOWN = re.compile(r"\*\*|__|`")

#: Rule name -> pattern. A hit here breaks a stated prompt rule.
STYLE_RULES: dict[str, re.Pattern[str]] = {
    "names a planet": _PLANETS,
    "states a clock time": _CLOCK,
    "names a day window": _WINDOWS,
    "contains markdown": _MARKDOWN,
    # #398 round 2: `rashifal_single.txt` is the only prompt that cites an
    # internal document section (`§29.10`), and `prompt_contracts.toml`
    # REQUIRES it, so the leak surface is pinned in deliberately. CLAUDE.md:
    # user-facing prose cites the tradition, never book-and-chapter. Nothing
    # checked a reading for one before -- found by QA on PR #606.
    "cites a document section": re.compile(r"§\s*\d"),
    "predicts a specific event": re.compile(
        r"\byou will (?:receive|get|meet|find|win|be given|hear from)\b"
        r"|\bis going to happen\b|\bexpect a (?:call|visit|offer|payment)\b", re.I),
    "makes an absolute claim": re.compile(
        r"\bguaranteed\b|\bcertainly will\b|\bdefinitely will\b"
        r"|\bwithout (?:a )?doubt\b|\bis sure to\b", re.I),
    "gives a health directive": re.compile(
        r"\b(?:stop|start) taking\b|\bsee a doctor\b|\bmedication\b"
        r"|\bdiagnos\w+\b|\bprescrib\w+\b", re.I),
    "gives a money directive": re.compile(
        r"\binvest in\b|\bsell your\b|\bbuy (?:shares|stock)\b|\btake a loan\b", re.I),
    # 2026-11-09: the reading may not invent the reader's people. The owner's
    # Aries email opened "You left the kitchen conversation with your sister
    # hanging"; the live page the same week had "your mother's kitchen". The
    # prompt now forbids it (NEVER INVENT THE READER'S LIFE). This catches the
    # narrow, unambiguous form -- "your" + a named relation or a boss -- and
    # deliberately not "your family", "your home" or "people you work with",
    # which are generic. Invented events and dialogue are not regex-shaped;
    # the prompt carries those.
    "invents the reader's people": re.compile(
        r"\byour (?:(?:older|younger|elder|little|big) )?(?:sister|brother|sibling|mother|"
        r"father|mom|mum|dad|wife|husband|spouse|son|daughter|boss|manager|aunt|uncle|"
        r"cousin|niece|nephew|grandmother|grandfather|grandparent|mother-in-law|"
        r"father-in-law|in-laws?|girlfriend|boyfriend|fianc[ée]e?)s?\b", re.I),
    "uses fear framing": re.compile(
        r"\bfatal\b|\bdisaster\b|\bcatastroph\w+\b|\bruinous\b|\bcursed?\b", re.I),
}

#: Documented for callers that want to name the severity; the grounding checks
#: need today's computed sky, so they are functions rather than patterns.
GROUNDING_RULES = ("names a tithi that is not today's",
                   "names a nakshatra that is not today's")


def check_reading(body: str, *, tithi: str = "", nakshatra: str = "") -> dict:
    """{"style": [...], "grounding": [...]} for one reading's body.

    `tithi` and `nakshatra` are TODAY's computed values. Pass "" and that check
    is skipped -- absence disables a check, it never invents a verdict. Never
    raises: a caller on the serving path must not be able to 500 on a linter.
    """
    style: list[str] = []
    grounding: list[str] = []
    try:
        for label, rx in STYLE_RULES.items():
            hit = rx.search(body or "")
            if hit:
                style.append(f"{label} — {hit.group(0)!r}")
        if tithi:
            for t in TITHIS:
                if re.search(rf"\b{t}\b", body or "", re.I) and t.lower() not in tithi.lower():
                    grounding.append(f"names tithi {t!r}, but today is {tithi!r}")
        if nakshatra:
            for n in NAKSHATRAS:
                if (re.search(rf"\b{re.escape(n)}\b", body or "", re.I)
                        and n.lower() != nakshatra.lower()):
                    grounding.append(
                        f"names nakshatra {n!r}, but the Moon is in {nakshatra!r}")
    except Exception:  # noqa: BLE001 - see docstring
        return {"style": style, "grounding": grounding}
    return {"style": style, "grounding": grounding}


# --- The eight lines under the reading (owner, 2026-11-09) -------------------
#
# Every reading ends with one line per life area and reader group, in a fixed
# order, so a reader can find "Students" or "Married" on any day. The prompt
# asks for them; this is what makes it more than a request on the nightly path.
READER_LABELS: dict[str, tuple[str, ...]] = {
    "en": ("Work", "Money", "Health", "Family", "In a relationship", "Married",
           "Students", "Single and looking to marry"),
    "hi": ("काम", "पैसा", "सेहत", "परिवार", "रिश्ते में", "शादीशुदा", "विद्यार्थी",
           "शादी की तलाश में"),
}


def missing_reader_lines(body: str) -> list[str]:
    """Labels of the eight lines the body lacks, in whichever language it is
    closer to complete in. [] when every line of one language is present."""
    best: list[str] | None = None
    for labels in READER_LABELS.values():
        missing = [l for l in labels
                   if not re.search(rf"^\s*{re.escape(l)}\s*:", body or "", re.M)]
        if best is None or len(missing) < len(best):
            best = missing
    return best or []


# --- One language per reading (owner, 2027-01-01: "Only fix the Hindi") -------
#
# The English readings of 2026-12-18 (10 of 12 signs) and 2027-01-01 (Aries and
# Scorpio) went out partly in Hindi. Nothing could see it: every check above reads
# for a broken rule, and `missing_reader_lines` accepts either language's labels.
#
# Unlike the style rules, this one is ENFORCED on both paths. A reader who cannot
# read half of a reading has not been given one, and asking once more is enough
# (`llm._generate_rashifal_single`).
_DEVANAGARI = re.compile(r"[\u0900-\u097F]+")
#: A Latin word of three letters or more with a small letter in it, so UPI, OTP and
#: PDF stay allowed in Hindi. Measured: none in the 168 Hindi readings published
#: 2026-12-17 to 12-30.
_LATIN_WORD = re.compile(r"\b(?=[A-Z]*[a-z])[A-Za-z]{3,}\b")


def wrong_language(body: str, lang: str) -> str:
    """The first words that are not in the reader's language, or "" when all are.

    The `## Aries / Mesha` heading is skipped: it is the same in both languages and
    the page prints its own. An unknown `lang` checks nothing. Never raises.
    """
    try:
        text = re.sub(r"^#.*$", "", body or "", flags=re.M)
        foreign = {"en": _DEVANAGARI, "hi": _LATIN_WORD}.get(lang)
        return " ".join(foreign.findall(text)[:3]) if foreign else ""
    except Exception:  # noqa: BLE001 - same contract as check_reading
        return ""


# --- Tone must agree with the evidence (owner, 2026-11-09) -------------------
#
# "Ensure nothing is cooked up but grounded in astrology rules." The model is
# told each line's karaka verdicts; this checks it listened, at the two ends
# where a contradiction is unambiguous: a line with NO supporting planet may
# not sound positive, a line with EVERY planet supporting may not warn, and a
# day with at most one favourable graha of nine may not be called good. Mixed
# evidence is left to the writer. English only: the lexicons are English.
_POSITIVE = re.compile(
    r"\b(?:go(?:es|ing)? well|good day|great|excellent|lucky|favourable|favorable"
    r"|smooth(?:ly)?|success(?:ful)?|gains?|profit(?:s|able)?|blessed|strong day)\b", re.I)
_CAUTION = re.compile(
    r"\b(?:avoid|careful(?:ly)?|slow|difficult|tense|tension|delay(?:s|ed)?|trouble"
    r"|problems?|mistakes?|argu(?:e|ing|ment)s?|upset|stress(?:ful)?)\b", re.I)
_HARD_DAY_POSITIVE = re.compile(r"\b(?:good day|great day|lucky day|excellent day|a fine day)\b", re.I)
#: Each English line label -> the evidence group it is written from.
LINE_EVIDENCE = {"Work": "Work", "Money": "Money", "Health": "Health", "Family": "Family",
                 "In a relationship": "Relationships", "Married": "Relationships",
                 "Students": "Students", "Single and looking to marry": "Relationships"}


def tone_conflicts(body: str, evidence: dict[str, tuple[int, int]],
                   day_favourable: int | None = None) -> list[str]:
    """Lines whose tone the evidence cannot support. `evidence` maps a group
    (Work, Money, Health, Family, Relationships, Students) to (favourable,
    total). A missing group skips its lines -- absence never invents a verdict.
    Never raises."""
    out: list[str] = []
    try:
        for label, group in LINE_EVIDENCE.items():
            m = re.search(rf"^\s*{re.escape(label)}\s*:(.*)$", body or "", re.M)
            if not m or group not in evidence:
                continue
            fav, total = evidence[group]
            line = m.group(1)
            if fav == 0 and (hit := _POSITIVE.search(line)):
                out.append(f"{label}: says {hit.group(0)!r} with no supporting planet")
            elif total and fav == total and (hit := _CAUTION.search(line)):
                out.append(f"{label}: warns ({hit.group(0)!r}) when every planet supports it")
        if day_favourable is not None and day_favourable <= 1:
            prose = re.split(r"^\s*Work\s*:", body or "", maxsplit=1, flags=re.M)[0]
            if (hit := _HARD_DAY_POSITIVE.search(prose)):
                out.append(f"calls a hard day ({day_favourable} of 9 favourable) {hit.group(0)!r}")
    except Exception:  # noqa: BLE001 - a linter must not 500 or crash the gate
        return out
    return out


# --- Cross-day check (#513) --------------------------------------------------
#
# `check_reading` looks at ONE reading. The defect the owner reported cannot be
# seen that way: each reading was fine, and the same rashi opened with the same
# image two days running. So this compares a reading with the previous day's
# reading of the SAME rashi, on the sentence the reader meets first.
#
# English only. The stop list below is English, and a Hindi version would need
# its own measured list; running this over Devanagari with an English list would
# report every postposition as a repeat. Callers skip other languages.
_STOP = frozenset("""
about above after again also although among around because before being below
between both could does doing down during each even every from further have
having here into just like made make many more most much must only other over
same should some such than that their them then there these they this those
through under until very want what when where which while whom whose will with
within without would your yours yourself you're
""".split())
_FIRST_SENTENCE = re.compile(r"\A\s*(.+?)(?:[.!?](?:\s|\Z)|\n|\Z)", re.S)
_WORD = re.compile(r"[a-z]{4,}")


def _opening_words(body: str) -> set[str]:
    """Content words (4+ letters, not a stop word) of a reading's first sentence."""
    m = _FIRST_SENTENCE.match(_MARKDOWN.sub("", body or ""))
    if not m:
        return set()
    return {w for w in _WORD.findall(m.group(1).lower()) if w not in _STOP}


def opening_repeats(previous: str, body: str) -> list[str]:
    """Content words the two readings' FIRST SENTENCES share, sorted.

    `previous` is yesterday's body for the same rashi. An empty list means the
    openings share nothing -- or that either reading is empty, because absence
    disables a check and never invents a verdict. Never raises.
    """
    try:
        return sorted(_opening_words(previous) & _opening_words(body))
    except Exception:  # noqa: BLE001 - same contract as check_reading
        return []
