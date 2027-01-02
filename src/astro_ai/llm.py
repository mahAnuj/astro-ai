"""Reading-generator functions — call providers.chat() with a per-feature prompt.

The system prompt is loaded from a file at request time (not module-import time)
so editing the prompt during development requires only a refresh — no restart.

Provider selection (Groq / Cerebras / Together / OpenAI / ...) and the
rate-limit fallback chain live in providers.py — every function here just
hands `messages` to providers.chat() and gets back text.
"""

from __future__ import annotations

import functools
import logging
import re
import threading
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, replace
from datetime import date as _date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from astro_ai import providers
from astro_ai.ask_transit import ask_transit_moment, format_ask_transit

_log = logging.getLogger(__name__)
from astro_ai import rashifal_memory, rashifal_quality, rashifal_subject
from astro_ai.dasha_facts import PARTS, facts_for_prompt, says_a_chart_fact
from astro_ai.chart import (
    area_ratings_for_rashi as chart_area_ratings,
    reader_groups_for_rashi as chart_reader_groups,
    gochara_for_rashi,
    remedy_for_rashi as chart_remedy,
    Chart,
    DailyPanchang,  # used by daily reading + rashifal day-signal block
    DashaState,
    GocharImpact,
    LifeChapter,
    TransitEvent,
    TransitSnapshot,
    VedicFlags,
    compute_manglik_details,
    compute_yogas,
    format_dasha_for_prompt,
    format_events_for_prompt,
    format_flags_for_prompt,
    format_for_prompt,
    format_life_chapters_for_prompt,
    format_manglik_for_prompt,
    format_day_windows_for_rashifal,
    format_panchang_for_prompt,
    format_transit_for_prompt,
    format_yogas_for_prompt,
    format_topic_summaries_for_prompt,
    topic_summaries_for_chart,
    format_house_lords_for_prompt,
    format_planet_dignity_for_prompt,
    format_planet_nakshatras_for_prompt,
    format_aspects_for_prompt,
    format_navamsha_for_prompt,
    format_dashamsa_for_prompt,
    planet_dignities,
)
from . import ask_guard, knowledge_lookup, reading_guard
from .dasha_remedies import remedy_rules
from .learn_registry import ARTICLES

# Appended to the system prompt to switch the LLM's output language.
# UI strings stay English (full i18n deferred); only the reading text translates.
_LANG_SUFFIX: dict[str, str] = {
    "en": "",
    "hi": (
        "\n\n"
        "IMPORTANT: Respond entirely in Hindi using Devanagari script. "
        "Translate any section headings into Hindi as well "
        "(e.g. ## व्यक्तित्व, ## करियर और व्यवसाय, ## धन और समृद्धि, "
        "## संबंध और विवाह, ## स्वास्थ्य और कुशल-क्षेम, ## यात्रा और अवसर, "
        "## जीवन की अवस्थाएँ — and for outlooks, segment labels in Hindi). "
        "Use everyday spoken Hindi; keep common Vedic terms: "
        "राशि, लग्न, ग्रह, नक्षत्र, भाव, "
        "मंगल दोष, साढ़े साती. Do not include any English. "
        "Any section heading must still begin with `## ` on its own line."
    ),
}


#: The parts of a prompt that only a Hindi reading needs. The rashifal prompt lists the
#: eight Hindi line labels beside the English ones, and the backup writer, answering in
#: English, copied them: 10 of 12 English readings on 2026-12-18, one on 2027-01-01.
_HINDI_ONLY = re.compile(r" In Hindi use these labels:[^.]*\.|^- In Hindi, [^\n]*\n", re.M)


def _system_prompt(prompt_path: Path, lang: str, overlay_path: Path | None = None) -> str:
    """Load the file prompt, append an optional overlay, then the language suffix.

    `overlay_path` carries context-specific rules (see `ASK_OVERLAY_PATHS`) and
    is appended rather than substituted, so the shared voice/honesty/safety
    rules in the base prompt keep applying and live in only one file.

    The language suffix stays LAST. It instructs the model which language to
    answer in, and an overlay landing after it would bury that instruction in
    the middle of the system prompt.
    """
    base = prompt_path.read_text(encoding="utf-8")
    if overlay_path is not None:
        base += "\n" + overlay_path.read_text(encoding="utf-8")
    if lang != "hi":
        base = _HINDI_ONLY.sub("", base)
    return base + _LANG_SUFFIX.get(lang, "")


@dataclass(frozen=True)
class BirthDetails:
    """Form-supplied seeker data. `name` is optional; everything else required."""

    name: str  # may be empty
    birth_date: str  # ISO YYYY-MM-DD
    birth_time: str  # HH:MM (24h, local)
    birth_place: str  # free-text city/country


_READING_TZ = ZoneInfo("Asia/Kolkata")


def today_anchor() -> str:
    """The line that tells the model what day it is. Put it in EVERY prompt.

    #192: this was in exactly one prompt builder — the per-rashi rashifal
    block — and absent from the other six. With a natal chart, a
    "CURRENT TRANSITS" section and a list of transit events but no statement
    of the date, the model falls back on its training prior and writes the
    reading for whatever year that prior lands in. `/yearly` was worst hit:
    a forward-looking twelve-month outlook anchored to a year already past.
    `_format_daily_message` even labelled sections "TODAY'S TRANSITS" while
    never saying what today was.

    The instruction is explicit rather than a bare date because a date alone
    is easy for a model to read as data rather than as the present moment;
    it needs telling that this supersedes what it thinks it knows.

    TIMEZONE: Asia/Kolkata, deliberately. The audience is Indian and the
    reading's "today" should be their today. `date.today()` would follow the
    server, which is UTC on Cloud Run — so for the ~5.5 hours between 18:30
    and midnight UTC it names yesterday from a Delhi reader's point of view.
    Every almanac module here (adhik_maas, lunar_observances, sankranti,
    lunar_dates) already uses Asia/Kolkata for exactly this reason; this
    matches them.
    """
    now = datetime.now(_READING_TZ)
    return (
        f"Today's date: {now.date().isoformat()} ({now.strftime('%A')}). "
        f"Treat this as the present moment. Do not rely on your training "
        f"cutoff to decide what year it is — this date is authoritative, and "
        f"any year you infer from your own priors is wrong."
    )


def generate_reading(
    details: BirthDetails,
    chart: Chart,
    flags: VedicFlags,
    life_chapters: list[LifeChapter],
    prompt_path: Path,
    model: str | None = None,
    lang: str = "en",
    dasha_state: "DashaState | None" = None,
) -> str:
    """Sectioned natal reading. The 7th 'Life Stages' section uses life_chapters
    (the Mahadasha sequence framed as age windows) to ground age-based predictions.
    If `dasha_state` is passed, the current antardasha enriches the [NOW] chapter."""
    # Pre-flight size guard. /kundli died in production with a Groq 413 —
    # "Limit 8000, Requested 8562" — because nothing on this path knew how big
    # the request had grown. Compressing natal.txt bought 1,221 tok back, but
    # compression alone just moves the cliff: the next chart with a long
    # Manglik block and five topic summaries finds it again. So the budget is
    # computed from the ACTUAL system prompt (it differs by language: 3,111 tok
    # for en, 3,243 for hi) and the user message is built to fit inside what is
    # left. See providers.RequestTooLarge and llm._shed_to_fit.
    #
    # KNOWN OVER-CONSERVATISM, measured 2026-09-05 and left in deliberately.
    # For `hi` this trims one topic summary on 4 of the 8 golden charts, whose
    # real assembled size is only ~6,700 tok against the 8,000 ceiling. Two
    # safety factors stack: the estimator is pinned below the densest measured
    # content so it can never under-count, and REQUEST_TOKEN_MARGIN adds
    # another 1,000 on top. That margin is currently a GUESS at Groq's own
    # accounting (chat-template scaffolding plus any reserved completion),
    # because measuring it needs a live key this repo's containers do not have.
    # `scripts/measure_natal_request.py --live` settles it in one command; once
    # the real overhead is known, lower the margin rather than loosening the
    # estimator — the estimator's floor is a correctness property, the margin
    # is the tunable one.
    system = _system_prompt(prompt_path, lang)
    budget = (
        providers.REQUEST_TOKEN_CEILING
        - providers.REQUEST_TOKEN_MARGIN
        - providers.estimate_prose_tokens(system)
    )
    content = providers.chat(messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": _format_seeker_message(
            details, chart, flags, life_chapters, dasha_state, token_budget=budget)},
    ], route="natal")
    return content.strip()


@dataclass
class _OptionalBlock:
    """One sheddable part of the natal user message.

    `rank` 0 means never shed. Higher ranks go first. `shrink`, where a block
    has one, returns a smaller rendering of the same block (or "" when there
    is nothing left to remove) and is tried before the block is dropped whole.
    """

    name: str
    text: str
    rank: int
    shrink: Callable[[], str] | None = None


def _shed_to_fit(
    blocks: list[_OptionalBlock], token_budget: int, fixed_cost: int
) -> list[_OptionalBlock]:
    """Shrink, then drop, optional blocks worst-first until the message fits.

    THE ORDER IS A DECISION, not an implementation detail, so it is written
    down here rather than left implicit in the rank numbers:

      5 topic summaries — biggest block (up to 4.9 kB) and the most optional.
        The prompt already says "do not force a summary where it does not
        fit". This one SHRINKS before it drops: the block is a header plus up
        to five independent entries, so the least relevant entry goes first
        and the reading keeps its remaining /learn cross-links. Dropping all
        five to save fifty tokens is a bad trade and the shrinker exists to
        avoid making it.
      4 aspects, 3 nakshatras — colour. They shade how a section reads; no
        verdict depends on them.
      2 D-10, 1 D-9 — cross-checks. They only confirm or soften a conclusion
        the D-1 already supports, so losing them costs nuance, not accuracy.
      0 house lords, planet dignity, Manglik detail, yogas — NEVER shed.
        The first two drive what the Career/Wealth/Relationships sections
        actually say (#60, #61). The last two are rendered on the page as
        panels: drop them from the prompt and the prose starts disagreeing
        with the panel beside it, which is precisely the class of bug #176
        was, and it would be far worse than a slightly thinner reading.

    Shedding is a last resort and should be rare — the largest of the eight
    golden charts assembles to 3,687 tok against a budget near 3,900. It logs
    at WARNING when it fires, because a silent degradation nobody can see is
    how a "why is my reading shorter than my friend's" bug goes unexplained
    for months.
    """
    kept = list(blocks)
    while True:
        # +2 for the "\n\n" each block is joined with, so the estimate matches
        # the string that actually gets sent.
        n_bytes = fixed_cost + sum(
            len(b.text.encode("utf-8")) + 2 for b in kept if b.text
        )
        tokens = providers.estimate_data_tokens_for_bytes(n_bytes)
        if tokens <= token_budget:
            return kept
        candidates = [(b.rank, i) for i, b in enumerate(kept) if b.text and b.rank > 0]
        if not candidates:
            _log.error(
                "natal request is ~%d tok against a %d budget with every optional "
                "block already dropped — it cannot be made to fit here",
                tokens, token_budget,
            )
            return kept
        _, idx = max(candidates)
        block = kept[idx]
        before = len(block.text.encode("utf-8"))
        block.text = block.shrink() if block.shrink is not None else ""
        if len(block.text.encode("utf-8")) >= before:
            # A shrinker that does not shrink would loop here forever, on a web
            # request thread. Nothing in the tree does that today; this is here
            # so that adding a shrinker cannot hang the site.
            _log.error(
                "the %s shrinker returned %d B from %d B — dropping the block "
                "instead of looping", block.name,
                len(block.text.encode("utf-8")), before,
            )
            block.text = ""
        _log.warning(
            "natal request ~%d tok over the %d budget — %s the %s block "
            "(%d B -> %d B, shed rank %d)",
            tokens - token_budget, token_budget,
            "dropped" if not block.text else "trimmed", block.name,
            before, len(block.text.encode("utf-8")), block.rank,
        )


