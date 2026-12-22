"""Rashifal 'what changed since yesterday' (2026-12-22). tests/test_rashifal_day_change.py."""

_F = "src/astro_ai/llm.py"

MUTATIONS = [
    ("rashifal day-change: same-verdict house moves lead again",
     _F, 'if o and o["house"] != e["house"] and o["verdict"] != e["verdict"]:',
     'if o and o["house"] != e["house"]:',
     "test_a_house_change_with_the_same_verdict_is_not_a_lead"),
    ("rashifal day-change: the block is not sent to the model",
     _F, '        f"{_day_change_block(rashi_index, transit)}"\n', "",
     "test_the_change_reaches_the_gochara_block_the_model_receives"),
    ("rashifal day-change: moved area counts dropped",
     _F, '            head += f"  Per-area counts that moved: {\', \'.join(areas)}.\\n"',
     "            pass",
     "test_moved_area_counts_are_listed"),
]
