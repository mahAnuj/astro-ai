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
           "MAX_FROM_YESTERDAY", "MAX_WORN", "WORN_DAYS", "MAX_SIGNS_SHARING", "STATES",
           "states_in", "MAX_STATES_FROM_YESTERDAY", "MAX_IF_LINES"]

#: How much a reading may share with yesterday's of the same sign, in families.
#: The pass mark agreed for the repeat work is 3 or fewer repeated messages, and
#: readers find about one that no pattern here names, so: one of these, one state.
MAX_FROM_YESTERDAY = 1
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
    "walk": (
        "take a short walk",
        r"\bwalk\b|\bstroll",
        r"टहल|सैर"),
    "say_feelings": (
        "say what you feel, with courage",
        r"say (?:what you (?:feel|need|really)|one (?:\w+,? )?(?:true|honest|gentle))|speak up|tell one true"
        r"|courage[^.\n]{0,30}\b(?:say|speak|talk)|(?:honest|true) (?:words?|thing)",
        r"मन (?:की बात|का हाल)|हिम्मत[^।\n]{0,25}(?:कह|रख|बात)|अपनी बात[^।\n]{0,15}(?:कह|रख|खुल)"),
    "ask_expert": (
        "ask someone who knows",
        r"ask (?:\w+ )?(?:someone|anyone|somebody) (?:who|experienced|sensible)|someone who knows"
        r"|ask (?:your|a|the) (?:teacher|senior|elder)",
        r"जानकार|(?:शिक्षक|अध्यापक|बड़े|अनुभवी)[^।\n]{0,15}(?:पूछ|समझ|सवाल)"),
    "check_price": (
        "check or compare a price or bill",
        r"(?:check|compare|confirm)[^.\n]{0,25}\b(?:bills?|prices?|amounts?|costs?)\b|compare before",
        r"(?:दाम|रकम|भाव|बिल)[^।\n]{0,30}(?:जोड़|देख|पूछ|तुलना|तय)|दोबारा (?:जाँच|जोड़)"),
}

