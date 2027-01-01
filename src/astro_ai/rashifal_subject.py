"""One subject a day for each sign, and one angle a day for each of the eight lines.

WHY. The writer's facts hardly move: over 24-30 Dec 2026 no planet's verdict
changed overnight for a sign on 67% of day pairs, and the area counts stayed the
same on 93% or more. Handed the same facts it wrote the same advice. What does
move daily, and is already in our sources, was never handed over:

1. THE PART OF LIFE THE MOON IS IN. Each rasi is a house, the reference sign
   being the first (Rao, vedic_reference.md §6.1); the Moon is the usual
   reference for transits (Rao §25.2, quoted there under 5B.3); and a planet in
   transit "influences the matters signified by the houses" of the rasi it is in
   (Rao §25.3, his "master transit rule"). What each house signifies is Rao §7.2,
   quoted whole in houses.md. She is in a different house for each of the twelve
   signs on any day, and changes house every 2 to 3 days.
2. WHICH KARAKA A LINE SPEAKS FROM. Each of the eight lines already rests on two
   to four karakas (chart._AREA_KARAKAS, _READER_GROUPS), and grahas.md gives
   what each signifies. The line now leads from one of them, in turn.

WHAT IS OURS AND NOT THE BOOKS': picking ONE signification a day, and the order
they come round in. That is an editor's choice of what to talk about, so nothing
here adds a result. Whether the day helps or hinders still comes only from the
verdicts the reading already gets.

Left out on purpose: the significations a daily reading must never raise (death,
disease, enemies, imprisonment, accidents, sex, disgrace). Not every matter a
book lists belongs on a page for everyone.

Every `source` word below is checked against the knowledge files by
tests/test_rashifal_subject.py, so this cannot drift from them.
"""
from __future__ import annotations

from datetime import date

__all__ = ["HOUSE_SUBJECTS", "LINE_ANGLES", "subject_for", "angle_for"]

#: house -> ((what to write about, the word in Rao §7.2 it stands on), ...).
#: FOUR each: the Moon stays at most 3 days and returns after about 27, and 27 is
#: not a multiple of 4, so neither the next day nor the next month repeats one.
HOUSE_SUBJECTS: dict[int, tuple[tuple[str, str], ...]] = {
    1: (("the body and how much energy there is for the day", "energy"),
        ("how one looks and carries oneself", "appearance"),
        ("thinking a thing through with a clear head", "intelligence"),
        ("physical strength and moving about", "strength")),
    2: (("family matters", "family"),
        ("speech: what is said and how", "speech"),
        ("food and what is cooked and eaten", "food"),
        ("savings and the things one owns", "assets")),
    3: (("messages, letters and explaining things clearly", "communication skills"),
        ("courage: a thing one has been avoiding", "courage"),
        ("making something with one's own hands or ideas", "creativity"),
        ("short trips and getting about", "travels")),
    4: (("the house itself: its rooms, repairs and order", "house"),
        ("learning and study", "education"),
        ("relatives", "relatives"),
        ("comfort and peace at home", "comforts")),
    5: (("children, and play", "children"),
        ("knowledge: something one would like to understand", "knowledge"),
        ("affection and how it is shown", "affection"),
        ("prayer and devotion", "devotion")),
    6: (("service: work done for other people", "service"),
        ("everyday health habits", "health"),
        ("relatives and what they ask for", "relatives"),
        ("what is weighing on the mind", "mental tension")),
    7: (("life shared with a partner", "marital life"),
        ("working jointly with someone", "partners"),
        ("buying, selling and dealing with customers", "business"),
        ("long journeys and the plans for them", "long journeys")),
    8: (("money owed, either way", "debts"),
        ("private matters and who is told", "secrets"),
        ("gifts, given and received", "gifts"),
        ("things handed down in a family", "inheritance")),
    9: (("teachers, and asking someone who knows", "teacher"),
        ("giving and helping", "charity"),
        ("faith and worship", "religiousness"),
        ("one's principles, and keeping to them", "principles")),
    10: (("career and where it is going", "career"),
         ("how one behaves in public", "conduct in society"),
         ("self-respect", "self-respect"),
         ("getting a job done: action, not plans", "action")),
    11: (("friends", "friends"),
         ("income", "income"),
         ("a hope one is working toward", "realization of hopes"),
         ("what past effort has brought in", "gains")),
    12: (("spending", "expenditure"),
         ("sleep and winding down", "sleep"),
         ("time alone in quiet", "meditation"),
         ("giving things away", "donation")),
}