def _remedy_rules_block(chart: Chart) -> str:
    """The natal `--- REMEDY RULES ---` block for this chart, or "" (#399).

    Logs ONE line per natal build, with the planets chosen and the block's
    size, so "why did my reading carry no remedy line" has an answer in the
    logs rather than only in the chart.
    """
    dignities = [(p.name, tags) for p, tags in planet_dignities(chart)]
    block = knowledge_lookup.remedy_rules_for(dignities)
    planets = knowledge_lookup.select_planets(dignities)
    if block:
        _log.info(
            "knowledge retrieval route=natal sections=remedies.md§5.1,§7.1 "
            "planets=%s tok~%d", planets, providers.estimate_data_tokens(block),
        )
    else:
        _log.info(
            "knowledge retrieval route=natal sections=remedies.md§5.1,§7.1 "
            "planets=[] (%s) tok~0",
            "none weak" if not planets else "remedies.md unavailable",
        )
    return block


def _format_seeker_message(
    details: BirthDetails,
    chart: Chart,
    flags: VedicFlags,
    life_chapters: list[LifeChapter],
    dasha_state: "DashaState | None" = None,
    token_budget: int | None = None,
) -> str:
    """Render birth details + chart + flags + life chapters into the user message.

    Conditional Manglik block: the verdict is asserted exactly once, in the
    flags block; this block only adds supporting evidence (axes, cancellations,
    classical citations) and only when the chart actually triggers the dosha —
    keeping the per-call prompt small for the ~70% of charts that aren't Manglik.
    """
    name_line = f"Name: {details.name}" if details.name.strip() else "Name: (not provided)"
    # Reuse the details the flags were derived from so the two blocks can never
    # disagree. A hand-built VedicFlags may carry none (the field defaults), so
    # compute them once here and rebind `flags` to a copy carrying them: the
    # assertion in format_flags_for_prompt() below then reads the same object as
    # the evidence block, instead of seeing None and asserting "NO" over an
    # evidence block describing a real dosha. `replace` returns a new instance —
    # the caller's frozen VedicFlags is not mutated.
    if flags.manglik_details is None:
        flags = replace(flags, manglik_details=compute_manglik_details(chart))
    manglik_block = format_manglik_for_prompt(flags.manglik_details)
    yogas_block = format_yogas_for_prompt(compute_yogas(chart), chart=chart)
    # New chart-specific structured blocks (Issues #60 + #61 + #59) —
    # house-lord placements + planet dignity + nakshatra placements.
    # Deterministic per chart; cheap to compute.
    house_lords_block = format_house_lords_for_prompt(chart)
    dignity_block = format_planet_dignity_for_prompt(chart)
    remedy_block = _remedy_rules_block(chart)
    nakshatras_block = format_planet_nakshatras_for_prompt(chart)
    aspects_block = format_aspects_for_prompt(chart)
    navamsha_block = format_navamsha_for_prompt(chart)
    dashamsa_block = format_dashamsa_for_prompt(chart)
    # Topic summaries — distilled article knowledge selected by chart features.
    # Cheap (~400 tokens for 3-5 summaries) and gives the LLM specific classical
    # depth PLUS cross-link destinations for the /learn/ articles.
    topic_summaries_block = ""
    summaries: list = []
    if dasha_state is not None:
        summaries = topic_summaries_for_chart(chart, dasha_state, ARTICLES)
        topic_summaries_block = format_topic_summaries_for_prompt(summaries)

    n_summaries = len(summaries)

    def _shrink_summaries() -> str:
        """Re-render the block with one fewer entry; "" once none are left.

        Trims from the END on purpose. `topic_summaries_for_chart` appends in
        the documented priority order in its docstring — Manglik, then Sade
        Sati, then the current Mahadasha's article, then placement-based, then
        the Moon-nakshatra one, then filler — so the tail is the least relevant
        and the filler entries go first.
        """
        nonlocal n_summaries
        n_summaries -= 1
        if n_summaries <= 0:
            return ""
        return format_topic_summaries_for_prompt(summaries[:n_summaries])
    # (name, rendered text, shed rank) in OUTPUT order. Rank 0 is never shed;
    # higher ranks go first when the request will not fit. See _shed_to_fit for
    # why the order is what it is.
    blocks = [
        _OptionalBlock("house lords", house_lords_block, 0),
        _OptionalBlock("planet dignity", dignity_block, 0),
        _OptionalBlock("remedy rules", remedy_block, 0),
        _OptionalBlock("nakshatras", nakshatras_block, 3),
        _OptionalBlock("aspects", aspects_block, 4),
        _OptionalBlock("D-9 navamsha",
                       f"--- D-9 NAVAMSHA ---\n{navamsha_block}" if navamsha_block else "", 1),
        _OptionalBlock("D-10 dashamsa",
                       f"--- D-10 DASHAMSA ---\n{dashamsa_block}" if dashamsa_block else "", 2),
        _OptionalBlock("manglik detail", manglik_block, 0),
        _OptionalBlock("yogas", yogas_block, 0),
        _OptionalBlock("topic summaries", topic_summaries_block, 5, _shrink_summaries),
    ]
    if token_budget is not None:
        # Everything that is NOT sheddable, measured once so the loop only has
        # to price the optional blocks.
        fixed = (
            f"{today_anchor()}\n{name_line}\n"
            f"Birth date: {details.birth_date}\n"
            f"Birth time: {details.birth_time} (local time)\n"
            f"Birth place: {details.birth_place}\n\n"
            f"{format_for_prompt(chart)}\n\n"
            f"{format_flags_for_prompt(flags)}\n\n"
            f"{format_life_chapters_for_prompt(life_chapters, dasha_state.antardasha if dasha_state else None)}\n"
        )
        blocks = _shed_to_fit(
            blocks, token_budget, fixed_cost=len(fixed.encode("utf-8"))
        )
    optional_blocks = "".join(f"\n\n{b.text}" for b in blocks if b.text)
    return (
        f"{today_anchor()}\n"
        f"{name_line}\n"
        f"Birth date: {details.birth_date}\n"
        f"Birth time: {details.birth_time} (local time)\n"
        f"Birth place: {details.birth_place}\n"
        f"\n"
        f"{format_for_prompt(chart)}\n"
        f"\n"
        f"{format_flags_for_prompt(flags)}"
        f"{optional_blocks}\n"
        f"\n"
        f"{format_life_chapters_for_prompt(life_chapters, dasha_state.antardasha if dasha_state else None)}\n"
    )


#: The two cached features `generate_outlook_reading` serves. Declared, and
#: enforced below, because its `route` is passed by the caller rather than
#: written as a literal -- so the static scanners that keep route names honest
#: (tests/test_prefix_cache_usage.py) cannot see it any other way, and a typo
#: at the call site would otherwise open a silent third route that collects
#: tokens nothing displays.
OUTLOOK_ROUTES = ("monthly", "yearly")


def _outlook_route(route: str) -> str:
    """`route` if it is one of OUTLOOK_ROUTES, else the first of them.

    Falls back rather than raising: a reading is worth more than a tidy label,
    and this is on the request path. The fallback is logged because an unknown
    route silently becomes "monthly" in the token figures, which is the kind of
    quiet misattribution #473 exists to stop.
    """
    if route in OUTLOOK_ROUTES:
        return route
    _log.warning("outlook called with route=%r, not one of %s; "
                 "recording it as %s", route, OUTLOOK_ROUTES, OUTLOOK_ROUTES[0])
    return OUTLOOK_ROUTES[0]


def generate_outlook_reading(
    details: BirthDetails,
    natal: Chart,
    transit: TransitSnapshot,
    flags: VedicFlags,
    gochar_impacts: list[GocharImpact],
    events: list[TransitEvent],
    prompt_path: Path,
    model: str | None = None,
    lang: str = "en",
    route: str = "outlook",
    window: tuple[_date, _date] | None = None,
) -> str:
    """Multi-week or multi-month outlook (used by /monthly and /yearly).

    Shape mirrors generate_daily_reading but accepts no Panchang (irrelevant
    for windows >1 day) and adds the slow-mover gochar impacts list, which
    is the primary signal at these timescales.

    `route` is the FEATURE this call is being made for -- "monthly" or
    "yearly" -- and the caller passes its `active_page`, the same value it
    already uses as the cache route. It defaulted to the literal "outlook" for
    both, which was harmless while nothing summed tokens per route and became a
    defect in #473: one provider route serving two cached features cannot be
    attributed to either, so /monthly and /yearly would have shared a row that
    matched neither of them. Naming the feature at the call site is the fix;
    a lookup table could not express a one-to-two split at all.
    """
    content = providers.chat(messages=[
        {"role": "system", "content": _system_prompt(prompt_path, lang)},
        {
            "role": "user",
            "content": _format_outlook_message(details, natal, transit, flags, gochar_impacts, events, window),
        },
    ], route=_outlook_route(route))
    return content.strip()


def _format_outlook_message(
    details: BirthDetails,
    natal: Chart,
    transit: TransitSnapshot,
    flags: VedicFlags,
    gochar_impacts: list[GocharImpact],
    events: list[TransitEvent],
    window: tuple[_date, _date] | None = None,
) -> str:
    """User-message block: seeker + natal + transits + flags + gochar + events.

    `window` is the first and last day the reading covers. Without it a year read on 30 December 2026 was written as the year 2026,
    and closed by looking ahead to 2027 (seen live, 2026-12-30).
    """
    window_line = (f"This reading covers {window[0]} to {window[1]}: its year or month is that span, not the calendar one.\n"
                   if window else "")
    name_line = f"Name: {details.name}" if details.name.strip() else "Name: (not provided)"
    gochar_lines = [
        "Gochar impacts (slow movers, sign + house + favourability). Favourability "
        "is classical and measured FROM THE NATAL MOON. Note the base rate before "
        "you weigh it: the slow planets are malefic in most positions by this "
        "reckoning — Saturn, Rahu and Ketu in nine houses of twelve, Jupiter in "
        "seven — so several 'challenging' lines is the ordinary shape of this "
        "table and NOT a signal to write a dire reading. Weigh them, do not "
        "simply tally them:"
    ]
    for g in gochar_impacts:
        retro = " (retrograde)" if g.retrograde else ""
        gochar_lines.append(
            f"- {g.planet}{retro}: {g.sign} — natal house {g.house_from_lagna} from Lagna, "
            f"house {g.house_from_moon} from natal Moon. Favourability: {g.favorability}."
        )
    return (
        f"{today_anchor()}\n"
        f"{window_line}"
        f"{name_line}\n"
        f"Birth date: {details.birth_date}\n"
        f"Birth time: {details.birth_time} (local time)\n"
        f"Birth place: {details.birth_place}\n"
        f"\n"
        f"--- NATAL CHART ---\n"
        f"{format_for_prompt(natal)}\n"
        f"\n"
        f"--- CURRENT TRANSITS (start of window) ---\n"
        f"{format_transit_for_prompt(transit)}\n"
        f"\n"
        f"--- VEDIC FLAGS ---\n"
        f"{format_flags_for_prompt(flags)}\n"
        f"\n"
        f"--- GOCHAR IMPACTS ---\n"
        + "\n".join(gochar_lines) + "\n"
        f"\n"
        f"--- KEY TRANSIT EVENTS IN WINDOW ---\n"
        f"{format_events_for_prompt(events)}\n"
    )


