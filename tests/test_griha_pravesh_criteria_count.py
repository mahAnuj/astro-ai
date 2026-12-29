"""#1636: the Griha Pravesh finder's hero subtitle named a count of criteria ("Seven")
while its own `rules_summary` listed nine and the /learn article says nine. The subtitle's
number word must equal the number of rules the page lists. Constructed from the muhurat
data; no network, no LLM. Mutation rows: scripts/mutations/2026_12_29_1636_griha_pravesh_count.py.
"""
from astro_ai.muhurat import EVENT_LANDING

_WORDS = {"three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
          "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}


def test_griha_pravesh_subtitle_count_matches_the_rules_listed():
    page = EVENT_LANDING["griha_pravesh"]
    word = page["hero_subtitle"].split()[0].lower()
    assert word in _WORDS, f"subtitle should open with the criteria count, got {word!r}"
    assert _WORDS[word] == len(page["rules_summary"])
