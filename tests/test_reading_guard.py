"""reading_guard: what a written reading may not say is taken out by code (owner, 2026-12-30).

Seen live: a chart that is not in Sade Sati was sent to the Sade Sati article, and a dasha reading gave a mantra no source of
ours holds. These run on text alone, with no app, chart or model.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from astro_ai import reading_guard as G

SRC = Path(__file__).resolve().parents[1] / "src/astro_ai"
CLEAN = ["The day looks calm. Rest well by 10.30 PM.", "दिन शांत रहेगा। आराम करें।",
         "A 7-year plan needs care. So does a 75 year old.", "Om Prakash, today suggests patience.", "शनिवार को आराम करें।"]


@pytest.mark.parametrize("bad", [
    "Sade Sati is in its peak now.", "This is your sadhe-sati.", "यह साढ़े साती का समय है।", "यह साढ़े साती का समय है।",
    "यह साढ़ेसाती का समय है।", "This seven-and-a-half-year period asks patience.", "यह साढ़े सात साल का दौर है।",
    "For depth on this 7.5-year cycle, see /learn/sade-sati/", "Read → /learn/career-during-sade-sati/"])
def test_every_way_of_naming_sade_sati_is_taken_out(bad):
    assert G.without_sade_sati(f"Work goes well. {bad} Rest at night.", "today") == "Work goes well. Rest at night."
    assert G.without_sade_sati(f"Work goes well.\n\n{bad}", "today") == "Work goes well."


@pytest.mark.parametrize("text", CLEAN)
def test_a_clean_text_comes_back_as_it_was(text):
    assert G.without_sade_sati(text, "x") == text
    assert G.without_mantra_words(text, "x") == text
    assert G.without_mantras_or_gems(text, "x") == text


@pytest.mark.parametrize("bad", [
    "Chant the Shani Gayatri Mantra 108 times.", "शनि गायत्री मंत्र का जप करें।", "ॐ शं शनैश्चराय नमः बोलें।",
    "Om Sham Shanaishcharaya Namah.", "Wear a blue sapphire.", "नीलम पहनें।", "A gemstone may help."])
def test_the_dasha_prose_names_no_mantra_or_stone(bad):
    assert G.without_mantras_or_gems(f"Steady work helps. {bad}", "dasha") == "Steady work helps."


def test_only_the_words_of_a_mantra_go_from_an_answer():
    kept = "A mantra is best learned from someone who knows it."
    assert G.without_mantra_words(f"{kept} Say Om Sham Shanaishcharaya Namah daily.", "ask") == kept


def test_a_heading_left_with_nothing_under_it_goes_too():
    text = "## Work\nGo slow.\n\n## Health\nSade Sati is on.\n\n## Mind\nBe kind."
    assert G.without_sade_sati(text, "monthly") == "## Work\nGo slow.\n\n## Mind\nBe kind."


def test_our_own_bhakoot_rule_is_not_given_to_the_tradition():
    for bad in ("The classical tradition sees Bhakoot Dosha here.", "The tradition warns of friction at home.",
                "शास्त्रीय परंपरा में यह भकूट दोष है।"):
        assert G.without_borrowed_authority(f"They care for each other. {bad}", "matching") == "They care for each other."
    for fine in ("Nadi Dosha is a classical concern about health.", "यह नाड़ी दोष की शास्त्रीय चिंता है।",
                 "By Bhagya's own convention, not a classical one, Bhakoot counts zero.", "Mangal Dosh has traditional cancellations."):
        assert G.without_borrowed_authority(fine, "matching") == fine


def test_the_closing_link_is_chosen_by_code():
    model = "A calm day.\n\nFor depth on this 7.5-year cycle, see /learn/sade-sati/"
    out = G.with_guide(model, G.outlook_guide(False), "today")
    assert out == "A calm day.\n\n" + G.DASHA_GUIDE
    assert "/learn/sade-sati/" in G.outlook_guide(True)
    known = frozenset({"gochar-2027-planetary-transits"})
    assert G.outlook_guide(False, 2027, known) == "Read our 2027 planetary transits guide → /learn/gochar-2027-planetary-transits/"
    assert G.outlook_guide(False, 2028, known) == G.DASHA_GUIDE
    assert G.outlook_guide(True, 2027, known) == G.SADE_SATI_GUIDE


def _slugs() -> set[str]:
    return set(re.findall(r'^\s+slug="([a-z0-9-]+)"', (SRC / "learn_registry.py").read_text(encoding="utf-8"), re.M))


@pytest.mark.parametrize("path", sorted((SRC / "prompts").glob("*.txt")) + [SRC / "reading_guard.py"], ids=lambda p: p.name)
def test_every_article_a_prompt_names_exists(path):
    """matching.txt sent readers to /learn/kundali-matching-ashtakoot/, which was a 404. It opens the article now."""
    from astro_ai.learn_registry import ALSO_KNOWN_AS

    assert set(ALSO_KNOWN_AS.values()) <= _slugs() and not set(ALSO_KNOWN_AS) & _slugs()
    named = set(re.findall(r"/learn/([a-z0-9][a-z0-9-]*[a-z0-9])/", path.read_text(encoding="utf-8")))
    assert named <= _slugs() | set(ALSO_KNOWN_AS), named - _slugs()


@pytest.mark.parametrize("path", sorted((SRC / "prompts").glob("*.txt")), ids=lambda p: p.name)
def test_no_prompt_uses_a_persons_name_as_an_example(path):
    """The match prompt's example named two people, and a reading called a real person by one of those names."""
    assert not re.search(r"\b(Anuj|Priya|Rahul|Asha|Ravi|Neha|Amit)\b", path.read_text(encoding="utf-8"))