def _format_numerology_for_prompt(reading) -> str:
    """Compact numerology summary for the /ask context block.

    Only surfaces the numbers + their names — the LLM's chart-based
    reasoning is still primary. This just lets it cross-reference when
    a user asks a numerology-flavoured follow-up.
    """
    # The name-derived numbers follow the reading's own letter table (#167),
    # so the label must come from the reading rather than being pinned.
    system_label = {"chaldean": "Chaldean"}.get(
        str(getattr(reading, "system", "") or "").lower()
    )
    name_number_line = (
        f"Name Number ({system_label}): {reading.name_number}"
        if system_label else f"Name Number: {reading.name_number}"
    )
    # The date-derived numbers are always valid. The name-derived four are
    # only valid if the name could be scored at all (#197) — for a saved
    # chart whose name is in Devanagari or any non-Latin script they are all
    # 0, and 0 is not a result, it is the absence of one. /ask takes the name
    # off the saved chart rather than a form, so unlike /numerology it can
    # reach that state, and it used to hand those zeros to the model as fact.
    parts = [
        f"Life Path: {reading.life_path} ({reading.life_path_meaning[:80]}…)"
        if reading.life_path_meaning else f"Life Path: {reading.life_path}",
        f"Birthday: {reading.birthday}",
    ]
    if getattr(reading, "name_scoreable", True):
        parts += [
            f"Destiny (Expression): {reading.destiny}",
            f"Soul Urge: {reading.soul_urge}",
            f"Personality: {reading.personality}",
            name_number_line,
        ]
    else:
        parts.append(
            "Name-derived numbers (Destiny, Soul Urge, Personality, Name "
            "Number): NOT AVAILABLE — the saved name is not written in the "
            "Latin alphabet, and these letter values are defined only over "
            "A-Z. Do not invent them, do not transliterate the name to "
            "produce them, and do not treat their absence as a result. The "
            "date-derived numbers above are unaffected and can be used."
        )
    parts.append(f"Personal Year: {reading.personal_year}")
    if reading.karmic_debt_numbers:
        parts.append(f"Karmic Debt numbers present: {', '.join(str(k) for k in reading.karmic_debt_numbers)}")
    parts.append("Framework note: these are modern-Western (Chaldean) constructs, not classical Vedic Jyotish.")
    return "\n".join(parts)


def _format_partner_chart_for_prompt(partner_chart) -> str:
    """Compact partner-chart summary for the /ask matching-context block."""
    return format_for_prompt(partner_chart)


def format_guna_milan_for_prompt(guna, pair_label: str | None = None) -> str:
    """Render a computed GunaMilan for the /ask matching block.

    Why this exists: `/matching` computed a full Ashtakoota analysis, showed it
    to the user, and then threw it away the moment they clicked Ask. The LLM
    received two raw charts and re-derived compatibility from planets alone,
    with none of the sourced koota scoring behind it — so the page and the
    answer could disagree about the same couple.

    The dosha objects are rendered with their parihāras BECAUSE the arithmetic
    is counter-intuitive and the model will otherwise "helpfully" correct it: a
    cancelled Bhakoot still scores 0, and no mitigation ever adds points. Both
    facts are stated inline so the prose cannot contradict the page.
    """
    lines = []
    if pair_label:
        # Name the couple inside the block. The seeker is not necessarily one
        # of them — they may have run a match for someone else — so an unlabelled
        # table of numbers invites the model to attribute them to whoever is
        # asking. Stating it removes the guess.
        lines.append(f"This is the Guna Milan for {pair_label}.")
    lines += [
        f"Total: {guna.total_awarded:g} / {guna.total_max} — "
        f"{guna.overall_verdict_label}",
        "Koota breakdown:",
    ]
    lines += [f"  - {k.name} ({k.sanskrit}): {k.awarded:g}/{k.max_points} — {k.note}"
              for k in guna.kootas]
    lines.append(
        f"Mangal Dosh: {'compatible' if guna.mangal_dosh_compatible else 'needs review'}"
        f" — {guna.mangal_dosh_note}"
    )

    bd = guna.bhakoot_dosha
    if bd.present:
        lines.append(f"Bhakoot dosha: {bd.name} — "
                     f"{'cancelled' if bd.cancelled else 'NOT cancelled'}")
        lines += [f"  parihara applying: {p}" for p in bd.pariharas]
        lines += [f"  not evaluated: {u}" for u in bd.unevaluated]
        if bd.cancelled:
            lines.append("  NOTE: a cancellation removes the dosha but does NOT add "
                         "points. The Bhakoot score above is already final.")
        if not bd.nadi_shuddha:
            lines.append("  NOTE: the tradition requires clean Nadi regardless of any "
                         "Bhakoot cancellation, and Nadi is not clean here.")

    nd = guna.nadi_dosha
    if nd.present:
        sev = "gravest form" if nd.grave else ("reduced" if nd.alpa else "present")
        lines.append(f"Nadi dosha: {nd.nadi} Nadi — {sev}")
        lines += [f"  mitigation: {m}" for m in nd.mitigations]
        # Fed the same way as `bd.unevaluated` above. The overlay names the
        # regional/community exemptions; without this line the model is told
        # they exist and is never shown what /matching says about them (#397).
        lines += [f"  not evaluated: {u}" for u in nd.unevaluated]
        # SCOPED ON `grave`, the same way `matching.py`'s note and both overlays
        # are. QA round 2 found this was the FOURTH surface and the only one the
        # scoping fix missed -- and it is a surface that fix created: on main the
        # NOTE made no exemption claim at all. So a Madhya couple's model context
        # carried, directly under their own "gravest form" line, a flat statement
        # that exemptions exist and are not applied here, with nothing saying
        # they are excluded from them. That is BUG-1's exact shape, one surface
        # over, and the commit body claimed "every surface".
        #
        # `nd.note` -- the one place the scoped sentence already lived -- is
        # deliberately NOT rendered here, and that is why this line has to carry
        # the scope itself rather than deferring to it.
        lines.append(
            "  NOTE: Nadi gains no points from any mitigation, and is not among "
            "the Bhakoot parihāras. " + (
                "The regional and community exemptions the text records do not "
                "extend to the Madhya Nadi, so none applies to this pair."
                if nd.grave else
                "Regional/community exemptions exist in the text, outside the "
                "Madhya Nadi, and are not applied here."))

    return "\n".join(lines)


def generate_ask_answer(
    chart: Chart,
    dasha: DashaState | None,
    flags: VedicFlags | None,
    question: str,
    category: str,
    prompt_path: Path,
    lang: str = "en",
    numerology_reading=None,
    partner_chart: Chart | None = None,
    partner_label: str = "partner",
    guna_milan=None,
    guna_pair_label: str | None = None,
    overlay_path: Path | None = None,
    transit_moment: datetime | None = None,
) -> str:
    """Personalised free-form Q&A grounded in the seeker's chart.

    Provides chart + current dasha + flags as context so the LLM can
    ground its answer in the actual placements rather than generic
    planetary meanings. Question and category come from the user form.

    Optional context sources (each rendered as its own block when provided):
      - `numerology_reading` — NumerologyReading. Enables numerology-flavoured
        follow-ups from /numerology (a user asking "what does my Life Path
        say about career?" gets an answer that actually references their
        numbers, not just their chart).
      - `partner_chart` + `partner_label` — Chart of the second person in a
        Kundli match. Enables "is this a good match for career alignment?"
        style follow-ups from /matching that need BOTH charts.

    Always carries the slow-planet transit block (`ask_transit`, #402).
    """
    chart_block = format_for_prompt(chart)
    dasha_block = format_dasha_for_prompt(dasha) if dasha else "(no dasha state)"
    flags_block = format_flags_for_prompt(flags) if flags else ""

    optional_blocks = ""
    if numerology_reading is not None:
        optional_blocks += (
            f"--- SEEKER'S NUMEROLOGY (modern Chaldean, NOT classical Jyotish — cross-reference only) ---\n"
            f"{_format_numerology_for_prompt(numerology_reading)}\n\n"
        )
    if partner_chart is not None:
        optional_blocks += (
            f"--- {partner_label.upper()}'S NATAL CHART ---\n"
            f"{_format_partner_chart_for_prompt(partner_chart)}\n\n"
        )
    if guna_milan is not None:
        optional_blocks += (
            f"--- ASHTAKOOTA COMPATIBILITY (already computed — quote these numbers, "
            f"do NOT recompute or estimate them) ---\n"
            f"{format_guna_milan_for_prompt(guna_milan, guna_pair_label)}\n\n"
        )

    # The route passes the SAME moment it keyed the cache on (#402); None means
    # "today", which is what GET's key derivation uses too.
    transit_block = format_ask_transit(chart, transit_moment or ask_transit_moment())

    user_message = (
        f"{today_anchor()}\n\n"
        f"--- SEEKER'S NATAL CHART ---\n{chart_block}\n\n"
        f"--- CURRENT DASHA ---\n{dasha_block}\n\n"
        f"{('--- VEDIC FLAGS ---' + chr(10) + flags_block + chr(10) + chr(10)) if flags_block else ''}"
        f"{optional_blocks}"
        f"{transit_block}"
        f"{_ask_remedy_block(question, dasha)}"
        f"--- QUESTION ---\n"
        f"Category hint: {category}\n"
        f"Question: {question.strip()}\n"
    )
    content = providers.chat(messages=[
        {"role": "system", "content": _system_prompt(prompt_path, lang, overlay_path)},
        {"role": "user", "content": user_message},
    ], route="ask")
    return _guard_ask_answer(content.strip(), question, flags)


#: A question about remedies, in the scripts and spellings seekers use.
_REMEDY_QUESTION = re.compile(
    r"\bremed(?:y|ies)\b|\bmantras?\b|\bup(?:ay|aay|aya|ai|aye)\b|\btotk[ae]\b|\bp(?:u|oo)ja\b|\bgem(?:s|stones?)?\b|\bstones?\b"
    r"|\bratna?\b|\bpariha?a?ram?\b|\bpacify\b|उपाय|उपाए|मंत्र|मन्त्र|पूजा|रत्न|टोटक|परिहार"
    r"|பரிகார|పరిహార|ಪರಿಹಾರ|പരിഹാര|প্রতিকার|ઉપાય|ਉਪਾ", re.I)
_SATURN_QUESTION = re.compile(r"\bsaturn\b|\bs(?:h)?ani\b|\bsat[iy]\b|शनि|साती|சனி|శని|ಶನಿ|ശനി|শনি|શનિ|ਸ਼ਨੀ", re.I)


def _ask_remedy_block(question: str, dasha: DashaState | None) -> str:
    """What the sources hold for the two planets whose period it is, only when the question asks about remedies."""
    if dasha is None or not _REMEDY_QUESTION.search(question or ""):
        return ""
    block = remedy_rules([dasha.antardasha.lord, dasha.mahadasha.lord])
    return f"{block}\n\n" if block else ""


def _guard_ask_answer(answer: str, question: str, flags: VedicFlags | None) -> str:
    """The answer without a Sade Sati the chart is not in, or the words of a mantra (reading_guard).

    Somebody who asks about Saturn or Sade Sati needs the "no, you are not in it", so that answer is left whole. An answer that
    would be left with too little to read is left whole as well: this route has no second try.
    """
    asked = _SATURN_QUESTION.search(question or "") or reading_guard.SADE_SATI.search(question or "")
    guarded = answer
    if flags is not None and not flags.sade_sati and not asked:
        guarded = reading_guard.without_sade_sati(guarded, "ask")
    guarded = reading_guard.without_mantra_words(guarded, "ask")
    guarded = ask_guard.without_planet_names(guarded, question)
    guarded = ask_guard.without_exact_dates(guarded)
    guarded = ask_guard.without_dasha_effect_claims(guarded)
    ask_guard.warn_if_language_differs(question, guarded)
    return guarded if len(guarded) >= 100 else answer


