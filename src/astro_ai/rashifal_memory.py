"""What a sign's last readings already told the reader, and whether today repeats it.

WHY (owner, 2026-12-30: "I also feel repetition of the content throughout the
every day"). Measured over 24-30 Dec 2026: whole sentences almost never came
back (0.5% English, 0% Hindi) and about SEVEN MESSAGES A DAY did. "Rest and eat
on time" was in 98% of readings, "speak softly" in 96%, "finish old work" in
62%. The old cross-day check compared one opening sentence, in English only, and
printed a note, so nothing on the path could see it.

So this looks at ADVICE, not wording: a small table of the families of advice
the readings kept falling back on, in both languages, plus a line-by-line
comparison that catches a repeat no family names. Two callers:

- `scripts/rashifal_brief.py` shows the writer the last seven days.
- `scripts/publish_rashifal.py` lists repeats so the writer can rewrite them.

It makes NO astrological claim. A family is a pattern over our own prose, and a
repeat is never a reason to lose a day: only a rewrite is asked for.
"""
from __future__ import annotations

import re

from astro_ai.rashifal_quality import READER_LABELS

__all__ = ["ADVICE", "advice_in", "advice_repeats", "split_reading", "told_block",
           "MAX_FROM_YESTERDAY", "MAX_WORN", "WORN_DAYS", "MAX_SIGNS_SHARING"]

#: How much a reading may share with yesterday's of the same sign, in families.
#: The pass mark agreed for the repeat work is 3 or fewer repeated messages.
MAX_FROM_YESTERDAY = 2
#: A family given on this many of the last seven days is worn out...
WORN_DAYS = 4
#: ...and a reading may lean on at most this many worn-out ones.
MAX_WORN = 2
#: Of the twelve signs on one day, how many may carry the same family.
MAX_SIGNS_SHARING = 5

