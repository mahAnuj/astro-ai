"""#1636: the Griha Pravesh finder subtitle's count matches the rules it lists.
tests/test_griha_pravesh_criteria_count.py."""

MUTATIONS = [
    ("#1636: the Griha Pravesh subtitle says Seven criteria again while nine are listed",
     "src/astro_ai/muhurat.py",
     "Nine criteria + your chart, not developer-handover convenience.",
     "Seven criteria + your chart, not developer-handover convenience.",
     "test_griha_pravesh_subtitle_count_matches_the_rules_listed"),
]