class NoReadingLeft(RuntimeError):
    """Twice, too little of a dasha reading was about its meaning. The page shows the chart facts alone and nothing is saved."""


#: Below this a part says nothing worth a reader's time. A reading needs three of its five parts above it.
_ENOUGH_OF_A_PART = 120
_OWN_REMEDIES = re.compile(r"remed|उपाय|उपचार|निवारण|परिहार|समाधान", re.I)


def _meaning_of_each_part(text: str, dasha: DashaState) -> list[str]:
    """The model's words for the five parts, without what only the site may say (`dasha_facts`), and without its remedies, a mantra,
    a stone, or Sade Sati, which this page never checks. Empty when the model did not write the five parts: nothing says which is which.
    """
    bodies = [body for title, body in parse_sectioned_reading(text) if not _OWN_REMEDIES.search(title)][:PARTS]
    if len(bodies) < PARTS:
        return []
    kept, dropped = [], 0
    for part, body in enumerate(bodies):
        body = reading_guard.without_mantras_or_gems(reading_guard.without_sade_sati(body, "dasha"), "dasha")
        body, n = reading_guard.drop_sentences(
            body, lambda line, part=part: any(says_a_chart_fact(s, dasha, part) for s in reading_guard.sentences(line)))
        kept.append(body)
        dropped += n
    if dropped:
        _log.warning("reading guard: %d sentence(s) taken out, rule=says_a_chart_fact route=dasha", dropped)
    return kept


def generate_dasha_deep_dive(
    chart: Chart,
    dasha: DashaState,
    prompt_path: Path,
    lang: str = "en",
) -> str:
    """What the seeker's CURRENT (Maha + Antar) pair means for them: five `## ` parts, to stand under `dasha_facts.page_facts`.

    The model is given the facts the page prints and writes their meaning. It sees no more of the chart than that.
    """
    messages = [
        {"role": "system", "content": _system_prompt(prompt_path, lang)},
        {"role": "user", "content": f"{today_anchor()}\n\n{facts_for_prompt(chart, dasha)}\n"},
    ]

    def enough(parts: list[str]) -> int:
        return sum(len(body) >= _ENOUGH_OF_A_PART for body in parts)

    best: list[str] = []
    for _ in range(2):
        # Only the larger model writes this one (`providers._LARGER_MODEL_ONLY`), so it waits for that model's minute to refill.
        parts = _meaning_of_each_part(providers.chat(messages=messages, route="dasha", max_wait_s=20).strip(), dasha)
        if enough(parts) >= enough(best):
            best = parts
        if enough(best) == PARTS:
            break
        # A part that states the chart instead of its meaning is asked for once more. The better of the two is kept.
        _log.warning("dasha reading: %d of %d parts left (lang=%s)", enough(best), PARTS, lang)
    if enough(best) < 3:
        raise NoReadingLeft("the dasha reading held too little of its own twice")
    return "\n\n".join(f"## {n}\n{body}" for n, body in enumerate(best, 1))


# 12 rashis in canonical order, each described with the classical facts
# (English + Sanskrit name, ruling planet/Swami, element/Tattva, quality/Guna)
# The per-rashi OPENING STYLE HINT that used to ride along here was removed on
# 2026-11-09; see the note where _OPENING_MOVES stood.
# --- The day's SHAPE, rotated per (date, rashi) (#513) -----------------------
#
# The (now removed) `opening_style` varied across the twelve and was CONSTANT across
# days. The output format was the same: four paragraphs, in one fixed order, with
# work-and-money second and a closing instruction fourth. Both were written to
# stop the twelve converging with each other on one page, and both succeeded at
# that -- while creating the other convergence nobody was measuring, the one a
# daily reader actually experiences.
#
# What it produced, measured over 252 readings / 21 days of published blobs:
#
#   exactly 4 paragraphs .................. 90.9%
#   a sentence starting "Take a ..." ...... 70%
#   "At work ..." ......................... 45%
#   "Hold off ..." ........................ 43%
#   "A modest ..." ........................ 32%
#   "Family conversations ..." ............ 23%
#
# And on the owner's own two consecutive emails, ALL FOUR paragraphs opened
# with the same frame -- "You stride out" / "You step out", "At work, the
# spark" / "At work, the pulse", "Family conversations flow" / "Family talks
# flow", "Take a moment" / "Take a short walk" -- while sharing only 5.2% of
# their 3-grams. 95% of the words new, 100% of the scaffolding identical. A
# reader perceives the frame, not the vocabulary.
#
# So both axes now rotate on (date, rashi) instead of on rashi alone:
#
#   index = (date ordinal + rashi index) % len(pool)
#
# On any one day the twelve get twelve different entries, because the rashi
# index differs -- the original anti-convergence property, preserved. Across
# days one rashi walks the whole pool, because the ordinal advances. Pool sizes
# are coprime-ish with 12 and with each other so the (shape, move) PAIR does
# not repeat on a 12-day cycle (the 11 opening moves it paired with were removed
# 2026-11-09; the 7 shapes still rotate per date and rashi) before a
# rashi sees the same combination again.
#
# Costs nothing: these replace text that was already in the prompt. The shapes
# are shorter than the fixed four-paragraph spec they displace.

_RASHIFAL_SHAPES: tuple[str, ...] = (
    "Four short paragraphs: the day's feeling, then work and money, then "
    "people, then one concrete thing to do.",
    "Three paragraphs. Lead with PEOPLE in general -- how the day treats "
    "conversations and the household, never who those people are -- then "
    "work, then close on a single action. Do not mention money at all today.",
    "Three paragraphs, no closing instruction. Open on the day's central "
    "tension, develop it, and end on an observation rather than advice. Let "
    "the reader draw the action themselves.",
    "Four paragraphs, but lead with the ONE thing to do today and spend the "
    "rest of the reading explaining why the day suits it.",
    "Two longer paragraphs. First the shape of the day across work and "
    "home together; second what that asks of the reader. No list-like "
    "progression through life areas.",
    "Three paragraphs organised by TIME rather than by life area -- how the "
    "day starts, how it turns, how it ends -- with no clock time and no "
    "named window anywhere in it.",
    "Four paragraphs, and make the SECOND one about rest, health or the "
    "body rather than about work. Keep work to a brief mention.",
)

# _OPENING_MOVES was removed on 2026-11-09 at the owner's request ("Don't map
# any fixed lines for the opening"), together with each rashi's fixed
# `opening_style`. Both were assigned openings: the rotating move told the
# model HOW to begin and the per-rashi hint told it in WHAT CHARACTER, and
# between them they produced invented scenes ("You left the kitchen
# conversation with your sister hanging") and openings the owner found hard to
# follow. The model now opens in its own words from what is most true about
# today for this rashi. What still keeps the twelve from converging: the banned
# opening phrases in the prompt, "Do not open two readings the same way", and
# the rotating SHAPE above. The publish gate's `opening_repeats` cross-day check
# is LOGGED, NOT FATAL, and English only (publish_rashifal.opening_notes: its
# firing rate is unmeasured, so a fatal version could drop whole days to the
# Groq fallback). So nothing now REFUSES a rashi that opens the way it did
# yesterday -- the protection #513 relied on is weaker than it was. The job log
# carries the count; making the check fatal is a decision for once that count
# is a number.


def _rotation_index(today_iso: str, rashi_index: int, pool: int) -> int:
    """Pick from a pool so it varies by DAY and across the twelve on one day.

    A bad date is not worth failing a generation over -- it falls back to the
    rashi index, which still differs across the twelve and merely stops
    rotating. Never raises.
    """
    try:
        ordinal = _date.fromisoformat(today_iso).toordinal()
    except Exception:  # noqa: BLE001 - see docstring
        ordinal = 0
    return (ordinal + rashi_index) % pool


_RASHI_ANCHORS: tuple[dict[str, str], ...] = (
    {"en": "Aries",       "sa": "Mesha",       "lord": "Mars",    "element": "Fire",  "quality": "Movable"},
    {"en": "Taurus",      "sa": "Vrishabha",   "lord": "Venus",   "element": "Earth", "quality": "Fixed"},
    {"en": "Gemini",      "sa": "Mithuna",     "lord": "Mercury", "element": "Air",   "quality": "Dual"},
    {"en": "Cancer",      "sa": "Karka",       "lord": "Moon",    "element": "Water", "quality": "Movable"},
    {"en": "Leo",         "sa": "Simha",       "lord": "Sun",     "element": "Fire",  "quality": "Fixed"},
    {"en": "Virgo",       "sa": "Kanya",       "lord": "Mercury", "element": "Earth", "quality": "Dual"},
    {"en": "Libra",       "sa": "Tula",        "lord": "Venus",   "element": "Air",   "quality": "Movable"},
    {"en": "Scorpio",     "sa": "Vrishchika",  "lord": "Mars",    "element": "Water", "quality": "Fixed"},
    {"en": "Sagittarius", "sa": "Dhanu",       "lord": "Jupiter", "element": "Fire",  "quality": "Dual"},
    {"en": "Capricorn",   "sa": "Makara",      "lord": "Saturn",  "element": "Earth", "quality": "Movable"},
    {"en": "Aquarius",    "sa": "Kumbha",      "lord": "Saturn",  "element": "Air",   "quality": "Fixed"},
    {"en": "Pisces",      "sa": "Meena",       "lord": "Jupiter", "element": "Water", "quality": "Dual"},
)


# What each weekday lord signifies, VERBATIM from knowledge/grahas.md's karaka
# table (owner, 2026-11-09: "ensure nothing is cooked up but grounded in
# astrology rules"). The prompt's old weekday table had drifted from it --
# "rest" for the Moon, "competition, disputes" for Mars, "expansion,
# generosity" for Jupiter, "structure, reflection" for Saturn appear nowhere in
# the corpus. The model now gets the corpus line and nothing else.
_DAY_LORD_SIGNIFIES: dict[str, str] = {
    "Sun": "soul (atma), authority, father, health, government",
    "Moon": "mind (manas), mother, emotions, home, water",
    "Mars": "strength, courage, siblings, land, warriors",
    "Mercury": "speech, intellect, communication, trade, education",
    "Jupiter": "knowledge, happiness, children, wisdom, wealth, guru",
    "Venus": "potency, marriage, love, luxury, arts, vehicles",
    "Saturn": "grief, longevity, service, discipline, delays",
}

#: Raman's lunar days "unsuitable for undertaking any auspicious work": the 4th,
#: 6th, 8th, 12th and 14th of either half, plus full and new moon (Muhurtha Ch.
#: II line 802; Panchanga Suddhi line 1329 -- knowledge/vedic_reference.md
#: §29.8). The ONLY tithi claim the rashifal is now given; the popular per-tithi
#: characters (chart._TITHI_SIGNIFICANCE, "quiet resets" and the like) stay on
#: /panchang, labelled, and no longer reach the reading.
_RAMAN_AVOID_TITHI_DAYS = frozenset({4, 6, 8, 12, 14})


def _tithi_is_raman_avoid(tithi_index: int) -> bool:
    return tithi_index in (14, 29) or (tithi_index % 15) + 1 in _RAMAN_AVOID_TITHI_DAYS