#: key -> (what to call it when telling the writer, English pattern, Hindi pattern)
ADVICE: dict[str, tuple[str, str, str]] = {
    "finish_old": (
        "finish old work / start nothing new",
        r"\bfinish(?:ed|ing)?\b|half[- ]done|already (?:started|open|in hand|begun)|unfinished"
        r"|(?:nothing|anything) new|not (?:start|begin)\b|new (?:plans?|starts?|work|tasks?) "
        r"(?:can |should |must )?(?:wait|for another)|old (?:tasks?|work)",
        r"अधूर|आधा|आधी|नया (?:काम |कुछ |बोझ |बड़ा )?(?:शुरू|न |छेड़)|नई (?:शुरुआत|चीज़)"
        r"|पुराने? काम|निपटा"),
    "beginning_waits": (
        "an important beginning can wait",
        r"beginnings?[^.\n]{0,40}\b(?:can wait|wait for|another day|better day)",
        r"(?:शुभ|बड़ी|अहम|ज़रूरी) (?:आरंभ|शुरुआत|काम की शुरुआत)"),
    "hard_day": (
        "it is a hard day / there is little support",
        r"(?:hard|difficult|heavy|tough) (?:one|day)\b|day is (?:a )?(?:hard|difficult|heavy)"
        r"|(?:little|low|no|less|not much) (?:easy |real )?(?:support|help|backing)|support is (?:low|little|small)",
        r"दिन[^।\n]{0,15}(?:कठिन|मुश्किल|भारी)|(?:सहारा|साथ)[^।\n]{0,8}कम|कम (?:सहारा|साथ)"),
    "well_supported": (
        "you are well supported / strength is good",
        r"well[- ]supported|(?:good|strong|full|steady) support|(?:strength|energy) is (?:high|good|strong)"
        r"|strongest area|on your side",
        r"(?:अच्छा|पूरा|मज़बूत) (?:सहारा|साथ)|पक्ष[^।\n]{0,12}मज़बूत|ताक़त[^।\n]{0,8}अच्छी"),
    "speak_soft": (
        "speak softly / listen / do not argue",
        r"\bsoft(?:ly)?\b|\bgentl[ey]\b|\blisten\b|\bargu\w+|\bquarrel|(?:kind|warm|soft) words?"
        r"|speak (?:less|slow\w*|kindly|calmly)|(?:keep|calm) (?:your )?(?:tone|voice)",
        r"नरम|नरमी|बहस|झगड़|धीरे (?:बोल|से)|कम बोल|सुन(?:ें|िए|ना)|शांति से|धीमे स्वर|मीठ[ीे] (?:बात|बोल)"),
    "rest_food": (
        "rest / eat on time / you are tired",
        r"\brest(?:ing|ed)?\b|\beat\b|\bmeals?\b|\btired?\b|\btir(?:es|ing)\b|\bsleep\b"
        r"|energy (?:is|runs|may|feels) (?:low|only|dip)",
        r"थक|आराम|नींद|समय पर ख|खाना समय|भारी खाना"),
    "spend_less": (
        "watch your spending / buy only what you need",
        r"\bspend(?:ing)?\b|only what you (?:truly |really )?need|(?:big|large|new) (?:purchase|buy)",
        r"ख़र्च|खर्च|फ़िज़ूल|ज़रूरत (?:की|का|भर) "),
    "work_slow": (
        "work is slow / heavy",
        r"work[^.\n]{0,30}\b(?:slow|heavy|hard|harder|drag)|progress is slow|\bslow going\b|\bhard going\b",
        r"(?:काम|रफ़्तार|गति)[^।\n]{0,40}(?:धीम|अटक|रुकावट|अड़चन|कठिन|मुश्किल|भारी)"),
    "no_rush": (
        "do not rush / be patient",
        r"\brush|\bhurry|\bhurried|\bhaste|\bgo slow|\bslowly\b|\bpatien",
        r"जल्दबाज़ी|जल्दी (?:न|मत|में)|हड़बड़ी|धीरज|सब्र"),
    "no_big_step": (
        "avoid big decisions or big moves",
        r"(?:big|large|major) (?:decision|move|step|choice|plan|risk|task|commitment)s?|anything (?:big|large)"
        r"|decide nothing",
        r"बड़[ाेी] (?:फ़ैसल|निर्णय|क़दम|कदम|सौद|ख़रीद|खरीद|वाद|जोखिम)"),
    "small_things_pass": (
        "let small irritations pass",
        r"(?:small|little|minor|old) (?:things?|irritations?|tensions?|points?|matters?|arguments?|differences?)"
        r"[^.\n]{0,20}\bpass\b|let (?:small|little|minor)\b|over small (?:things|points)",
        r"छोटी(?:-छोटी)? (?:बात|नाराज़गी|अनबन)[^।\n]{0,25}(?:जाने|बड़ा न|छोड़|तूल|टाल)"),
    "revise": (
        "students: revise old lessons in short sessions",
        r"\brevis(?:e|ing|ion)\b|go over (?:old|what)|old (?:notes|topics|lessons)|short (?:sessions?|parts)",
        r"दोहरा|पुराने पाठ|थोड़ा-थोड़ा"),
    "share_meal": (
        "home is warm / share a meal with the family",
        r"share a (?:meal|quiet)|(?:home|family)[^.\n]{0,20}\b(?:warm|warmth|pleasant|supportive|comfortable)\b",
        r"साथ (?:बैठकर )?(?:खाना|खाएँ|भोजन)|घर (?:का माहौल|में)[^।\n]{0,20}(?:अच्छ|सुख|गरमाहट|अपनापन|हल्का)"),
    "just_talk": (
        "single: only friendly talk, expect little",
        r"friendly (?:talk|conversation|company)|expect(?:ations)? (?:little|small)|keep expectations"
        r"|(?:meet people|easy talk) lightly",
        r"उम्मीद(?:ें)? (?:कम|छोटी)|हल्की-फुल्की (?:बात|मुलाक़ात)|सिर्फ़ (?:बातचीत|जान-पहचान)"),
}
_EN = {k: re.compile(v[1], re.I) for k, v in ADVICE.items()}
_HI = {k: re.compile(v[2]) for k, v in ADVICE.items()}
_DEVANAGARI = re.compile(r"[ऀ-ॿ]")
_LABELS = [l for labels in READER_LABELS.values() for l in labels]
_LINE = re.compile(r"^\s*(" + "|".join(sorted(map(re.escape, _LABELS), key=len, reverse=True))
                   + r")\s*:\s*(.*)$", re.M)


def _hindi(text: str) -> bool:
    return len(_DEVANAGARI.findall(text or "")) > 40


def split_reading(body: str) -> tuple[str, dict[str, str]]:
    """(the paragraphs, {label: line}) of one reading."""
    lines = {m.group(1): m.group(2).strip() for m in _LINE.finditer(body or "")}
    return _LINE.sub("", body or "").strip(), lines


def advice_in(body: str) -> set[str]:
    """The families of advice a reading gives, in whichever language it is written."""
    table = _HI if _hindi(body) else _EN
    return {k for k, rx in table.items() if rx.search(body or "")}


