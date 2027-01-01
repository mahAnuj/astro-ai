"""A reading that gives yesterday's advice again is caught, in both languages (2026-12-30).

Measured on 24-30 Dec 2026: no sentence repeated and about seven messages a day
did. The readings quoted here are the ones the site published for Leo.
"""
from __future__ import annotations

import importlib.util
from datetime import date, timedelta
from pathlib import Path

import pytest

from astro_ai import llm, rashifal_derive, rashifal_memory as rm

ROOT = Path(__file__).resolve().parents[1]


def _script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pr, brief, fetch = _script("publish_rashifal"), _script("rashifal_brief"), _script("fetch_rashifal_history")

DEC_26 = """Do one thing well today: finish something already started, and begin nothing new.

Keep plans plain and talk gentle.

Work: Work is heavy. Finish what is open and do not start anything large.
Money: Small support only. Keep spending to what you need.
Health: Support is low. Rest early and do not push through tiredness."""
DEC_27 = """This is a slow, tiring day. Pick two jobs, close them, and leave the rest.

Leave new plans for another day. Rest well after sunset.

Work: Work feels heavy. Finish a few small tasks and leave the rest.
Money: Mixed. Support is small, so avoid big spending.
Health: Energy is low. Rest, eat well and avoid hard effort."""
FRESH = """If a cousin has asked you for a phone number twice, send it now.

Work: Read the instructions before you guess.
Money: Check the tyre pressure and share a ride.
Health: Stretch your neck after long hours at a desk."""
HI_1 = """आज शरीर थका हुआ लग सकता है, इसलिए आराम करें और बहस से बचें, धीरे बोलें।

काम: काम की रफ़्तार धीमी है। अधूरा काम निपटाएँ।
पैसा: ख़र्च ज़रूरत भर का रखें।
सेहत: थकान रहेगी। समय पर खाना खाएँ और आराम करें।"""
HI_2 = """थकान आज भी साथ है। आराम करें, कम बोलें और नरमी रखें।

काम: रफ़्तार धीमी रहेगी। पुराना काम पूरा करें, नया शुरू न करें।
पैसा: फ़ालतू ख़र्च रोकें।
सेहत: नींद पूरी करें और समय पर खाना खाएँ।"""


def test_new_words_for_yesterdays_advice_are_a_repeat():
    found = rm.advice_repeats(DEC_27, [DEC_26])
    assert found and "yesterday's advice again" in found[0]
    assert "finish old work" in found[0] and "rest / eat on time" in found[0]


def test_hindi_is_checked_too():
    found = rm.advice_repeats(HI_2, [HI_1])
    assert found and "speak softly" in found[0] and "rest / eat on time" in found[0]


def test_a_reading_that_says_something_else_passes():
    assert rm.advice_repeats(FRESH, [DEC_27, DEC_26]) == []


#: Libra, from the trial of 2027-01-01: new advice each day, the same announcements.
STATE_1 = """The day mostly goes your way, but one part pulls at your purse.

Work: Ask a peer to share a hard task.
Money: Income is steady. Shared costs are fine.
In a relationship: Closeness is strong. Look at old photos together.
Students: Knowledge sticks fairly well. Ask one question you are curious about."""
STATE_2 = """Put screens away early. Money looks steady and most of the day goes your way.

Work: State your point plainly and confirm it in writing.
Money: Money holds steady. Buy one small pleasure without guilt.
In a relationship: Happiness comes easily. Spend unhurried time together.
Students: Your mind is clear. Study the hard part first."""
STATE_HI_1 = """आज का दिन कठिन है, इसे सीधे मान लीजिए। मन पर बोझ रह सकता है।

काम: दाम की बात पर एक बार पूछ लीजिए।
सेहत: ताक़त कम लग सकती है। थोड़ी देर बैठ जाइए।"""
STATE_HI_2 = """दिन कठिन है और मन में चिंता उठ सकती है। किसी की छोटी मदद कर दीजिए।

काम: जो काम सबसे ज़रूरी है, उसे ही हाथ में रखिए।
सेहत: शरीर थका लगे, तो भारी सामान न उठाइए।"""


@pytest.mark.parametrize("today, before, named", [
    (STATE_2, STATE_1, "money is steady"), (STATE_HI_2, STATE_HI_1, "the day is hard")])
def test_telling_the_reader_again_how_the_day_is_counts_as_a_repeat(today, before, named):
    found = rm.advice_repeats(today, [before])
    assert any("was told yesterday" in f and named in f for f in found), found
    assert "announced" in rm.told_block([before]) and named in rm.told_block([before])


def test_one_unchanged_state_may_be_said_again():
    once = "Money is steady.\n\nWork: Ring the person who owes you a reply."
    assert rm.advice_repeats(once, [STATE_1]) == []


@pytest.mark.parametrize("line", ["अगर समय मिले, तो एक चिट्ठी लिखिए।", "If there is time, write one letter."])
def test_lines_that_all_open_on_if_are_sent_back(line):
    labels = ("काम", "पैसा", "सेहत", "परिवार") if "अगर" in line else ("Work", "Money", "Health", "Family")
    body = "\n".join(f"{l}: {line}" for l in labels)
    assert any('on "if"' in f for f in rm.advice_repeats(body, [FRESH]))
    assert not any('on "if"' in f for f in rm.advice_repeats("\n".join(body.split("\n")[:2]), [FRESH]))


def test_advice_given_most_of_the_week_is_worn_out_even_after_a_day_off():
    week = [FRESH] + [DEC_27] * 5
    assert any("last seven days" in f for f in rm.advice_repeats(DEC_26, week))