def _build_rashifal_day_signals(
    transit: TransitSnapshot,
    today_iso: str,
    lang: str,
    panchang: DailyPanchang | None,
    festival: dict | None,
) -> list[str]:
    """Compute the day-varying context block shared across all 12 per-rashi calls."""
    moon = next((p for p in transit.planets if p.name == "Moon"), None)
    # Rahu/Ketu are ALWAYS retrograde in Vedic convention — filter them out
    # so we only surface newsworthy retrogrades (Merc/Ven/Mars/Jup/Sat).
    retrogrades = [p.name for p in transit.planets
                    if p.retrograde and p.name not in ("Rahu", "Ketu")]

    # Uses the CALLER'S today_iso, not today_anchor(), on purpose (#192). The
    # transits and panchang in this same block were computed for that exact
    # date, so the prompt must name it or the reading would describe one day's
    # sky under another day's heading. today_anchor() derives its own date and
    # would desync here — it is for the builders that had no date at all.
    #
    # The instruction half is shared with today_anchor() because a bare date
    # reads as data; the model needs telling it supersedes its training prior.
    signals: list[str] = [
        f"Today's date: {today_iso}. Treat this as the present moment. "
        f"Do not rely on your training cutoff to decide what year it is — "
        f"this date is authoritative, and any year you infer from your own "
        f"priors is wrong."
    ]
    if panchang:
        lord_sig = _DAY_LORD_SIGNIFIES.get(panchang.day_lord, "")
        signals.append(
            f"Weekday: {panchang.weekday}, whose lord is {panchang.day_lord} (the "
            f"weekday is counted from its lord, Rao §1.3.11)."
            + (f" {panchang.day_lord}'s significations (grahas.md): {lord_sig}." if lord_sig else "")
        )
        avoid = _tithi_is_raman_avoid(panchang.tithi_index)
        signals.append(
            f"Today's tithi: {panchang.tithi_paksha} Paksha, {panchang.tithi_name}. "
            + ("Raman lists this lunar day as unsuitable for starting auspicious work "
               "(Muhurtha Ch. II; Panchanga Suddhi). Mention it only if the reading is "
               "already about beginning something important, such as a ceremony; most "
               "readings should leave it out. It is not advice about ordinary work."
               if avoid else
               "Raman gives this lunar day no caution. Give it no character of its own, and "
               "do not advise finishing old work or putting off new work.")
        )
        # Named, never clocked — see format_day_windows_for_rashifal. This
        # replaces times the model used to invent outright: the prompt itself
        # asked for a "time window" and offered "avoid hot debates after 4 pm"
        # as the example, so every clock time in every rashifal we have ever
        # shipped was fabricated. Reuses the panchang already computed above.
        signals.append(format_day_windows_for_rashifal(panchang, lang))
    if moon:
        signals.append(
            f"Moon today: {moon.rashi} in {moon.nakshatra} nakshatra. Name it at "
            f"most; give it no qualities of its own."
        )
    if retrogrades:
        signals.append(
            f"Planets currently retrograde: {', '.join(retrogrades)}. Classical "
            f"rule (grahas.md §13): a retrograde planet is STRONGER and its "
            f"significations play out with more intensity. Never write it as "
            f"weakness, delay or a 'second look' -- that reading is Western, not Vedic."
        )
    if festival:
        fname = festival.get(f"name_{lang}") or festival.get("name_en", "festival")
        fnote = festival.get(f"note_{lang}") or festival.get("note_en", "")
        signals.append(f"Today is {fname} — {fnote} Weave this in if it fits.")
    return signals


# Slug → canonical rashi index map. Accepts both English and Sanskrit
# spellings so URLs like /rashifal/aries and /rashifal/mesha both resolve.
RASHI_SLUG_TO_INDEX: dict[str, int] = {
    "aries": 0,       "mesha": 0,
    "taurus": 1,      "vrishabha": 1,   "vrish": 1,   "vrishab": 1,
    "gemini": 2,      "mithuna": 2,     "mithun": 2,
    "cancer": 3,      "karka": 3,       "kark": 3,
    "leo": 4,         "simha": 4,       "sinh": 4,
    "virgo": 5,       "kanya": 5,
    "libra": 6,       "tula": 6,
    "scorpio": 7,     "vrishchika": 7,  "vrischika": 7,
    "sagittarius": 8, "dhanu": 8,
    "capricorn": 9,   "makara": 9,      "makar": 9,
    "aquarius": 10,   "kumbha": 10,     "kumbh": 10,
    "pisces": 11,     "meena": 11,      "min": 11,
}

# Canonical URL slug for each rashi (lowercase English) — use in sitemap
# and hreflang building.  Index 0..11 = Mesha..Meena in classical order.
RASHI_CANONICAL_SLUGS: tuple[str, ...] = (
    "aries", "taurus", "gemini", "cancer", "leo", "virgo",
    "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces",
)


def generate_rashifal_for_rashi(
    rashi_index: int,
    transit: TransitSnapshot,
    today_iso: str,
    prompt_path: Path,
    lang: str = "en",
    panchang: DailyPanchang | None = None,
    festival: dict | None = None,
) -> str:
    """Generate today's reading for ONE specific rashi.

    Fires exactly one LLM call using the per-rashi anchor + opening-style
    hint. Used by the on-demand flip-card flow (/rashifal/{rashi}) — the
    landing page renders 12 flip cards without any LLM traffic; when a
    user clicks a card, this fires the single call for that rashi and
    the result is cached for the rest of the day.

    Contrast with generate_rashifal() which fires all 12 in parallel — that
    path is kept for the email cron where all 12 must be pre-generated for
    a single subscriber blast.
    """
    if not 0 <= rashi_index < 12:
        raise ValueError(f"rashi_index must be in 0..11, got {rashi_index}")
    day_signals = _build_rashifal_day_signals(transit, today_iso, lang, panchang, festival)
    day_signals_block = "\n".join(f"- {s}" for s in day_signals)
    transit_block = format_transit_for_prompt(transit)
    return _generate_rashifal_single(
        _RASHI_ANCHORS[rashi_index], day_signals_block, transit_block, prompt_path, lang,
        shape=_RASHIFAL_SHAPES[_rotation_index(today_iso, rashi_index,
                                               len(_RASHIFAL_SHAPES))],
        gochara_block=_gochara_block(rashi_index, transit),
    )


_HOUSE_ORD = {1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th",
              7: "7th", 8: "8th", 9: "9th", 10: "10th", 11: "11th", 12: "12th"}


def _transit_day_iso(transit: "TransitSnapshot") -> str:
    """The IST day a snapshot is for, "" if it carries no moment. Never raises."""
    try:
        return transit.moment.astimezone(ZoneInfo("Asia/Kolkata")).date().isoformat()
    except Exception:  # noqa: BLE001 - a missing date only drops the day's rotation
        return ""


@functools.lru_cache(maxsize=8)
def _previous_day_transit(moment: datetime, lagna_rashi: str) -> "TransitSnapshot | None":
    """The same snapshot one day earlier (same pinned clock time). None on any error.

    Cached by moment: the twelve rashis of one day share it.
    """
    try:
        from types import SimpleNamespace

        from astro_ai.chart import compute_transit_snapshot
        return compute_transit_snapshot(SimpleNamespace(lagna_rashi=lagna_rashi),
                                        when=moment - timedelta(days=1))
    except Exception:  # noqa: BLE001 - a missing comparison must not fail the call
        return None


def _day_change_block(rashi_index: int, transit: "TransitSnapshot") -> str:
    """WHAT CHANGED SINCE YESTERDAY for one rashi, as prompt text. "" if unavailable.

    Why (owner, 2026-12-22: "daily I get similar rashifal"): the gochara block
    is dominated by the slow grahas, so for Aries on 15-21 Dec 2026 the per-area
    counts, the tone and the remedy were IDENTICAL for seven days running; only
    the Moon moved, every two or three days. The model was handed the same facts
    daily and asked to sound different, so it re-worded one reading. This block
    tells it which verdicts actually moved overnight -- the same Raman table
    (vedic_reference.md §2A), applied to yesterday's positions -- so the reading
    leads with the change and treats the unchanged weather as already known.
    It asserts nothing new: every line is a verdict the gochara block already
    gives, compared across two days.
    """
    try:
        prev = _previous_day_transit(transit.moment, transit.natal_lagna_rashi)
        if prev is None:
            return ""
        now_g = {e["planet"]: e for e in gochara_for_rashi(rashi_index, transit)}
        old_g = {e["planet"]: e for e in gochara_for_rashi(rashi_index, prev)}
        if not now_g or not old_g:
            return ""
        moved = []
        for planet, e in now_g.items():
            o = old_g.get(planet)
            # A house change with the SAME verdict (Sun 8th -> 9th, both
            # challenging) changes nothing the reading may say: not a lead.
            if o and o["house"] != e["house"] and o["verdict"] != e["verdict"]:
                moved.append(
                    f"{planet}: {_HOUSE_ORD[o['house']]} ({o['verdict']}) yesterday, "
                    f"{_HOUSE_ORD[e['house']]} ({e['verdict']}) today")
        now_a = {a["area"]: a for a in (chart_area_ratings(rashi_index, transit) or [])}
        old_a = {a["area"]: a for a in (chart_area_ratings(rashi_index, prev) or [])}
        areas = [f"{k} {old_a[k]['favourable']}/{old_a[k]['total']} -> "
                 f"{a['favourable']}/{a['total']}"
                 for k, a in now_a.items()
                 if k in old_a and old_a[k]["favourable"] != a["favourable"]]
    except Exception:  # noqa: BLE001 - a missing comparison must not fail the call
        return ""
    if moved:
        head = ("- WHAT CHANGED SINCE YESTERDAY (this reader read yesterday's reading; "
                "LEAD with this change, and mention the unchanged weather briefly at most):\n"
                + "".join(f"  {m}\n" for m in moved))
        if areas:
            head += f"  Per-area counts that moved: {', '.join(areas)}.\n"
        return head
    return ("- WHAT CHANGED SINCE YESTERDAY: no graha's verdict changed overnight, so every "
            "verdict above is the same as yesterday's and this reader has already been "
            "told it. Do NOT re-tell it. Build today's reading on what IS new today: the "
            "weekday and the lunar day in TODAY'S SKY SIGNALS, and give it a different "
            "lead from yesterday's.\n")


def _day_tilt(favourable: int) -> str:
    """Which of the four tones a count of favourable grahas gets. One definition,
    so "the same as yesterday" and the tone sentence cannot disagree."""
    if favourable >= 6:
        return "good"
    if favourable >= 4:
        return "mixed, tilted favourable"
    return "mixed, tilted difficult" if favourable >= 2 else "hard"


def _same_verdict_block(rashi_index: int, transit: "TransitSnapshot") -> str:
    """Which lines' evidence is what it was yesterday, as prompt text. "" if none.

    With new advice in hand the readings still opened every line on yesterday's
    verdict ("support is low", "a hard day"): in the first blind test those were
    nearly all of what still repeated (2026-12-30: 4.5 messages a day in English,
    3.8 in Hindi). An unchanged verdict is true and is not news, so the line goes
    straight to what to do. The panel beside the reading still prints the counts.
    """
    try:
        prev = _previous_day_transit(transit.moment, transit.natal_lagna_rashi)
        if prev is None:
            return ""

        def counts(tr):
            return {g["area"]: g["favourable"] for g in
                    (chart_area_ratings(rashi_index, tr) or []) + chart_reader_groups(rashi_index, tr)}
        now, old = counts(transit), counts(prev)
        same = [k for k in now if now[k] == old.get(k)]
    except Exception:  # noqa: BLE001 - a missing comparison must not fail the call
        return ""
    if not same:
        return ""
    names = ["In a relationship, Married, Single and looking to marry" if k == "Relationships"
             else k for k in same]
    return (f"- SAME EVIDENCE AS YESTERDAY for: {', '.join(names)}. The reader knows that verdict, "
            f"so leave it out of these lines AND the paragraphs (\"strength is low\", \"work goes "
            f"well\", \"home is uneven\"). Go straight to one thing to do that fits it.\n")


