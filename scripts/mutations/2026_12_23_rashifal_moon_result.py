"""Rashifal: the Moon's per-house result (2026-12-23). tests/test_rashifal_moon_result.py.

Each row breaks one link in the chain that makes today's reading differ from
yesterday's: the lookup, the house that selects the text, the line reaching the
model, and the two refusals that keep a bad read from shipping a stale or
partial table.
"""

_L = "src/astro_ai/llm.py"
_K = "src/astro_ai/knowledge_lookup.py"

MUTATIONS = [
    # The line never reaches the model: the whole feature, silently absent.
    ("rashifal moon: the result line is not sent to the model",
     _L, '        f"{_moon_result_line(entries)}"\n', "",
     "test_the_moons_own_house_selects_the_text_on_two_different_days"),

    # The house is ignored, so every day reads the 1st — fluent, and always the
    # same. This is the defect the feature exists to remove, re-created.
    ("rashifal moon: the house is ignored and the 1st is always used",
     _L, "        result = knowledge_lookup.moon_gochara_result(house)",
     "        result = knowledge_lookup.moon_gochara_result(1)",
     "test_a_third_house_day_gets_the_third_houses_text"),

    # The model is no longer told to lead with it, so the daily ingredient is
    # present and ignored.
    ("rashifal moon: the lead instruction is dropped",
     _L, 'f"Lead with the day\'s quality, drawn from this, unless WHAT CHANGED says otherwise; "',
     'f"with this one input among many; "',
     "test_the_line_tells_the_model_to_lead_with_it_and_not_to_quote_it"),

    # The softening clause is dropped, so the lead instruction again orders a
    # harm or payment forecast the tone rules forbid (QA FAIL at 3db5373).
    ("rashifal moon: the tendency-not-a-warning clause is dropped",
     _L, 'f"is a tendency, never a promise or a warning: forecast no accident, "',
     'f"is a fact: forecast the accident, "',
     "test_the_line_is_a_tendency_and_yields_to_the_shape_and_tone_rules"),

    # A partial table is accepted, so the line vanishes for some houses only.
    ("rashifal moon: a partial knowledge table is accepted",
     _K, "    if set(rows) != set(range(1, 13)):", "    if False:",
     "test_a_partial_table_is_treated_as_unreadable"),

    # An out-of-range house is no longer refused.
    ("rashifal moon: a house outside 1-12 is no longer refused",
     _K,
     "    if not isinstance(house, int) or isinstance(house, bool) or not 1 <= house <= 12:\n"
     "        return None",
     "    pass",
     "test_a_house_outside_one_to_twelve_is_refused"),

    # An unreadable knowledge file raises into the reading instead of dropping
    # the line -- the degradation this feature promises.
    ("rashifal moon: a failed knowledge read escapes into the reading",
     _L, "    except Exception:  # noqa: BLE001 - a knowledge read must not fail the call\n"
         "        return \"\"",
     "    except ZeroDivisionError:\n        return \"\"",
     "test_a_lookup_that_raises_drops_the_line"),
]