#: The STATE of the day for some part of life, which is not advice and was most of
#: what still repeated in the trial of 2027-01-01: "strength is low", "work and
#: money go well", "home is uneven", true on both days and already read.
STATES: dict[str, tuple[str, str, str]] = {
    "body_low": ("the body is low",
                 r"(?:strength|energy|body)[^.\n]{0,25}\b(?:low|thin|modest|weak|less|tires?|runs out)\b"
                 r"|\blow (?:strength|energy)|body (?:sets|needs care|gives less)",
                 r"(?:शरीर|ताक़त|सेहत)[^।\n]{0,15}(?:कम|कमज़ोर|थक|बोझ)"),
    "body_good": ("the body is strong or fair",
                  r"(?:body|health|strength)[^.\n]{0,15}\b(?:strong|steady|good|fair|holds?)\b|in good form"
                  r"|^Health: (?:Good|Fair|Strong)",
                  r"(?:शरीर|सेहत|तबीयत|ताक़त)[^।\n]{0,15}(?:साथ द|ठीक|अच्छ|दम)|शरीर में भी दम"),
    "mind_clear": ("the mind is clear, study goes in",
                   r"(?:mind|head)[^.\n]{0,12}\b(?:clear|sharp|bright)\b|clear (?:mind|head)"
                   r"|(?:knowledge|education|study|learning|ideas)[^.\n]{0,15}\b(?:well|easy|easily)\b",
                   r"(?:दिमाग़|दिमाग)[^।\n]{0,10}(?:साफ़|तेज़)|(?:जानकारी|पढ़ाई)[^।\n]{0,20}(?:अच्छी|सहज)"),
    "study_hard": ("study is hard or slow",
                   r"(?:study|learning|speech|speaking|focus|guidance|education)[^.\n]{0,10}"
                   r"\b(?:hard|slow|heavy|thin|drifts|weak)\b",
                   r"पढ़ाई[^।\n]{0,20}(?:कठिन|भारी|धीम|मुश्किल)"),
    "mind_heavy": ("the mind or mood is heavy",
                   r"(?:mind|mood|feelings?)[^.\n]{0,20}\b(?:heavy|restless|low|uneasy|uneven|prickly|worried|less easy)\b"
                   r"|worried mind",
                   r"(?:मन|भावना)[^।\n]{0,20}(?:भारी|बेचैन|बोझ|चिंता|खिंचा|उदास)"),
    "mood_light": ("the mood or talk is easy",
                   r"(?:talk|people|company|mood)[^.\n]{0,20}\b(?:warm|easy|easily|well|kinder|light)\b",
                   r"(?:मन|मिज़ाज|बातचीत|माहौल)[^।\n]{0,15}(?:हल्का|हल्की|सहज|आसान)"),
    "work_good": ("work goes well",
                  r"work[^.\n]{0,25}\b(?:well|holds|steady|lean your way|noticed|easily|fairly|help)\b",
                  r"काम[^।\n]{0,15}(?:ठीक|अच्छ|आसान)"),
    "work_low": ("work is against you",
                 r"work[^.\n]{0,25}\b(?:little|against you|pushes back|stiff|uneven|pulls|gives less)\b"
                 r"|in charge[^.\n]{0,15}\b(?:stiff|firm|short)\b|trade[^.\n]{0,10}\b(?:slow\w*|uneven|against)\b",
                 r"(?:काम|सौदे|बिक्री)[^।\n]{0,30}(?:साथ नहीं|खिंच|बोझ|ज़्यादा उम्मीद न)"),
    "money_good": ("money is steady or helped",
                   r"(?:money|income|gain)[^.\n]{0,25}\b(?:steady|well|help|supported|good|fairly|lean your way|possible)\b"
                   r"|small (?:treat|pleasure|gain)[^.\n]{0,10}\b(?:fine|possible)\b",
                   r"पैस[^।\n]{0,20}(?:ठीक|अच्छ|सध)"),
    "money_tight": ("money is under strain",
                    r"(?:money|costs?|talk about money)[^.\n]{0,25}\b(?:tense|tight|strain|pinch|against|ask more)\b",
                    r"पैस[^।\n]{0,20}(?:तंग|कम|खिंच|दबाव)"),
    "home_warm": ("home or love is easy and warm",
                  r"(?:home|love|closeness|happiness|family)[^.\n]{0,15}\b(?:easy|easily|easier|warm|warmer|strong|kind|gentle)\b",
                  r"(?:घर|साथ रहना|रिश्त)[^।\n]{0,20}(?:हल्का|आसान|अच्छा|सहज)"),
    "home_uneven": ("home is uneven or cool",
                    r"home[^.\n]{0,20}\b(?:uneven|less easy|short on|high|differ|cool|tense|not easy)\b"
                    r"|sharp(?:er)? (?:word|than)|minds differ",
                    r"घर[^।\n]{0,20}(?:भारी|तनाव|खिंच|चुभ)"),
    "day_good": ("the day is good",
                 r"day[^.\n]{0,20}\b(?:good|your way|open|willing|suits it)\b|good day",
                 r"दिन[^।\n]{0,8}(?:अच्छा|खुला|सहज|ठीक)"),
    "day_hard": ("the day is hard",
                 r"(?:day|today)[^.\n]{0,25}\b(?:hard|harder|without much help|asks more|gives little|difficult|heavy)\b",
                 r"दिन[^।\n]{0,15}(?:कठिन|मुश्किल|भारी)|कठिन हिस्सा"),
}
#: One unchanged state may be said again; two is where readers began to notice.
MAX_STATES_FROM_YESTERDAY = 1
#: Of the eight lines, how many may open on "If" (55 of 96 Hindi lines did).
MAX_IF_LINES = 2
_STATE_EN = {k: re.compile(v[1], re.I | re.M) for k, v in STATES.items()}
_STATE_HI = {k: re.compile(v[2], re.M) for k, v in STATES.items()}
_IF_LINE = re.compile(r"^(?:if|when)\b|^अगर", re.I)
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


def states_in(body: str) -> set[str]:
    """The states of the day a reading announces, in whichever language."""
    table = _STATE_HI if _hindi(body) else _STATE_EN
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
            known = sorted(states_in(body) & states_in(previous[0]))
            if len(known) > MAX_STATES_FROM_YESTERDAY:
                out.append(f"announces {len(known)} things the reader was told yesterday (at most "
                           f"{MAX_STATES_FROM_YESTERDAY}): " + "; ".join(STATES[k][0] for k in known)
                           + ". Leave them out, do not reword them")
        days = [advice_in(p) for p in previous[:7] if (p or "").strip()]
        worn = sorted(k for k in today if sum(k in d for d in days) >= WORN_DAYS)
        if len(worn) > MAX_WORN:
            out.append(f"leans on {len(worn)} pieces of advice given on {WORN_DAYS} or more of the "
                       f"last seven days (at most {MAX_WORN}): "
                       + "; ".join(ADVICE[k][0] for k in worn))
        _, lines = split_reading(body)
        ifs = [k for k, v in lines.items() if _IF_LINE.search(v)]
        if previous and len(ifs) > MAX_IF_LINES:
            out.append(f"opens {len(ifs)} of its lines on \"if\" (at most {MAX_IF_LINES}); the label "
                       f"already says who a line is for")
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
    said = states_in(previous[0])
    if said:
        out.append("  What yesterday's reading announced: " + "; ".join(
            STATES[k][0] for k in sorted(said)) + ". Where that is still so, the reader knows: "
            "give the advice and leave the announcement out, in the paragraphs too. Never say the opposite.")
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