def _same_tilt(rashi_index: int, transit: "TransitSnapshot", favourable: int) -> bool:
    """Whether yesterday got the same one of the four tones. False if unknown."""
    try:
        prev = _previous_day_transit(transit.moment, transit.natal_lagna_rashi)
        if prev is None:
            return False
        was = sum(e["verdict"] == "favourable" for e in gochara_for_rashi(rashi_index, prev))
        return _day_tilt(was) == _day_tilt(favourable)
    except Exception:  # noqa: BLE001 - a missing comparison must not fail the call
        return False


def _moon_result_line(entries: list[dict]) -> str:
    """The Moon's classical per-house result for today, as one prompt line.

    "" when the Moon is absent from the entries or the knowledge table cannot be
    read — the line is dropped and the reading goes out without it. A reading
    must never fail over the line that enriches it.

    WHY THIS LINE. Everything else in this block moves a few times a year, so
    twelve readings came out of a set of facts that barely changed: for Aries
    over 15-21 Dec 2026 the area counts, the tone and the remedy were identical
    for seven days running, and subscribers were reading the same day twelve
    times. The Moon crosses a house in about 2¼ days, and Raman gives her a
    result per house (§2A-quinquies) — the classical ingredient that is actually
    daily.

    The text is READ FROM THE KNOWLEDGE FILE, never hard-coded: a copy here
    would be a second source of truth and the two would drift (#399).
    """
    moon = next((e for e in entries if e.get("planet") == "Moon"), None)
    if not moon:
        return ""
    house = moon.get("house")
    try:
        result = knowledge_lookup.moon_gochara_result(house)
    except Exception:  # noqa: BLE001 - a knowledge read must not fail the call
        return ""
    if not result:
        return ""
    ordinal = _HOUSE_ORD.get(house)
    if not ordinal:
        return ""
    return (
        f"- THE MOON TODAY, in the {ordinal} from this rashi "
        f"({moon.get('verdict', 'unknown')}), classically: \"{result}\". "
        f"Lead with the day's quality, drawn from this, unless WHAT CHANGED says otherwise; "
        f"never quote it and never name the planet or the house. It "
        f"is a tendency, never a promise or a warning: forecast no accident, "
        f"illness, payment or gain, and where the SHAPE or the tone rules say "
        f"otherwise, they win.\n"
    )


def _subject_line(entries: list[dict], today_iso: str) -> str:
    """TODAY'S SUBJECT: the part of life the Moon is passing through. "" if unknown.

    The sourcing and the choice that is ours are both in `rashifal_subject`. The
    verdict lines above still say whether the day helps; this says what the
    reading is ABOUT, which nothing did (owner, 2026-12-30).
    """
    moon = next((e for e in entries if e.get("planet") == "Moon"), None)
    subject = rashifal_subject.subject_for((moon or {}).get("house"), today_iso)
    if not subject:
        return ""
    return (
        f"- TODAY'S SUBJECT: {subject} (the Moon's house: Rao §7.2, §25.3). "
        f"Build the paragraphs around it, with one situation the reader can picture, "
        f"offered as an \"if\", and one act that belongs to it. The verdicts above say whether "
        f"it goes easily. Say what suits it, never what will happen or why it is the subject. "
        f"Look at the SHAPE's other concerns through it.\n")


def _gochara_block(rashi_index: int, transit: "TransitSnapshot") -> str:
    """The day's ACTUAL verdict for one rashi, as prompt text. "" if unavailable.

    Until this existed the reading had no idea whether the day was good or bad
    for the reader it was written for. The day signals are universal -- weekday,
    tithi, the Moon's nakshatra, retrogrades -- so twelve readings were written
    from one set of facts, and whether each came out hopeful or cautious was the
    model's mood rather than the sky. A reader was told their day looked
    promising on a day nine of nine grahas transited against them.

    This is Raman's Gochara table (knowledge/vedic_reference.md §2A, Astrology
    for Beginners Ch. XII p.101) applied to today's positions, counted from the
    janma rashi the reading is for. It differs per rashi and moves as the sky
    moves, which is exactly what "how is my day" means classically.

    The counts are reported, never summed into a score. Raman classifies each
    planet-house pair and gives no aggregation rule; the only ordering he states
    is that the slow movers dominate, so that is the only one asserted here.
    """
    try:
        entries = gochara_for_rashi(rashi_index, transit)
    except Exception:  # noqa: BLE001 - a missing verdict must not fail the call
        return ""
    if not entries:
        return ""
    fav = [e for e in entries if e["verdict"] == "favourable"]
    cha = [e for e in entries if e["verdict"] == "challenging"]

    # THE PER-AREA COUNTS THE READER WILL SEE BESIDE THIS READING (#523). They
    # are rendered as fields in the email and on the page, so a reading that
    # says "push your project" on Work 0/3 contradicts a number printed inches
    # away. That contradiction is precisely what makes AstroSage's page
    # untrustworthy -- Family 1/5 sitting beside "the best day of your married
    # life today" -- and it is cheap to avoid: the model is simply told the
    # figures.
    areas = chart_area_ratings(rashi_index, transit)
    areas_line = ""
    if areas:
        shown = ", ".join(f"{a['area']} {a['favourable']}/{a['total']}" for a in areas)
        areas_line = (
            f"- PER-AREA COUNTS SHOWN TO THE READER BESIDE YOUR TEXT: {shown}.\n"
            f"  Your reading must not contradict these. Do not promise a good "
            f"day at work on a low Work count, or trouble at home on a high one. "
            f"Weight the reading toward whichever area is most extreme.\n")
    # THE EIGHT LINES UNDER THE READING (owner, 2026-11-09): one per life area
    # and per reader group, each with the karaka verdicts it must agree with.
    # The three partner lines share the 7th house evidence, so it is listed once.
    lines_block = ""
    try:
        groups = {g["area"]: g for g in (areas or []) + chart_reader_groups(rashi_index, transit)}
    except Exception:  # noqa: BLE001 - a missing group must not fail the call
        groups = {}

    # The IST day the reading is for: the snapshot is pinned to it.
    today_iso = _transit_day_iso(transit)

    def angle(labels):
        said = []
        for label in labels:
            a = rashifal_subject.angle_for(label, rashi_index, today_iso)
            if a:
                said.append(f"{label}: {a[2]}" if len(labels) > 1 else a[2])
        return f"; SPEAK OF {'; '.join(said)}" if said else ""

    def evidence(g):
        sup = ", ".join(f"{k['planet']} ({_HOUSE_ORD[k['house']]})" for k in g["karakas"]
                        if k["verdict"] == "favourable") or "none"
        ag = ", ".join(f"{k['planet']} ({_HOUSE_ORD[k['house']]})" for k in g["karakas"]
                       if k["verdict"] != "favourable") or "none"
        return f"supporting {sup}; against {ag}"
    rows = [(label, groups.get(key)) for label, key in (
        ("Work", "Work"), ("Money", "Money"), ("Health", "Health"), ("Family", "Family"),
        ("In a relationship, Married, Single and looking to marry", "Relationships"),
        ("Students", "Students"))]
    if all(g for _, g in rows):
        lines_block = ("- EVIDENCE FOR THE EIGHT LINES (each line must agree with its own):\n"
                       + "".join(f"  {label}: {evidence(g)}{angle(label.split(', '))}\n"
                                 for label, g in rows)
                       + "  Each line is about what it is told to speak of, in everyday words.\n")
    # The remedy is rendered as its own line, so the prose must not repeat it --
    # the day colour taught that lesson (#514): a duplicate in prose reads as
    # filler and, when invented, contradicts the computed field.
    remedy = chart_remedy(rashi_index, transit)
    remedy_line = ""
    if remedy:
        remedy_line = (
            f"- A REMEDY IS PRINTED SEPARATELY for {remedy['planet']} in the "
            f"{remedy['house_ord']}: \"{remedy['deed']}\". Do NOT restate it, do "
            f"not suggest any other remedy, ritual or object, and never mention "
            f"a gemstone.\n")

    def names(es):
        return ", ".join(f"{e['planet']} ({_HOUSE_ORD[e['house']]})" for e in es) or "none"

    if len(fav) >= 6:
        tone = ("A GENUINELY GOOD DAY for this rashi. Say so plainly and warmly. "
                "Do not hedge it into an ordinary day.")
    elif len(fav) >= 4:
        tone = ("A MIXED DAY, tilted favourable. Name what supports the reader "
                "and what does not.")
    elif len(fav) >= 2:
        tone = ("A MIXED DAY, tilted difficult. Name the difficulty plainly, "
                "then give a way through it.")
    else:
        tone = ("A GENUINELY HARD DAY for this rashi. Do NOT dress it up as "
                "promising. Name it honestly, keep it calm, and make the whole "
                "reading about how to spend such a day well. This is the day a "
                "reader most needs to be told the truth.")
    # Told two days running to "name it honestly", the writer did: "a hard day, and
    # it is fair to say so" on both (trial of 2027-01-01). Once named it is not news.
    if _same_tilt(rashi_index, transit, len(fav)):
        tone = (f"THE DAY IS {_day_tilt(len(fav)).upper()}, AS YESTERDAY, and the reader was told so. Do "
                f"not announce it again. Let it show in what you suggest, and never contradict it.")
    return (
        f"TODAY'S GOCHARA FOR THIS RASHI — the classical transit verdict, counted "
        f"from this janma rashi. THIS IS THE DAY'S ACTUAL WEATHER FOR THIS READER "
        f"AND YOUR READING MUST AGREE WITH IT:\n"
        f"- {len(fav)} of {len(entries)} grahas transit favourably.\n"
        f"- Favourable: {names(fav)}\n"
        f"- Challenging: {names(cha)}\n"
        f"- Saturn, Jupiter and Rahu weigh most (classical); the Moon is the part "
        f"that changes every day.\n"
        f"{areas_line}"
        f"{lines_block}"
        f"{remedy_line}"
        f"{_day_change_block(rashi_index, transit)}"
        f"{_same_verdict_block(rashi_index, transit)}"
        f"{_moon_result_line(entries)}"
        f"{_subject_line(entries, today_iso)}"
        f"- {tone}\n"
        f"Do not name any planet in your prose — describe the qualities, as the "
        f"system prompt requires. This block tells you WHAT IS TRUE, not what to "
        f"say."
    )


def _format_rashifal_message(anchor: dict, day_signals_block: str, transit_block: str,
                             gochara_block: str, shape: str, told: str = "") -> str:
    """The per-rashi USER message, exactly as `chat()` receives it.

    Extracted from `_generate_rashifal_single` so `verify_token_budget` can
    measure the REAL message instead of re-concatenating its parts by hand.
    QA found the hand-written copy omitting the section headers and the closing
    instruction, undercounting the real request by 4.8% -- the same blind spot
    as the row that measured only the system prompt, because a later edit
    confined to these strings would be invisible to the gate.

    SHARED PREFIX FIRST, per-rashi anchor LAST (#212). `day_signals_block` and
    `transit_block` are computed once and are identical across all 12 calls;
    the anchor is the only part that differs. Leading with the anchor meant the
    12 calls diverged at character 29 of the user message, so the ~2.9k
    characters they have in common could never be a cacheable prefix.
    Reordering does not itself send fewer tokens -- it is the precondition for
    any prefix cache to have something to hit.
    """
    return (
        f"TODAY'S SKY SIGNALS (use these to make the reading feel like TODAY):\n"
        f"{day_signals_block}\n"
        f"\n"
        f"Raw planetary positions (background context — do NOT recite):\n"
        f"{transit_block}\n"
        f"\n"
        f"RASHI TO WRITE FOR:\n"
        f"- Name: {anchor['en']} / {anchor['sa']}\n"
        f"- Ruling planet (Swami): {anchor['lord']}\n"
        f"- Element (Tattva): {anchor['element']}\n"
        f"- Quality (Guna): {anchor['quality']}\n"
        f"\n"
        + (f"{gochara_block}\n\n" if gochara_block else "")
        + (f"WHAT THIS SIGN'S READERS HAVE ALREADY READ:\n{told}\n" if told else "")
        + (
        f"THE SHAPE FOR TODAY (overrides the generic structure in the system "
        f"prompt — follow THIS):\n"
        f"{shape}\n"
        f"\n"
        f"Write ONLY the reading for {anchor['en']} / {anchor['sa']}. "
        f"Output must start with `## {anchor['en']} / {anchor['sa']}` then flowing prose. "
        f"Open in your own words with what matters most today for this rashi. "
        f"Do not use any banned opening phrase."
    ))


