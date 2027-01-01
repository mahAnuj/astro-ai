"""Every daily subject and line angle stands on a word our source notes hold (2026-12-30).

The owner's line is "grounded in Astro rules vs made up story". `rashifal_subject`
hands the writer something new to talk about each day, which is exactly where an
unsourced idea would slip in, so each entry is checked against the notes it cites.
"""
from __future__ import annotations

import re
from datetime import date, timedelta
from pathlib import Path

from astro_ai import llm
from astro_ai.chart import (_AREA_KARAKAS, _READER_GROUPS, compute_chart,
                            compute_transit_snapshot, rashifal_day_moment)
from astro_ai.rashifal_quality import LINE_EVIDENCE, READER_LABELS
from astro_ai.rashifal_subject import HOUSE_SUBJECTS, LINE_ANGLES, angle_for, subject_for

KNOWLEDGE = Path(llm.__file__).parent / "knowledge"


def _transit(d: date):
    return compute_transit_snapshot(compute_chart("1990-01-01", "06:00", "Delhi, India"),
                                    when=rashifal_day_moment(d))


def _rao_rows() -> dict[int, str]:
    text = (KNOWLEDGE / "houses.md").read_text(encoding="utf-8")
    table = text.split("### Rao's twelve houses, verbatim", 1)[1].split("\n\n**", 1)[0]
    return {int(n): row.replace("*", "").lower()
            for n, row in re.findall(r"^\| (\d+)\w\w \| (.*) \|$", table, re.M)}


def test_every_subject_is_in_raos_own_list_for_that_house():
    rows = _rao_rows()
    assert set(rows) == set(HOUSE_SUBJECTS) == set(range(1, 13))
    for house, pool in HOUSE_SUBJECTS.items():
        for _subject, source in pool:
            assert source.lower() in rows[house], f"house {house}: {source!r} is not Rao's"


def test_no_subject_raises_what_a_daily_reading_must_not():
    said = " ".join(s + " " + w for pool in HOUSE_SUBJECTS.values() for s, w in pool).lower()
    for word in ("death", "disease", "enem", "imprison", "accident", "sex", "disgrace", "injur"):
        assert word not in said


def test_a_subject_does_not_come_back_tomorrow_or_on_the_moons_next_visit():
    start = date(2027, 1, 9)
    for house, pool in HOUSE_SUBJECTS.items():
        assert len(pool) == 4
        for back in (1, 2, 3, 27, 28):
            assert (subject_for(house, start.isoformat())
                    != subject_for(house, (start + timedelta(days=back)).isoformat())) or back == 28


def test_every_angle_is_a_karaka_of_its_line_and_a_word_grahas_md_gives_it():
    karakas = {a: k for a, k, _ in _AREA_KARAKAS + _READER_GROUPS}
    grahas = llm._DAY_LORD_SIGNIFIES     # pinned to grahas.md by test_rashifal_grounded_signals
    assert set(LINE_ANGLES) == set(READER_LABELS["en"])
    for label, pool in LINE_ANGLES.items():
        for planet, word, _topic in pool:
            assert planet in karakas[LINE_EVIDENCE[label]], (label, planet)
            assert re.search(rf"\b{word}\b", grahas[planet]), (planet, word)


def test_a_line_speaks_of_something_else_for_five_days_running():
    for label in LINE_ANGLES:
        seen = [angle_for(label, 3, (date(2027, 1, 9) + timedelta(days=i)).isoformat())
                for i in range(5)]
        assert len(set(seen)) == 5, label


def test_no_theme_of_one_day_is_on_any_line_the_next():
    """Trial of 2027-01-01: "have the courage to say what you feel" sat on the
    relationship line one day and the married line the next, and read as a repeat."""
    for sign in range(12):
        for i in range(10):
            days = [(date(2027, 1, 9) + timedelta(days=i + n)).isoformat() for n in (0, 1)]
            first, second = ({angle_for(label, sign, d)[1] for label in LINE_ANGLES} for d in days)
            assert not first & second, (sign, days, first & second)


def test_a_days_tone_is_announced_once_and_not_the_day_after():
    """Leo, 29 Dec 2026: the day is as hard as the day before, and the writer was
    still told to name it, so it named it on both."""
    block = llm._gochara_block(4, _transit(date(2026, 12, 29)))
    assert "AS YESTERDAY, and the reader was told so" in block
    tones = [llm._gochara_block(i, _transit(date(2026, 12, 30))) for i in range(12)]
    changed = [b for b in tones if "AS YESTERDAY, and the reader was told so" not in b]
    assert changed and all("DAY" in b and "never contradict it" not in b for b in changed)


def test_the_twelve_signs_get_twelve_different_subjects_on_one_day():
    tr = _transit(date(2026, 12, 29))
    subjects = [re.search(r"TODAY'S SUBJECT: (.*?) \(the Moon", llm._gochara_block(i, tr)).group(1)
                for i in range(12)]
    assert len(set(subjects)) == 12


def test_the_writer_is_told_which_verdicts_are_yesterdays():
    """Leo, 29 Dec 2026: nothing moved, so every line's evidence is the day before's."""
    block = llm._gochara_block(4, _transit(date(2026, 12, 29)))
    assert "SAME EVIDENCE AS YESTERDAY for: Work, Money, In a relationship" in block
    # Taurus the same day the Moon left a helping house for one that does not:
    # Family moved, so it is news and may be said.
    moved = [i for i in range(12)
             if "Family" not in (re.search(r"SAME EVIDENCE AS YESTERDAY for: (.*?)\. The reader",
                                           llm._gochara_block(i, _transit(date(2026, 12, 30))))
                                 or [None, ""])[1]]
    assert moved, "the Moon changed house on 30 Dec 2026, so some sign's Family line changed"


def test_a_bad_date_costs_the_rotation_and_not_the_reading():
    assert subject_for(1, "not a date") and angle_for("Work", 0, "")
    assert subject_for(13, "2027-01-09") is None and subject_for(None, "2027-01-09") is None
    assert angle_for("Nobody", 0, "2027-01-09") is None
