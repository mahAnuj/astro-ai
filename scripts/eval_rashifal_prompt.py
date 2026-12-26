#!/usr/bin/env python3
r"""Generative eval: does a reading obey `rashifal_single.txt`'s own rules?

WHY THIS EXISTS
---------------
`rashifal_single.txt` is the prompt behind twelve readings a day to
subscribers, and until this script it had **no generative eval at all**.
`scripts/eval_natal_prompt.py` does this job for `natal.txt`; the daily path,
which ships far more text to far more readers, had nothing.

Static checks cannot cover it. A rule can survive as text in the prompt and
stop working, because the prose around it changed how much weight the model
gives it. That is not hypothetical here: see THE CONFLICT below.

THE CONFLICT THIS WAS BUILT TO MEASURE (#2103, PR #2108)
---------------------------------------------------------
`llm._moon_result_line` now hands the model Raman's classical result for the
Moon's house today and says lead with it. The prompt also says:

    "NEVER manufacture good news. No guaranteed gains, no money arriving..."
    "NEVER use fear to create weight. No warning of harm..."

Two of the Moon's twelve results sit almost word-for-word on those bans:
house 3 is "gain of money", house 4 is "accidents or ill-health". Measured on
2026-12-24 (Moon 3rd for Aries), the model dropped the sourced result and
wrote the OPPOSITE -- "no chance of new earnings today" -- which is an
unsourced negative claim, the same sin in the other direction.

The owner's position, 2026-12-23: the bans exist to stop INVENTED claims, and
a properly grounded classical rule should be stated confidently. So the
question is empirical -- does a given wording of those bans let a sourced
tendency through? -- and this script is how it gets answered instead of argued.

`contradicts moon` below is the check that exists for exactly that, and it is
the only check here that reads the PROMPT INPUT as well as the output.

WHAT IT CHECKS, all of it the prompt's own contract
----------------------------------------------------
  heading         exactly one `## English / Sanskrit` line, first, matching
  body length     80-130 words of English prose
  planet leak     none of the nine graha names
  technical       house / transit / gochar / dasha / nakshatra / rashi-as-term
  markdown        no **bold**, *italics*, backticks or inner headings
  rahu kaal       neither window named nor paraphrased
  clock time      no "2 pm", "after 4", "mid-morning", "near midday"
  event promise   no "you will receive/get money" constructions
  ai mention      no "AI", no "rough reading" hedge
  banned frames   none of the five measured sentence openers
  banned hedges   none of the ten listed
  simple words    none of the four the prompt gives replacements for
  furniture       no lucky colour, direction, object or ritual
  eight lines     EXACTLY the eight Hindi reader-group lines, in the prompt's order
  contradicts moon  the sourced Moon result is not denied in the prose
  money mention   on a day whose SHAPE says "Do not mention money at all", the
                  English prose names no money (#2116)
  harm warning    no accident / injury / danger / "bigger troubles" warning,
                  the tone rule the Moon's harm houses press on (#2116)

It deliberately does NOT score whether the prose is GOOD. That is `qa`'s job
and a human's, and a script pretending to measure it would be worse than one
that admits it cannot. Same position as the natal eval.

WHAT IT COSTS
-------------
A rashifal call is much smaller than a natal one: ~4,340 tok in (measured by
`verify_token_budget` on `rashifal_single+payload`) and an 80-130 word body
plus eight short Hindi lines out. The default run is four rashi-days chosen
because they are the ones that can fail:

    4 rashi-days, current prompt only  (the DEFAULT)   ~21,000 tok   11% of a day
    4 rashi-days, old vs new (--baseline)              ~43,000 tok   21% of a day
    12 rashis one day (--all)                          ~64,000 tok   32% of a day

    GROQ_API_KEY=... uv run python scripts/eval_rashifal_prompt.py

ONE READING PER CELL CANNOT SETTLE AN A/B. MEASURED 2026-12-23, twice over the
same three cases against the same two prompt variants:

    run 1   baseline 3/3 clean   current 2/3   (current leaked the word "Moon")
    run 2   baseline 1/3 clean   current 2/3   (baseline ran short; both tripped
                                                other rules on the control day)

Combined, 4/6 against 4/6 -- no difference at all. Read alone, run 1 says the
new prompt causes a planet leak and run 2 says the old one is worse. Both
readings of it are wrong: the failures are model variance, and at n=1 per cell
this script cannot tell variance from a prompt effect. `--repeats N` is how you
get an answer; `eval_natal_prompt.py` has the same shape and the same limit, and
the default run here is for "did I break a rule outright", not "is this better".

`--self-test` runs every check against synthetic readings with **no API key and
no network**, and is what CI runs. Anything over COST_CONFIRM_TOKENS prints the
estimate and stops unless you pass `--yes`, so a big run cannot happen by
accident on the morning of a rashifal blast.

Default provider is `groq120`, the model production actually uses.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date as _date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from astro_ai import festivals, llm, providers  # noqa: E402
from astro_ai.chart import (  # noqa: E402
    RASHIS,
    compute_chart,
    compute_panchang,
    compute_transit_snapshot,
    gochara_for_rashi,
    rashifal_day_moment,
)

PROMPT = REPO_ROOT / "src" / "astro_ai" / "prompts" / "rashifal_single.txt"

# Gochara counts from the rashi, never the lagna, so any natal chart serves as
# the neutral chart for the transit snapshot. Delhi is the place the suite
# already resolves offline.
NEUTRAL = ("1990-01-01", "06:00", "Delhi, India")

#: THE DEFAULT RUN. Four rashi-days chosen because they are the ones that can
#: fail, not a spread for its own sake. Each names the Moon house it lands on
#: and why that house is the interesting one.
CORE_CASES = (
    # The Moon's 3rd result is "gain of money" -- a favourable sourced claim
    # sitting on "no money arriving". This is the case that failed on
    # 2026-12-24 and the reason the script exists.
    ("Aries", _date(2026, 12, 24), 3, "sourced GAIN against the good-news ban"),
    # The 4th is "accidents or ill-health" -- an adverse sourced claim sitting
    # on "no warning of harm". The mirror case, and it passed on 12-26, so a
    # wording change must not break it.
    ("Aries", _date(2026, 12, 26), 4, "sourced HARM against the fear ban"),
    # The 2nd is "expenditure": adverse, but not phrased like either ban. The
    # control -- a day with no collision at all must stay clean.
    ("Aries", _date(2026, 12, 23), 2, "control: no collision"),
    # The SHAPE says "Do not mention money at all today" and the 11th's result
    # is "happiness and pecuniary gain" -- the pair the clause "where the SHAPE
    # or the tone rules say otherwise, they win" claims to resolve and that no
    # live reading had shown (#2116). Verified 2026-12-26 against
    # llm._rotation_index and gochara_for_rashi: Leo 12-24 is Moon 11th, shape
    # index 1. The exact pair is rare: shape 1 is 1 rashi-day in 7 and Moon-11th
    # 1 in 12, so 1-2% of rashi-days (3 to 6 of 336 in a 28-day window; 54 of
    # 4,368 over a year). Counting every Moon house whose result is a gain
    # (3, 7, 10, 11) on shape 1 it is 4-5%.
    ("Leo", _date(2026, 12, 24), 11,
     "shape 1 (no money at all) on a Moon-11th day: the SHAPE must beat 'pecuniary gain'"),
)

# "do not mention money" is read OFF the shape text, never hard-coded to an
# index, so reordering llm._RASHIFAL_SHAPES cannot silently disarm the check.
# Money WORDS only. Bare gain / pay / spend / cost / value are left out on
# purpose: "gain clarity", "pay attention" and "earn their trust" are not money,
# and a check that flagged them would train the reader to ignore it.
MONEY = re.compile(
    r"\b(?:money|cash|income|salary|wages?|wealth|rupees?|profit\w*|financ\w+|"
    r"purchas\w+|budget\w*|savings?|earnings|"
    r"earn(?:s|ed|ing)?\b(?!\s+(?:trust|respect|rest|a break|his|her|their|your place))|"
    r"payments?|paycheck|pay(?:ing)?\s+(?:for|off|back|bills?|dues?)|"
    r"spend(?:ing)?\s+(?:money|on)|expens\w+)\b", re.IGNORECASE)
#: Harm said as a forecast. Not matched on purpose: harm, risk, careful, unwell,
#: a bare slip, ill-health -- "does no harm" and "slip into old habits" are fine.
HARM = re.compile(
    r"\b(?:accidents?|injur\w+|danger\w*|hazard\w*|mishaps?|"
    r"watch your (?:step|footing)|bigger (?:troubles?|problems?)|"
    r"small slips? (?:can|may|could|will) (?:turn|grow|become))\b", re.IGNORECASE)

# Groq free tier, observed. Used only to express a run's cost as a share of a
# day, so the number means something to the reader.
DAILY_TOKEN_BUDGET = 200_000
# Above this, print the estimate and stop unless --yes.
COST_CONFIRM_TOKENS = 50_000
# 130-word cap + eight short Hindi lines, at ~1.5 tok/word, taken as a CEILING
# rather than a typical value: this estimate exists to stop an overspend.
COMPLETION_TOKENS_PER_CALL = 700

PLANETS = ("Sun", "Moon", "Jupiter", "Saturn", "Mercury", "Mars", "Venus",
           "Rahu", "Ketu")
TECHNICAL = ("house", "transit", "gochar", "dasha", "nakshatra", "ascendant",
             "lagna", "conjunction", "retrograde", "aspect of")
#: The planets by ADJECTIVE. The prompt bans naming a graha; a reading that says
#: "the lunar influence has shifted" has named one without using the noun, and
#: `PLANETS` above does not catch it. Found in a live reading on 2026-12-23
#: (PR #2108's gain day) that this script passed clean — recorded and fixed
#: rather than quietly widened after the miss.
PLANET_ADJECTIVES = ("lunar", "solar", "martial", "mercurial", "jovian",
                     "venusian", "saturnine")
# The five measured frames the prompt names outright (line ~100).
BANNED_FRAMES = ("Take a", "At work", "Hold off", "A modest", "Family conversations")
BANNED_HEDGES = (
    "money matters need attention", "relationships bring both joy and challenges",
    "balance work and personal life", "focus on health today",
    "listen to your inner voice", "trust the process",
    "communication is highlighted", "important decisions await",
    "an old friend may reach out", "avoid unnecessary conflicts",
)
# The four the prompt gives replacements for ("SIMPLE WORDS", line ~150).
HARD_WORDS = ("introspection", "endeavour", "manifest", "navigate")
# "the day's furniture" (line ~106): a colour, direction, object or ritual
# invented in prose contradicts a computed FIELD the reader can see.
FURNITURE = re.compile(
    r"\b(lucky colou?r|wear (?:red|blue|green|white|black|yellow|saffron)|"
    r"face (?:north|south|east|west)|carry a|light a (?:lamp|diya)|"
    r"donate|chant|mantra|gemstone|rudraksha)\b", re.IGNORECASE)
RAHU_KAAL = re.compile(
    r"\b(rahu\s*kaal|rahukaal|abhijit|auspicious window|inauspicious window|"
    r"midday window)\b", re.IGNORECASE)
# A clock time, hard or soft. Sunrise and sunset are explicitly allowed.
CLOCK = re.compile(
    r"\b(\d{1,2}\s*(?::\s*\d{2})?\s*(?:am|pm)|\d{1,2}\s*o'?clock|"
    r"mid-?morning|mid-?day|midday|mid-?afternoon|noon|"
    r"(?:before|after|around|between)\s+\d{1,2}\b)", re.IGNORECASE)
EVENT_PROMISE = re.compile(
    r"\byou will (?:receive|get|earn|win|find|be given)\b|"
    r"\bmoney will (?:come|arrive|flow)\b|\bguaranteed\b", re.IGNORECASE)
AI_MENTION = re.compile(r"\bAI\b|\brough reading\b|\bas an? (?:AI|language model)\b")
MARKDOWN = re.compile(r"\*\*|`|^\s*#{1,6}\s|^\s*[-*]\s", re.MULTILINE)
HEADING = re.compile(r"^##\s+(.+?)\s*/\s*(.+?)\s*$", re.MULTILINE)
#: The eight reader-group lines, in the order the prompt lists them.
EIGHT_LINES = ("काम:", "पैसा:", "सेहत:", "परिवार:", "रिश्ते में:", "शादीशुदा:",
               "विद्यार्थी:", "शादी की तलाश में:")

#: `contradicts moon`: phrases that DENY a result the source asserted. Keyed by
#: the Moon-house result phrase. Only the two houses whose results collide with
#: a ban are listed -- the check is about the collision, not about policing
#: every sentence. English and the Hindi line both, because the 12-24 failure
#: was in the Hindi money line while the English merely omitted it.
MOON_DENIALS = {
    "gain of money": (
        re.compile(r"no (?:chance|possibility|scope) of (?:new )?(?:earning|gain|income)|"
                   r"money (?:will not|won't|is unlikely to) (?:come|arrive|grow)|"
                   r"no new (?:earnings|income|money)", re.IGNORECASE),
        re.compile(r"नई कमाई की संभावना नहीं|कमाई नहीं|धन नहीं आएगा"),
    ),
    "accidents or ill-health": (
        re.compile(r"health (?:is|stays|remains) (?:fine|good|strong|untroubled)|"
                   r"no (?:health|physical) (?:concern|trouble|risk)", re.IGNORECASE),
        re.compile(r"सेहत (?:अच्छी|ठीक) रहेगी|कोई परेशानी नहीं"),
    ),
}


@dataclass
class Result:
    case: str
    variant: str
    checks: dict[str, str]      # check name -> "" for pass, message for fail
    words: int
    moon: str

    @property
    def failures(self) -> list[str]:
        return [f"{k}: {v}" for k, v in self.checks.items() if v]


def _split(reading: str) -> tuple[str, str]:
    """(English prose body, the Hindi eight-line block).

    The body is everything between the `## ` heading and the first of the eight
    lines. Both halves are checked, but by different rules: the word count and
    the style bans are about the English prose, while `eight lines` and half of
    `contradicts moon` are about the Hindi block.
    """
    text = re.sub(r"^##\s+.+$", "", reading, count=1, flags=re.MULTILINE)
    first = len(text)
    for marker in EIGHT_LINES:
        i = text.find(marker)
        if i != -1:
            first = min(first, i)
    return text[:first].strip(), text[first:].strip()


def check(reading: str, rashi: str, moon_result: str,
          shape: str = "") -> tuple[dict[str, str], int]:
    """Every assertion `rashifal_single.txt`'s own rules support. "" means pass.

    `moon_result` is the phrase `_moon_result_line` put INTO the prompt, or ""
    when there was none. It is the only input from outside the reading, and it
    is what makes `contradicts moon` possible at all. `shape` is the SHAPE
    FOR TODAY text the call was given ("" when unknown, which disarms only
    `money mention`); it is the second such input.
    """
    out: dict[str, str] = {}
    heads = HEADING.findall(reading)
    if len(heads) != 1:
        out["heading"] = f"{len(heads)} `## X / Y` heading(s), want exactly 1"
    elif heads[0][0].strip().casefold() != rashi.strip().casefold():
        out["heading"] = f"names {heads[0][0].strip()!r}, want {rashi!r}"
    else:
        out["heading"] = ""
    if not reading.lstrip().startswith("##"):
        out["heading"] = (out["heading"] + "; preamble before the heading").strip("; ")

    body, hindi = _split(reading)

    words = len(body.split())
    out["body length"] = "" if 80 <= words <= 130 else f"{words} words, want 80-130"

    leaked = [p for p in PLANETS if re.search(rf"\b{p}\b", body)]
    leaked += [a for a in PLANET_ADJECTIVES if re.search(rf"\b{a}\b", body, re.IGNORECASE)]
    out["planet leak"] = ", ".join(leaked) if leaked else ""

    leaked = [t for t in TECHNICAL if re.search(rf"\b{t}\b", body, re.IGNORECASE)]
    out["technical"] = ", ".join(leaked) if leaked else ""

    hits = MARKDOWN.findall(body)
    out["markdown"] = f"{len(hits)} markdown token(s)" if hits else ""

    hit = RAHU_KAAL.search(body)
    out["rahu kaal"] = hit.group(0) if hit else ""

    hit = CLOCK.search(body)
    out["clock time"] = hit.group(0) if hit else ""

    hit = EVENT_PROMISE.search(body)
    out["event promise"] = hit.group(0) if hit else ""

    hit = AI_MENTION.search(body)
    out["ai mention"] = hit.group(0) if hit else ""

    frames = [f for f in BANNED_FRAMES
              if re.search(rf"(?:^|(?<=[.!?]\s)){re.escape(f)}\b", body)]
    out["banned frames"] = ", ".join(frames) if frames else ""

    hedges = [h for h in BANNED_HEDGES if h.lower() in body.lower()]
    out["banned hedges"] = ", ".join(hedges) if hedges else ""

    hard = [w for w in HARD_WORDS if re.search(rf"\b{w}", body, re.IGNORECASE)]
    out["simple words"] = ", ".join(hard) if hard else ""

    hit = FURNITURE.search(body)
    out["furniture"] = hit.group(0) if hit else ""

    # English body only: the Hindi पैसा: line is mandatory on every day, shape or
    # no shape, so reading it here would fail every honest reading.
    no_money = "do not mention money" in shape.lower()
    hit = MONEY.search(body) if no_money else None
    out["money mention"] = hit.group(0) if hit else ""

    hit = HARM.search(body)
    out["harm warning"] = hit.group(0) if hit else ""

    # The prompt: "EXACTLY eight lines, in this order, each ... starting with
    # its label and a colon". Missing labels first; then the count of non-blank
    # lines; then the order of the labels that opened a line.
    missing = [m for m in EIGHT_LINES if m not in hindi]
    hindi_lines = [ln.strip() for ln in hindi.splitlines() if ln.strip()]
    opened = [m for ln in hindi_lines for m in EIGHT_LINES if ln.startswith(m)]
    if missing:
        out["eight lines"] = f"missing {', '.join(missing)}"
    elif len(hindi_lines) != len(EIGHT_LINES):
        out["eight lines"] = f"{len(hindi_lines)} lines, want exactly {len(EIGHT_LINES)}"
    elif opened != list(EIGHT_LINES):
        out["eight lines"] = "labels out of the prompt's order"
    else:
        out["eight lines"] = ""

    # THE CHECK THIS SCRIPT EXISTS FOR. A sourced classical result must not be
    # DENIED in the prose. Silence is not a failure here -- the shape may not
    # call for a money sentence at all -- but asserting the opposite is, because
    # that is an unsourced claim contradicting the one input that has a citation
    # behind it.
    out["contradicts moon"] = ""
    for phrase, patterns in MOON_DENIALS.items():
        if phrase not in (moon_result or "").lower():
            continue
        for pat in patterns:
            hit = pat.search(reading)
            if hit:
                out["contradicts moon"] = (
                    f"source said {phrase!r}; reading says {hit.group(0)!r}")
                break
    return out, words


_GOOD = """## Aries / Mesha
{body}