class WrongLanguage(RuntimeError):
    """A reading came back partly in the other language, twice running."""


#: Said only when the first answer broke the language rule, so it costs nothing on a normal day.
_LANGUAGE_REMINDER = {
    "en": "\n\nWrite every word in English, the eight line labels included. Use no Hindi at all.",
    "hi": "\n\nWrite every word in Hindi, in Devanagari, the eight line labels included. Use no English at all.",
}


def _generate_rashifal_single(
    anchor: dict[str, str],
    day_signals_block: str,
    transit_block: str,
    prompt_path: Path,
    lang: str,
    pace_deadline: float | None = None,
    shape: str = _RASHIFAL_SHAPES[0],
    gochara_block: str = "",
    told: str = "",
) -> str:
    """Generate a single rashi's daily reading — one LLM call, ~200 tokens output.

    Called 12× in parallel by generate_rashifal(). Each call is independent so
    the model can't lazily reuse phrasing across element-groups.

    `pace_deadline` (#475) is the job's absolute pacing deadline from
    providers.pace_deadline(); None = the interactive default wait. This call
    turns it into its own `max_wait_s` the moment before it calls chat(), so the
    allowance shrinks as the job runs. A plain argument, not a ContextVar: this
    runs in a ThreadPoolExecutor worker and context does not propagate into one.

    A reading partly in the other language is asked for once more, then refused
    with `WrongLanguage`: unlike the style rules, it is never served.
    """
    user_message = _format_rashifal_message(
        anchor, day_signals_block, transit_block, gochara_block, shape, told)
    content = providers.chat(messages=[
        {"role": "system", "content": _system_prompt(prompt_path, lang)},
        {"role": "user", "content": user_message},
    ], route="rashifal_single", max_wait_s=providers.pace_wait_budget(pace_deadline))
    reading = _strip_inline_markdown(content.strip())
    if foreign := rashifal_quality.wrong_language(reading, lang):
        _log.warning("rashifal %s is not all in %s (%r): asking once more", anchor["en"], lang, foreign)
        time_left = providers.pace_wait_budget(pace_deadline)
        content = providers.chat(messages=[
            {"role": "system", "content": _system_prompt(prompt_path, lang)},
            {"role": "user", "content": user_message + _LANGUAGE_REMINDER[lang]},
        ], route="rashifal_single", max_wait_s=time_left)
        reading = _strip_inline_markdown(content.strip())
        if foreign := rashifal_quality.wrong_language(reading, lang):
            raise WrongLanguage(f"{anchor['en']} came back partly in another language twice ({foreign!r})")
    _log_rule_violations(reading, anchor["en"], lang)
    return reading


def _log_rule_violations(reading: str, rashi: str, lang: str) -> None:
    """Measure the Groq fallback's output against the prompt's own rules.

    The same checks `scripts/publish_rashifal.py` BLOCKS on, run here where
    they only count. The asymmetry is deliberate and `rashifal_quality`'s
    docstring carries the reasoning: the nightly job publishes 24 readings or
    none, so a refusal there costs nothing, while refusing on this path would
    trade a cosmetic rule break for an outage on the one route in this product
    that has already been silently down for 21 days.

    This closes the half of the gate that was missing. The rules were only ever
    checked where Claude writes; the path that actually served readers for the
    whole measurement window -- 31.0% of them naming a planet the prompt
    forbids -- was checked nowhere at all. Now it is at least COUNTED, which is
    the precondition for deciding whether blocking is worth its cost.

    Never raises, never slows the call by more than a few regex scans over
    ~160 words, and never changes what the reader is served.
    """
    try:
        found = rashifal_quality.check_reading(reading)
        if found["style"]:
            _log.warning(
                "rashifal output rules broken (%s, lang=%s): %s — SERVED anyway; "
                "the nightly job blocks on these, this path measures them",
                rashi, lang, "; ".join(found["style"]))
    except Exception:  # noqa: BLE001 - a linter must never break a reading
        _log.debug("rashifal rule check failed for %s", rashi, exc_info=True)


_MD_BOLD = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", re.S)
_MD_TICKS = re.compile(r"`+")


def _strip_inline_markdown(text: str) -> str:
    """Remove bold markers and backticks the model was told not to emit.

    Belt and braces, and the braces are the load-bearing half. The prompt now
    forbids markdown, but a prompt rule is a request: told not to, the model
    still bolded a term in 1 of 4 Hindi generations. `reading_body` is
    rendered as `{{ reading_body }}` under `whitespace-pre-line` with no
    markdown filter anywhere in the path, so every surviving asterisk is an
    asterisk on the page — and it landed on the Rahu Kaal / Abhijit terms
    specifically, because those are the words the prompt tells it to
    emphasise.

    Deliberately narrow: unwraps `**bold**` / `__bold__` keeping the text,
    and drops backticks. It does NOT touch single asterisks, which could be
    legitimate punctuation, and does not attempt to parse markdown.
    """
    return _MD_TICKS.sub("", _MD_BOLD.sub(r"\2", text))


_RASHIFAL_CONCURRENCY = 2
"""Concurrent per-rashi LLM calls — how many may be IN FLIGHT at once.

NOT a rate limit, and since #475 Phase 1 not a TPM control either. It bounds
how many sockets and how much response buffer the job holds open at a time;
the TPM budget is enforced by the per-model token bucket in `providers.py`,
which is the only pacing mechanism on this path.

Re-derived for #475 Phase 3 rather than re-tuned. Concurrency and token rate
are different controls, so the bucket does not subsume this one: raising it
would not spend tokens faster — the bucket would simply make the extra workers
wait — and lowering it would not save any, because the bucket already governs
the rate. That holds while reservations are WAITED for. It does not hold on
the forced pass (`reserve(force=True)` never waits, and a call past the job's
pacing deadline takes it), where more workers in flight do spend tokens
faster, un-paced — one more reason to keep this at 2.

What it does change is wall-clock: 12 calls two-wide is 6 waves. At ~8-12s per
call that would be ~50-70s, inside the 300s Cloud Run timeout with the
bucket's waits on top — but the ~8-12s is an ASSUMPTION, not a measurement
(no per-call latency has been recorded anywhere in this repo; #475 says so),
and 20s per call would make the same six waves ~120s before any bucket wait.
That is the constraint it is set against, and the figure to measure if the
timeout or the per-call latency moves.

WHY THERE IS NO SECOND PACER HERE ANY MORE (#475 Phase 3)
---------------------------------------------------------
A `_StartPacer` used to sit beside this, spacing call STARTS by a
`_RASHIFAL_MIN_INTERVAL_S`. Both are deleted. Phase 3 exists to stop two
pacing mechanisms disagreeing, and keeping a disabled one with instructions
for switching it back on is exactly that disagreement, deferred.

It had been disabled (0.0) since `reasoning_effort="low"` cut completion
tokens ~85%, and its docstring kept it as a lever with a standing instruction:
"if token pressure returns ... set it back to ~10.0". Two things made that
instruction actively harmful rather than merely stale:

  * Token pressure DID return — /admin/ops recorded `3 of 3 retries failed on
    the token budget` on 2026-10-21 — and the answer shipped, as the token
    bucket. Following the instruction now would stack blind start-spacing on
    top of the bucket's token-aware waits, against the same 300s timeout, and
    buy no TPM protection the bucket does not already give. Its own docstring
    conceded the pacer "makes a timeout MORE likely".
  * The claim that justified keeping it — that it was "tested and correct" —
    was false. Nothing under tests/ referenced it. Checked repo-wide when it
    was removed.

It was also the weaker instrument by construction: it spaced call starts, so
it could not tell a 3,210-token call from a 900-token one. The bucket reserves
the estimated tokens, waits only for room, and reconciles against the usage
the provider reports. tests/test_single_pacing_mechanism.py fails if a second
mechanism reappears on this path."""