#: line label -> ((karaka, one of its significations in grahas.md, that in the
#: reader's words), ...), in the order they come round. Only karakas the line
#: already rests on. The third item is ours: in the trial of 2027-01-01 the bare
#: word was copied ("Home has an artistic side", "Words carry your money today").
#:
#: THE ORDER IS THE POINT. All eight lines turn together, and no theme of one day
#: is on ANY line the next: "have the courage to say it" used to move from the
#: relationship line to the married line overnight, and read as a repeat.
LINE_ANGLES: dict[str, tuple[tuple[str, str, str], ...]] = {
    "Work": (("Mercury", "communication", "a message, call or note"),
             ("Mercury", "trade", "a price, a bill or a customer"),
             ("Sun", "authority", "what the person in charge needs"),
             ("Jupiter", "knowledge", "learning how part of the job is done"),
             ("Saturn", "discipline", "doing set tasks in order")),
    "Money": (("Jupiter", "wealth", "savings"),
              ("Venus", "vehicles", "travel or vehicle costs"),
              ("Venus", "luxury", "something bought for pleasure"),
              ("Jupiter", "wisdom", "thinking a money choice through"),
              ("Mercury", "trade", "a bill or a price")),
    "Health": (("Mars", "courage", "a health task one keeps putting off"),
               ("Saturn", "discipline", "one fixed daily habit"),
               ("Sun", "health", "how the body is held and moved"),
               ("Mercury", "intellect", "giving a busy head a break"),
               ("Mars", "strength", "exercise")),
    "Family": (("Moon", "mind", "what is on one's own mind"),
               ("Moon", "home", "a room or a job in the house"),
               ("Moon", "emotions", "how someone at home is feeling"),
               ("Venus", "arts", "music, cooking or making something"),
               ("Venus", "love", "one act of care")),
    "In a relationship": (("Venus", "arts", "a song, film or photo to share"),
                          ("Venus", "love", "one small act of care"),
                          ("Jupiter", "happiness", "something both enjoy"),
                          ("Mars", "courage", "the thing that is hard to say"),
                          ("Mars", "strength", "standing by each other")),
    "Married": (("Venus", "marriage", "sharing the work of the house"),
                ("Jupiter", "knowledge", "asking about the other's day or work"),
                ("Jupiter", "happiness", "an hour spent together"),
                ("Jupiter", "wisdom", "one decision to take together"),
                ("Venus", "luxury", "a small comfort")),
    "Students": (("Mercury", "intellect", "the hardest topic"),
                 ("Jupiter", "knowledge", "reading beyond the lesson"),
                 ("Mercury", "speech", "saying a lesson aloud"),
                 ("Jupiter", "guru", "a question for a teacher"),
                 ("Mercury", "education", "notes, books and a study plan")),
    "Single and looking to marry": (("Venus", "arts", "a hobby to talk about"),
                                    ("Jupiter", "wisdom", "what one wants in a partner"),
                                    ("Venus", "marriage", "talk of marriage with family"),
                                    ("Mars", "courage", "starting a conversation"),
                                    ("Jupiter", "happiness", "company one enjoys")),
}


def _ordinal(today_iso: str) -> int:
    try:
        return date.fromisoformat(today_iso).toordinal()
    except (TypeError, ValueError):  # a bad date must not fail a reading
        return 0


def subject_for(moon_house: int, today_iso: str) -> str | None:
    """Today's subject for a sign with the Moon in `moon_house` from it, or None."""
    pool = HOUSE_SUBJECTS.get(moon_house)
    return pool[_ordinal(today_iso) % len(pool)][0] if pool else None


def angle_for(label: str, rashi_index: int, today_iso: str) -> tuple[str, str, str] | None:
    """(karaka, signification, what to speak of) for that line today, or None."""
    pool = LINE_ANGLES.get(label)
    return pool[(_ordinal(today_iso) + rashi_index) % len(pool)] if pool else None