def test_a_line_that_comes_back_almost_word_for_word_is_named():
    again = FRESH.replace("If a cousin", "If a friend")
    assert any(f.startswith("the Health line says what it said 3 day") for f in
               rm.advice_repeats(again, [DEC_27, DEC_26, FRESH]))


@pytest.mark.parametrize("previous", [[], [""], ["", "", ""]])
def test_no_history_means_no_verdict(previous):
    assert rm.advice_repeats(DEC_27, previous) == []
    assert rm.told_block(previous) == ""


def test_the_writer_sees_yesterday_whole_and_the_worn_advice_by_name():
    told = rm.told_block([DEC_27, DEC_26])
    assert "Pick two jobs, close them, and leave the rest." in told
    assert "2 days ago: Do one thing well today" in told
    assert "rest / eat on time / you are tired (2 of 2 days)" in told


def test_the_backup_writer_gets_the_names_and_not_the_text():
    told = rm.told_block([DEC_27, DEC_26], brief=True)
    assert "rest / eat on time" in told and "Pick two jobs" not in told
    assert len(told) < 700


def _day(body):
    return "\n\n".join(f"## {a['en']} / {a['sa']}\n\n{body}" for a in llm._RASHI_ANCHORS)


def test_the_brief_carries_the_last_days_and_survives_without_them(tmp_path):
    (tmp_path / "2026-12-28-en.txt").write_text(_day(DEC_27), encoding="utf-8")
    _key, with_it = brief.build("en", "2026-12-29", "leo", tmp_path)
    assert "ALREADY READ" in with_it and "Pick two jobs, close them" in with_it
    _key, without = brief.build("en", "2026-12-29", "leo", None)
    assert "ALREADY READ" not in without and "## Leo / Simha" in without


def _run(monkeypatch, tmp_path, *extra):
    doc = tmp_path / "out.txt"
    doc.write_text(_day(DEC_27), encoding="utf-8")
    hist = tmp_path / "history"
    hist.mkdir()
    (hist / "2026-12-28-en.txt").write_text(_day(DEC_26), encoding="utf-8")
    monkeypatch.setattr(pr, "validate", lambda *a: [])
    monkeypatch.setattr(pr.storage, "get", lambda k: None)
    monkeypatch.setattr("sys.argv", ["publish_rashifal.py", "--lang", "en", "--date", "2026-12-29",
                                     "--file", str(doc), "--history", str(hist), "--dry-run", *extra])
    return pr.main()


def test_the_writer_is_sent_back_and_the_publisher_is_not_stopped(monkeypatch, tmp_path, capsys):
    assert _run(monkeypatch, tmp_path, "--repeats", "rewrite") == 3
    out = capsys.readouterr().out
    assert "REWRITE" in out and "Leo: gives" in out and "12 of 12 signs say" in out


def test_a_repeat_never_costs_the_day(monkeypatch, tmp_path, capsys):
    assert _run(monkeypatch, tmp_path) == 0
    assert "to rewrite" in capsys.readouterr().out


def test_history_survives_a_change_of_prompt(monkeypatch, tmp_path):
    """The storage key carries a fingerprint of the prompt, so the readings from
    before a prompt change are under the old name."""
    old = "rashifal/2027-01-08-hi-v4093f8a21.txt"
    monkeypatch.setattr(fetch.storage, "get", lambda k: "## old" if k == old else None)
    assert fetch.fetch("2027-01-09", tmp_path) == 1
    assert (tmp_path / "2027-01-08-hi.txt").read_text() == "## old"


def test_an_unreadable_bucket_costs_the_memory_and_not_the_night(monkeypatch, tmp_path):
    def boom(_k):
        raise RuntimeError("403")
    monkeypatch.setattr(fetch.storage, "get", boom)
    assert fetch.fetch("2027-01-09", tmp_path) == 0


def test_the_backup_writer_is_told_yesterday_and_a_failed_read_is_survived(monkeypatch):
    seen = []
    monkeypatch.setattr(llm, "_generate_rashifal_single",
                        lambda a, *args: seen.append(args[-1]) or f"## {a['en']}\n\nx")
    monkeypatch.setattr(llm, "_build_rashifal_day_signals", lambda *a: [])
    monkeypatch.setattr(llm, "format_transit_for_prompt", lambda t: "")
    monkeypatch.setattr(llm, "_gochara_block", lambda i, t: "")
    llm.generate_rashifal(None, "2027-01-09", Path("p"), previous=lambda: {4: DEC_27})
    assert sum("ALREADY TOLD YESTERDAY" in s for s in seen) == 1

    def boom():
        raise RuntimeError("bucket down")
    assert llm.generate_rashifal(None, "2027-01-09", Path("p"), previous=boom)


def test_yesterday_is_read_under_yesterdays_name(monkeypatch):
    asked = []
    monkeypatch.setattr(rashifal_derive, "_durable_get", lambda k: asked.append(k) or _day(FRESH))
    got = rashifal_derive.yesterdays_readings("en", "2027-01-09")
    assert len(got) == 12 and asked[0].startswith("rashifal/2027-01-08-en-")


def test_history_is_newest_first(tmp_path):
    for back in (1, 3):
        d = (date(2027, 1, 9) - timedelta(days=back)).isoformat()
        (tmp_path / f"{d}-en.txt").write_text(_day(f"day {back}"), encoding="utf-8")
    h = rashifal_derive.load_history(tmp_path, "en", "2027-01-09")
    assert [bool(d) for d in h] == [True, False, True, False, False, False, False]
    assert h[0][0] == "day 1"