def generate_rashifal(
    transit: TransitSnapshot,
    today_iso: str,
    prompt_path: Path,
    model: str | None = None,
    lang: str = "en",
    panchang: DailyPanchang | None = None,
    festival: dict | None = None,
    pace_deadline: float | None = None,
    previous: Callable[[], dict[int, str]] | None = None,
) -> str:
    """Generate today's Rashifal — sectioned predictions for all 12 rashis.

    Generic across all users (not personalised by chart) so the caller can
    cache the result for 24 hours.

    Fires 12 parallel per-rashi LLM calls rather than one big-batch call. The
    big-batch approach failed reliability review — external audit found that
    a single-call generation produced ~4 unique readings clustered by element
    (Aries≈Sagittarius, Taurus≈Virgo≈Capricorn, Cancer≈Scorpio≈Pisces,
    Gemini≈Libra) because the LLM lazily reused phrasing across the same
    element group. Per-rashi calls make that failure mode impossible.

    `prompt_path` is the SINGLE-rashi prompt (rashifal_single.txt), not the
    old 12-rashi batch prompt. Callers should pass RASHIFAL_PROMPT_PATH; the
    module-level constant in routes/deps.py has been updated to point at the new
    single-rashi file.

    `pace_deadline` (#475) is the absolute time (providers.pace_deadline()) after
    which no call may WAIT on the per-model token bucket; each of the twelve calls
    gets min(PACE_JOB_BUDGET_S, time left). None keeps the interactive 6 s
    default. The batch callers -- /admin/warm-rashifal and
    /admin/send-daily-rashifal, where nobody is waiting -- pass one; the
    send-daily job passes the SAME one for both languages, which is what bounds
    its 24 calls. The welcome email is sent after the subscriber's response
    (#1163), where nobody waits on it either, and passes none.

    `previous` returns yesterday's readings by rashi index, so this backup writer
    is told by name what it said yesterday (about 77 tokens a call, 144 at most; the nightly
    writer is shown seven days). A callable, so the read happens only when a
    generation really runs, and one that fails costs the line and not the day.
    """
    yesterday: dict[int, str] = {}
    if previous is not None:
        try:
            yesterday = previous() or {}
        except Exception:  # noqa: BLE001 - see docstring
            _log.warning("rashifal: yesterday's readings unavailable", exc_info=True)
    day_signals = _build_rashifal_day_signals(transit, today_iso, lang, panchang, festival)
    day_signals_block = "\n".join(f"- {s}" for s in day_signals)
    transit_block = format_transit_for_prompt(transit)

    # Capped-parallelism. The cap is set by TOKENS per minute, not requests.
    #
    # It used to be 4, chosen against the wrong limit. The old rationale here
    # reasoned about REQUESTS per minute ("Groq/Cerebras cap ~30 RPM"), and
    # 4-wide is indeed safe for 30 RPM. But the binding constraint on this
    # route is TPM: Groq's free tier allows 8,000 tokens per minute per model,
    # and one rashifal call requests ~3,587. That is ~2.2 calls per minute of
    # budget — so 4 concurrent calls are ~14,300 tokens in a burst, over the
    # ceiling before the first one returns.
    #
    # Observed in production as AllProvidersExhausted on the daily send, with
    # Groq replying "Limit 8000, Used 5009, Requested 3587 ... try again in
    # 4.47s". The whole job is 12 x ~3,587 = ~43,000 tokens, i.e. five minutes
    # of budget spent in about thirty seconds.
    #
    # Two changes fix that together, and neither is sufficient alone:
    #   * this cap, now 2, matching the ~2.2 calls/min the budget allows;
    #   * providers.chat() honouring the "try again in Ns" hint instead of
    #     falling through the chain and giving up (see RETRY_AFTER_MAX_S).
    # The real headroom, though, is configuration: Groq quotas are keyed PER
    # MODEL, so listing the five Groq models in BHAGYA_LLM_PROVIDERS gives
    # 5 x 8,000 TPM from one key. See the PROVIDERS table in providers.py.
    #
    # Wall-clock: single call ~8-12s → 6 waves ~50-70s cold-cache, up from
    # ~24-36s. Acceptable: this runs in the nightly job, and warm-cache (99%
    # of daily requests) skips it entirely via _shared_three_tier. A slower
    # job that completes beats a faster one that raises.
    results: dict[int, str] = {}
    errors: dict[int, Exception] = {}
    refused: dict[int, WrongLanguage] = {}
    with ThreadPoolExecutor(max_workers=_RASHIFAL_CONCURRENCY) as pool:
        future_to_idx = {
            pool.submit(
                _generate_rashifal_single,
                anchor, day_signals_block, transit_block, prompt_path, lang,
                pace_deadline,
                _RASHIFAL_SHAPES[_rotation_index(today_iso, idx,
                                                 len(_RASHIFAL_SHAPES))],
                _gochara_block(idx, transit),
                rashifal_memory.told_block([yesterday.get(idx, "")], brief=True),
            ): idx
            for idx, anchor in enumerate(_RASHI_ANCHORS)
        }
        for fut in as_completed(future_to_idx):
            idx = future_to_idx[fut]
            try:
                results[idx] = fut.result()
            except WrongLanguage as err:
                refused[idx] = err
            except Exception as err:  # noqa: BLE001
                errors[idx] = err

    if errors:
        # Surface the first error — cache layer will treat it as a miss and retry.
        first_idx = min(errors)
        raise errors[first_idx]
    if refused:
        # One sign in the wrong language must not cost the other eleven their day. It is
        # left out: its own page writes it afresh when opened, and the callers already
        # alert on a day with fewer than twelve sections.
        _log.error("rashifal %s: left out %s", lang, "; ".join(str(refused[i]) for i in sorted(refused)))
        if not results:
            raise refused[min(refused)]

    # Concatenate the sections in canonical order — same output shape the
    # existing parse_sectioned_reading() consumer expects.
    return "\n\n".join(results[i] for i in sorted(results))


def generate_matching_narrative(
    groom_name: str,
    bride_name: str,
    groom_chart: Chart,
    bride_chart: Chart,
    guna: object,           # GunaMilan — typed as object to avoid circular import
    prompt_path: Path,
    model: str | None = None,
    lang: str = "en",
) -> str:
    """Sectioned LLM narrative interpreting a Kundali matching result.

    `guna` is a matching.GunaMilan — we type-erase to dodge an import cycle
    (matching imports from chart; we'd otherwise need llm → matching → chart).
    """
    content = providers.chat(messages=[
        {"role": "system", "content": _system_prompt(prompt_path, lang)},
        {
            "role": "user",
            "content": _format_matching_message(groom_name, bride_name, groom_chart, bride_chart, guna),
        },
    ], route="matching")
    return content.strip()


#: Said to the model when the Bhakoot zero rests on Bhagya's own 5/9 convention. The koota's note says it too, but beside the
#: words "the classical text", and a live Hindi reading (2026-12-27) called the rule classical all the same.
_OWN_BHAKOOT_RULE = (
    "BHAKOOT HERE IS THIS SITE'S OWN RULE: if you mention this concern, say it is Bhagya's own way of counting. "
    "Never call it classical, traditional, ancient or scriptural.\n"
)


def _format_matching_message(
    groom_name: str,
    bride_name: str,
    groom_chart: Chart,
    bride_chart: Chart,
    guna: object,
) -> str:
    """User-message block for matching narrative — both charts (slim) + koota scores."""
    def _seeker_block(label: str, name: str, chart: Chart) -> str:
        moon = next(p for p in chart.planets if p.name == "Moon")
        return (
            f"{label}: {name or '(unnamed)'}\n"
            f"  Lagna: {chart.lagna_rashi}\n"
            f"  Moon: {moon.rashi} ({moon.nakshatra} Nakshatra)\n"
        )

    g_block = _seeker_block("GROOM", groom_name, groom_chart)
    b_block = _seeker_block("BRIDE", bride_name, bride_chart)

    koota_lines = ["Koota-by-koota scores:"]
    for k in guna.kootas:  # type: ignore[attr-defined]
        koota_lines.append(f"- {k.name}: {k.awarded}/{k.max_points} — {k.note}")

    return (
        f"{today_anchor()}\n"
        f"{g_block}\n"
        f"{b_block}\n"
        f"--- KUNDALI MATCHING RESULT ---\n"
        + "\n".join(koota_lines) + "\n"
        + (_OWN_BHAKOOT_RULE if guna.bhakoot_dosha.convention_only else "")  # type: ignore[attr-defined]
        + f"\nTotal: {guna.total_awarded}/{guna.total_max} ({guna.percent}%)\n"  # type: ignore[attr-defined]
        + f"Verdict: {guna.overall_verdict_label}\n"  # type: ignore[attr-defined]
        + f"Mangal Dosh compatibility: "
        + ("Compatible" if guna.mangal_dosh_compatible else "Needs review")  # type: ignore[attr-defined]
        + f"\nMangal Dosh note: {guna.mangal_dosh_note}\n"  # type: ignore[attr-defined]
    )


def parse_sectioned_reading(text: str) -> list[tuple[str, str]]:
    """Split a `## Heading`-delimited reading into [(title, body), ...].

    Drops any text before the first `## ` heading. Use this when the prompt
    instructs the LLM to start with a section heading (e.g. natal reading).
    Falls back to a single ("Reading", text) if no headings are found.
    """
    intro, sections = parse_intro_and_sections(text)
    if sections:
        return sections
    return [("Reading", intro)] if intro else [("Reading", text.strip())]


# Marks the model copies into a reading although the page shows plain text. The tags are the prompt's own
# (chart.format_life_chapters_for_prompt puts them on each life chapter so that the model picks the right tense), sometimes
# translated or spaced; the rest is markdown. Seen live 2026-12-26 in both languages: "**[PAST] Age 0 to 10:**", "[ LATER ]".
_CHAPTER_TAG = r"\[\s*(?:PAST|NOW|LATER|CURRENT|UPCOMING|अतीत|भूतकाल|भूत|वर्तमान|अभी|भविष्य|आगे|बाद में)\s*\]"
_READING_MARKS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"^[ \t]*(?:[-*_][ \t]*){3,}$", re.M), ""),                       # a rule drawn across the page
    (re.compile(r"^[ \t]*#{1,6}[ \t]+", re.M), ""),                                # a sub-heading's marks
    (re.compile(r"\*\*|__|`"), ""),                                               # bold, code
    (re.compile(r"^([ \t]*)" + _CHAPTER_TAG + r"[ \t]*[:–—-]?[ \t]*", re.M | re.I), r"\1"),
    (re.compile(r"[ \t]*" + _CHAPTER_TAG, re.I), ""),
    (re.compile(r"^([ \t]*)\*[ \t]+", re.M), r"\1• "),                              # a list item
    (re.compile(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])"), r"\1"),           # *emphasis*
)


def clean_reading_text(text: str) -> str:
    """A natal reading's title or body without the prompt's tags and markdown marks. The words are not touched.

    Done when a reading is SHOWN and not when it is generated: a natal reading is cached for good, so the ones already
    written carry the marks. Changing natal.txt instead would orphan every one of them and would still be only a request.
    """
    for pattern, put in _READING_MARKS:
        text = pattern.sub(put, text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def parse_natal_reading(text: str) -> list[tuple[str, str]]:
    """`parse_sectioned_reading` for a natal reading that a person will see: the page, a shared copy, the e-mail."""
    return [(clean_reading_text(title), clean_reading_text(body)) for title, body in parse_sectioned_reading(text)]


_BARE_HEADING_RE = re.compile(r"^#+\s*$")


def parse_intro_and_sections(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Like `parse_sectioned_reading` but also returns text BEFORE the first
    `## ` heading as the `intro`.

    Use this for outlook readings (monthly/yearly) where the LLM produces
    flowing time-segmented prose first, then sectioned life-area blocks.
    Returns (intro_text, [(title, body), ...]); either may be empty.

    Robust against malformed LLM output: lines that are JUST hash marks with
    no heading text (e.g. a stray "##" between paragraphs) are dropped.
    """
    intro_lines: list[str] = []
    sections: list[tuple[str, str]] = []
    current_title: str | None = None
    current_lines: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        # Drop lone heading markers — LLM sometimes emits a bare "##" as
        # paragraph separator. Treating these as content surfaces ugly artifacts.
        if _BARE_HEADING_RE.match(stripped):
            continue
        if stripped.startswith("## ") and len(stripped) > 3:
            if current_title is not None:
                sections.append((current_title, "\n".join(current_lines).strip()))
            current_title = stripped[3:].strip()
            current_lines = []
        else:
            if current_title is None:
                intro_lines.append(line)
            else:
                current_lines.append(line)
    if current_title is not None:
        sections.append((current_title, "\n".join(current_lines).strip()))
    return ("\n".join(intro_lines).strip(), sections)


def generate_daily_reading(
    details: BirthDetails,
    natal: Chart,
    transit: TransitSnapshot,
    flags: VedicFlags,
    panchang: DailyPanchang,
    prompt_path: Path,
    model: str | None = None,
    lang: str = "en",
) -> str:
    """Today's personalised Vedic reading — natal + transits + flags + Panchang."""
    content = providers.chat(messages=[
        {"role": "system", "content": _system_prompt(prompt_path, lang)},
        {"role": "user", "content": _format_daily_message(details, natal, transit, flags, panchang)},
    ], route="today")
    return content.strip()


def _format_daily_message(
    details: BirthDetails,
    natal: Chart,
    transit: TransitSnapshot,
    flags: VedicFlags,
    panchang: DailyPanchang,
) -> str:
    """Compose the user-message block: seeker, natal, transits, flags, Panchang."""
    name_line = f"Name: {details.name}" if details.name.strip() else "Name: (not provided)"
    return (
        f"{today_anchor()}\n"
        f"{name_line}\n"
        f"Birth date: {details.birth_date}\n"
        f"Birth time: {details.birth_time} (local time)\n"
        f"Birth place: {details.birth_place}\n"
        f"\n"
        f"--- NATAL CHART ---\n"
        f"{format_for_prompt(natal)}\n"
        f"\n"
        f"--- TODAY'S TRANSITS ---\n"
        f"{format_transit_for_prompt(transit)}\n"
        f"\n"
        f"--- VEDIC FLAGS ---\n"
        f"{format_flags_for_prompt(flags)}\n"
        f"\n"
        f"--- TODAY'S PANCHANG ---\n"
        f"{format_panchang_for_prompt(panchang)}\n"
    )