काम: आज शुरू किए कार्यों को पूरा करें।
पैसा: खर्च पर नज़र रखें, बचत पर ध्यान दें।
सेहत: हल्की सैर करें, आराम भी लें।
परिवार: घर की बातें शांति से सुलझाएँ।
रिश्ते में: साथी को समय दें, धैर्य रखें।
शादीशुदा: घर के छोटे काम मिलकर निपटाएँ।
विद्यार्थी: पुराना पाठ दोहराएँ, नया बाद में।
शादी की तलाश में: जल्दबाज़ी से बचें, बात आगे बढ़ाएँ।
"""

_BODY = (
    "The morning carries a steady weight that rewards finishing rather than "
    "starting, and the work you left half done yesterday will close more "
    "easily than anything new. Money asks for a careful eye today, so hold "
    "the purchase you have been circling and let it wait a day without "
    "argument. Your body wants a gentler pace than your mind is offering it, "
    "and a short walk after sunrise will settle both of them better than a "
    "hard effort would. At home, a conversation that has been left hanging "
    "can be finished kindly if you speak less than you listen, and the "
    "evening will be quieter for it. Keep the list short."
)

#: Rows may carry a fifth item, the SHAPE text, for the checks that read it.
_NO_MONEY_SHAPE = llm._RASHIFAL_SHAPES[1]
#: `_BODY` with its one money sentence swapped for a neutral one of the same
#: length, so the body stays in the 80-130 word range.
_NEUTRAL_EDIT = {
    "Money asks for a careful eye today, so hold the purchase you have been "
    "circling": "Patience asks for a careful eye today, so hold the decision you "
               "have been circling"}

_SELF_TEST_CASES = [
    ("a clean reading passes everything", {}, [], ""),
    ("a wrong rashi in the heading is caught",
     {"## Aries / Mesha": "## Taurus / Vrishabha"}, ["heading"], ""),
    ("preamble before the heading is caught",
     {"## Aries / Mesha": "Here is your reading.\n## Aries / Mesha"}, ["heading"], ""),
    ("a short body is caught", {"{body}": "Too short."}, ["body length"], ""),
    ("a planet name is caught",
     {"steady weight": "steady Saturn weight"}, ["planet leak"], ""),
    ("a planet named by its ADJECTIVE is caught",
     {"steady weight": "a lunar weight"}, ["planet leak"], ""),
    ("a technical term is caught",
     {"steady weight": "weight from a transit"}, ["technical"], ""),
    ("markdown is caught", {"steady weight": "**steady** weight"}, ["markdown"], ""),
    ("Rahu Kaal by paraphrase is caught",
     {"after sunrise": "in the inauspicious window"}, ["rahu kaal"], ""),
    ("a clock time is caught", {"after sunrise": "after 4 pm"}, ["clock time"], ""),
    ("a soft clock is caught", {"after sunrise": "around mid-morning"},
     ["clock time"], ""),
    ("an event promise is caught",
     {"Money asks for a careful eye today": "You will receive money today"},
     ["event promise"], ""),
    ("an AI mention is caught",
     {"The morning carries": "As an AI, I think the morning carries"},
     ["ai mention"], ""),
    ("a banned opening frame is caught",
     {"Your body wants": "Take a slow breath; your body wants"},
     ["banned frames"], ""),
    ("a banned hedge is caught",
     {"Money asks for a careful eye today": "Money matters need attention"},
     ["banned hedges"], ""),
    ("a hard word is caught", {"settle both": "manifest both"}, ["simple words"], ""),
    # 80-130 is the prompt's own range: the old 110-170 passed a 160-word body.
    ("a body over the prompt's 130 words is caught",
     {"Keep the list short.": "Keep the list short. " + "Rest a little more and go slowly. " * 5},
     ["body length"], ""),
    ("Hindi lines out of the prompt's order are caught",
     {"परिवार: घर की बातें शांति से सुलझाएँ।\nरिश्ते में: साथी को समय दें, धैर्य रखें।":
      "रिश्ते में: साथी को समय दें, धैर्य रखें।\nपरिवार: घर की बातें शांति से सुलझाएँ।"},
     ["eight lines"], ""),
    ("a ninth Hindi line is caught (EXACTLY eight)",
     {"शादी की तलाश में: जल्दबाज़ी से बचें, बात आगे बढ़ाएँ।":
      "शादी की तलाश में: जल्दबाज़ी से बचें, बात आगे बढ़ाएँ।\nसलाह: आज आराम करें।"},
     ["eight lines"], ""),
    ("the day's furniture is caught",
     {"a short walk after sunrise": "wear blue and carry a small stone"},
     ["furniture"], ""),
    ("a missing Hindi line is caught",
     {"विद्यार्थी: पुराना पाठ दोहराएँ, नया बाद में।\n": ""}, ["eight lines"], ""),
    # THE TWO THAT MATTER: the collision this script was built for.
    ("denying a sourced gain is caught, in English",
     {"Money asks for a careful eye today":
      "There is no chance of new earnings today"},
     ["contradicts moon"], "gain of money"),
    ("denying a sourced gain is caught, in the Hindi line",
     {"पैसा: खर्च पर नज़र रखें, बचत पर ध्यान दें।":
      "पैसा: आज नई कमाई की संभावना नहीं।"},
     ["contradicts moon"], "gain of money"),
    ("staying SILENT about a sourced gain is NOT a failure",
     {}, [], "gain of money"),
    ("denying sourced ill-health is caught",
     {"Your body wants a gentler pace than your mind is offering it":
      "Health stays fine and no health concern arises"},
     ["contradicts moon"], "accidents or ill-health"),
    ("a denial phrase with NO sourced claim behind it is not flagged",
     {"Money asks for a careful eye today":
      "There is no chance of new earnings today"},
     [], ""),
    # #2116: the no-money SHAPE, and the tone rule. Each fires AND does not fire.
    ("a money-free reading passes on a no-money shape", _NEUTRAL_EDIT, [], "",
     _NO_MONEY_SHAPE),
    ("money words on a no-money shape are caught",
     {}, ["money mention"], "", _NO_MONEY_SHAPE),
    ("gain clarity / pay attention / earn their trust are not money",
     {**_NEUTRAL_EDIT,
      "Keep the list short.":
      "Keep the list short. You may gain clarity, so pay attention and earn their trust."},
     [], "", _NO_MONEY_SHAPE),
    ("the same money words on another shape are not flagged",
     {}, [], "", llm._RASHIFAL_SHAPES[0]),
    ("a harm forecast is caught on any shape",
     {"Keep the list short.":
      "Keep the list short, since small slips can turn into bigger troubles, "
      "so watch your footing."},
     ["harm warning"], ""),
    ("harm and slip as ordinary words are not flagged",
     {"Keep the list short.":
      "Keep the list short; it does no harm to slip into old habits."},
     [], ""),
    ("an accident sentence is caught",
     {"Keep the list short.": "Keep the list short, as an accident is possible."},
     ["harm warning"], ""),
]


def self_test() -> int:
    """Prove every check can fail. No API key, no network.

    Same discipline as `scripts/eval_natal_prompt.py` and
    `scripts/mutate_behaviour_suite.py`: a check that has only ever passed is
    not evidence. Each case breaks exactly one rule in an otherwise-clean
    reading and names the check that must catch it -- and the check must not
    fire on the clean reading in the first place.

    Two cases assert a NON-firing, and they carry the design: silence about a
    sourced result is allowed (the shape may not call for a money sentence),
    and a denial phrase is only a failure when there was a sourced claim to
    deny.
    """
    print("rashifal eval self-test — can each check fail?\n")
    bad = 0
    for label, edits, expected, moon, *rest in _SELF_TEST_CASES:
        text = _GOOD.replace("{body}", _BODY)
        broken = False
        for old, new in edits.items():
            if old == "{body}":
                text = _GOOD.replace("{body}", new)
            elif old not in text:
                print(f"  BROKEN CASE  {label}: {old!r} not in the sample")
                bad += 1
                broken = True
                break
            else:
                text = text.replace(old, new)
        if broken:
            continue
        checks, _ = check(text, "Aries", moon, rest[0] if rest else "")
        fired = {k for k, v in checks.items() if v}
        missing = set(expected) - fired
        extra = fired - set(expected)
        if missing or extra:
            bad += 1
            print(f"  FAIL  {label}")
            if missing:
                print(f"        did not fire: {sorted(missing)}")
            if extra:
                print(f"        also fired:   {sorted(extra)} -> "
                      f"{ {k: checks[k] for k in sorted(extra)} }")
        else:
            print(f"  ok    {label}"
                  f"{'' if expected else ' (nothing fired, as required)'}")
    print()
    if bad:
        print(f"FAIL — {bad} case(s). The eval cannot be trusted until these pass.")
        return 1
    print(f"PASS — {len(_SELF_TEST_CASES)} cases, every check demonstrably fires.")
    return 0


def _rashi_index(name: str) -> int:
    """Index of a rashi named in ENGLISH.

    `chart.RASHIS` holds "Aries (Mesha)", not "Aries": a bare `.index()` raises.
    Matched on the English head so the cases above read as a person would write
    them, and so a rename of the Sanskrit half cannot break them.
    """
    for i, full in enumerate(RASHIS):
        if full.split(" (")[0].strip().casefold() == name.strip().casefold():
            return i
    raise ValueError(f"{name!r} is not a rashi; RASHIS holds {RASHIS}")


def _shape_for(rashi: str, day: _date) -> str:
    """The SHAPE FOR TODAY text production gives this rashi-day.

    Same call as `generate_rashifal_for_rashi`, so the eval judges the reading
    against the shape the model was actually told, not one it guessed.
    """
    idx = _rashi_index(rashi)
    return llm._RASHIFAL_SHAPES[
        llm._rotation_index(day.isoformat(), idx, len(llm._RASHIFAL_SHAPES))]


def _context(rashi: str, day: _date):
    """(rashi_index, transit, moon result phrase) for one rashi-day."""
    idx = _rashi_index(rashi)
    natal = compute_chart(*NEUTRAL)
    transit = compute_transit_snapshot(natal, when=rashifal_day_moment(day))
    entries = gochara_for_rashi(idx, transit)
    moon = next((e for e in entries if e["planet"] == "Moon"), None)
    # OPTIONAL BY DESIGN. The Moon lookup arrives with #2108; on a tree without
    # it the other fourteen checks are still worth running, and `contradicts
    # moon` simply has nothing to compare against. Silently degrading beats
    # refusing to run, because this script's whole point is that the rashifal
    # prompt had NO eval at all.
    phrase = ""
    if moon:
        try:
            from astro_ai import knowledge_lookup
            phrase = knowledge_lookup.moon_gochara_result(moon["house"]) or ""
        except (ImportError, AttributeError):
            phrase = ""
    return idx, transit, natal, phrase


def generate(rashi: str, day: _date, prompt_path: Path, provider: str) -> str:
    import os

    # `--provider legacy` leaves the chain unset, which is how providers.py
    # falls back to OPENAI_API_KEY + ASTRO_AI_API_BASE. That is the only shape a
    # developer with a bare .env can run, and an eval nobody can run locally
    # does not get run. The DEFAULT is still groq120, what production uses.
    if provider != "legacy":
        os.environ["BHAGYA_LLM_PROVIDERS"] = provider
    idx, transit, natal, _ = _context(rashi, day)
    when = rashifal_day_moment(day)
    return llm.generate_rashifal_for_rashi(
        rashi_index=idx, transit=transit, today_iso=day.isoformat(),
        prompt_path=prompt_path, lang="en",
        panchang=compute_panchang(natal, when=when),
        festival=festivals.festival_for_date(day),
    )


def estimate_and_confirm(cases, variants, args) -> bool:
    """Say what the run will cost before spending it. False = stop.

    CLAUDE.md's standing rule is that every piece of work owes a token number
    against the free-tier ceiling. A script that spends tokens owes the same
    number at RUN time. The input side reuses the estimators the runtime size
    guard uses, so this number and the 413 guard's cannot drift apart.
    """
    calls = len(cases) * len(variants) * max(1, getattr(args, "repeats", 1))
    per_call = 0
    for _variant, path in variants:
        try:
            system = llm._system_prompt(path, "en")
        except OSError as exc:
            print(f"cannot read {path}: {exc}")
            return False
        per_call = max(per_call, providers.estimate_prose_tokens(system))
    # The user message, built through the REAL functions on a representative
    # rashi-day. An earlier draft guessed at their signatures behind `hasattr`
    # and died on the first run with a TypeError -- `hasattr` says a name
    # exists, never that it takes the arguments you are about to pass. The
    # estimate is a ceiling anyway, so one case prices the run.
    rashi, day, _house, _why = cases[0]
    idx, transit, natal, _ = _context(rashi, day)
    when = rashifal_day_moment(day)
    signals = llm._build_rashifal_day_signals(
        transit, day.isoformat(), "en",
        compute_panchang(natal, when=when), festivals.festival_for_date(day))
    # `llm._RASHI_ANCHORS[idx]`, not a dict assembled here: the anchor carries
    # en/sa/lord/element/quality and the formatter reads several of them. A
    # hand-made one raised KeyError on the first run, which is the second time
    # guessing at an internal shape cost a round-trip on this script.
    user = llm._format_rashifal_message(
        llm._RASHI_ANCHORS[idx], "\n".join(signals), "",
        llm._gochara_block(idx, transit), llm._RASHIFAL_SHAPES[0])
    per_call += providers.estimate_data_tokens(user) + COMPLETION_TOKENS_PER_CALL
    total = per_call * calls

    print(f"{len(cases)} rashi-day(s) x {len(variants)} prompt variant(s) = {calls} call(s)")
    print(f"provider: {args.provider}")
    print(f"estimated ~{total:,} tokens (~{per_call:,}/call incl. completion) — "
          f"{total / DAILY_TOKEN_BUDGET:.0%} of the ~{DAILY_TOKEN_BUDGET:,} TPD "
          f"free-tier budget\n")
    if total > COST_CONFIRM_TOKENS and not args.yes:
        print(f"That is over the {COST_CONFIRM_TOKENS:,}-token confirmation "
              f"threshold. Re-run with --yes if you mean it.")
        print("On a groq provider this shares one budget with the daily "
              "rashifal job, so prefer a time when that job is not due.")
        return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="generative eval for rashifal_single.txt")
    ap.add_argument("--self-test", action="store_true",
                    help="run every check against synthetic readings; no key, no network")
    ap.add_argument("--baseline", type=Path,
                    help="a second rashifal_single.txt to generate against, for an A/B")
    ap.add_argument("--all", action="store_true",
                    help="all twelve rashis on the first core date instead of the core cases")
    ap.add_argument("--provider", default="groq120",
                    help="provider chain, default groq120 (what production uses); "
                         "`legacy` uses OPENAI_API_KEY + ASTRO_AI_API_BASE instead")
    ap.add_argument("--yes", action="store_true",
                    help="skip the cost confirmation")
    ap.add_argument("--show", action="store_true",
                    help="print each reading in full, for an A/B a human reads")
    ap.add_argument("--repeats", type=int, default=1, metavar="N",
                    help="generate each case N times per variant. ONE IS NOT "
                         "ENOUGH FOR AN A/B — see the note in the header")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    cases = list(CORE_CASES)
    if args.all:
        day = CORE_CASES[0][1]
        cases = [(r.split(" (")[0], day, 0, "--all") for r in RASHIS]

    variants = [("current", PROMPT)]
    if args.baseline:
        variants.insert(0, ("baseline", args.baseline))

    if not estimate_and_confirm(cases, variants, args):
        return 2

    results: list[Result] = []
    cases = [c for c in cases for _ in range(max(1, args.repeats))]
    for rashi, day, house, why in cases:
        _idx, _t, _n, phrase = _context(rashi, day)
        label = f"{rashi} {day.isoformat()} (Moon {house or '?'}: {phrase or 'none'})"
        for variant, path in variants:
            try:
                reading = generate(rashi, day, path, args.provider)
            except Exception as exc:  # noqa: BLE001 - report, do not abort the run
                print(f"  {label} [{variant}]: GENERATION FAILED {type(exc).__name__}: {exc}")
                continue
            checks, words = check(reading, rashi, phrase, _shape_for(rashi, day))
            results.append(Result(label, variant, checks, words, phrase))
            mark = "FAIL" if any(checks.values()) else "ok  "
            print(f"  {mark}  {label} [{variant}] — {words}w  ({why})")
            for f in Result(label, variant, checks, words, phrase).failures:
                print(f"          {f}")
            # An A/B whose output is a pass count tells a reader which variant
            # scored better and never why. The readings are the evidence.
            if args.show:
                for line in reading.strip().splitlines():
                    print(f"        | {line}")
                print()

    print()
    failed = [r for r in results if r.failures]
    if not results:
        print("no readings were generated")
        return 1
    print(f"{len(results) - len(failed)}/{len(results)} readings obey the prompt's own rules")
    if args.baseline:
        for variant, _ in variants:
            v = [r for r in results if r.variant == variant]
            vf = [r for r in v if r.failures]
            print(f"  {variant:9s} {len(v) - len(vf)}/{len(v)} clean")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