_STOP = frozenset("""a an the and or but if to of in on at for with your you it its is are be this that
today day do not no may can will what when who one some any more than from as by so out up only
""".split())
_STOP_HI = frozenset("""का की के को से में पर है हैं और या तो ही भी न यह वह जो कि एक आज अपने अपनी अपना आप आपका
आपकी आपके हो रहे रही रहा कर करें कीजिए लिए कुछ दिन बात""".split())


def _content(line: str) -> set[str]:
    words = re.findall(r"[a-z']{3,}|[ऀ-ॿ]{2,}", (line or "").lower())
    return {w for w in words if w not in _STOP and w not in _STOP_HI}


def _same_line(a: str, b: str) -> bool:
    x, y = _content(a), _content(b)
    return len(x & y) >= 3 and len(x & y) / min(len(x), len(y)) >= 0.6


def advice_repeats(body: str, previous: list[str]) -> list[str]:
    """What this reading repeats, as instructions to rewrite. [] = nothing to do.

    `previous` is the same sign's last readings, NEWEST FIRST, "" for a day that
    could not be read. No history means no verdict, never an invented one.
    Never raises: the caller is a step in publishing the day.
    """
    out: list[str] = []
    try:
        today = advice_in(body)
        if previous and (previous[0] or "").strip():
            shared = sorted(today & advice_in(previous[0]))
            if len(shared) > MAX_FROM_YESTERDAY:
                out.append(f"gives {len(shared)} pieces of yesterday's advice again (at most "
                           f"{MAX_FROM_YESTERDAY}): " + "; ".join(ADVICE[k][0] for k in shared))
        days = [advice_in(p) for p in previous[:7] if (p or "").strip()]
        worn = sorted(k for k in today if sum(k in d for d in days) >= WORN_DAYS)
        if len(worn) > MAX_WORN:
            out.append(f"leans on {len(worn)} pieces of advice given on {WORN_DAYS} or more of the "
                       f"last seven days (at most {MAX_WORN}): "
                       + "; ".join(ADVICE[k][0] for k in worn))
        _, lines = split_reading(body)
        for label, line in lines.items():
            for ago, prior in enumerate(previous[:7], 1):
                if _same_line(line, split_reading(prior)[1].get(label, "")):
                    out.append(f"the {label} line says what it said {ago} day(s) ago")
                    break
    except Exception:  # noqa: BLE001 - see docstring
        return out
    return out


def told_block(previous: list[str], *, brief: bool = False) -> str:
    """ALREADY TOLD, as prompt text for one sign. "" when nothing is known.

    The full form (the nightly writer) shows yesterday's reading whole and one
    line per older day. `brief=True` is for the backup writer, which runs on a
    tight per-minute token limit: yesterday's advice by name and nothing else.
    """
    if not any((p or "").strip() for p in previous):
        return ""
    yesterday = advice_in(previous[0]) if previous else set()
    if brief:
        if not yesterday:
            return ""
        return ("- ALREADY TOLD YESTERDAY, do not give again: "
                + "; ".join(ADVICE[k][0] for k in sorted(yesterday)) + ".\n")
    days = [advice_in(p) for p in previous[:7] if (p or "").strip()]
    counts = {k: sum(k in d for d in days) for k in ADVICE}
    worn = [f"{ADVICE[k][0]} ({n} of {len(days)} days)"
            for k, n in sorted(counts.items(), key=lambda kv: -kv[1]) if n >= 2]
    out = ["- ALREADY TOLD. This reader has read the readings below. Never give the same advice "
           "in new words: a reader notices the message, not the wording. If today's evidence "
           "for a line is the same as yesterday's, say something else that is true of it."]
    if worn:
        out.append("  Advice this sign keeps getting: " + "; ".join(worn) + ".")
    for ago, prior in enumerate(previous[:7], 1):
        if not (prior or "").strip():
            continue
        prose, lines = split_reading(prior)
        if ago == 1:
            out.append("  YESTERDAY, in full:\n" + "\n".join(
                "    " + l for l in prior.strip().splitlines() if l.strip()))
        else:
            first = re.split(r"(?<=[.!?।])\s", " ".join(prose.split()), maxsplit=1)[0]
            out.append(f"  {ago} days ago: {first} | " + " | ".join(
                f"{k}: {v}" for k, v in list(lines.items())[:4]))
    return "\n".join(out) + "\n"
