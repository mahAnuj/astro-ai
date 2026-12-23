"""Rashifal contract eval (2026-12-23). tests/test_eval_rashifal_prompt.py.

The eval's failure mode is a check that silently stops catching things, so the
rows break the checks themselves and the two deliberate NON-firings.
"""

_F = "scripts/eval_rashifal_prompt.py"

MUTATIONS = [
    # THE CHECK THE JUDGE CANNOT DO. Neutered, the eval still reports clean on a
    # reading that denies a sourced classical claim.
    ("rashifal eval: the sourced-claim contradiction check never fires",
     _F, '        if phrase not in (moon_result or "").lower():\n            continue',
     "        continue",
     "test_denying_a_sourced_result_is_a_failure_in_either_language"),

    # Silence becomes a failure, which would push a money sentence into every
    # reading -- the uniformity the SHAPE rule exists to break.
    ("rashifal eval: silence about a sourced result is treated as a denial",
     _F, '    out["contradicts moon"] = ""\n',
     '    out["contradicts moon"] = "no mention" if moon_result else ""\n',
     "test_silence_about_a_sourced_result_is_not_a_failure"),

    # The body-length floor stops being checked, so a two-line reading passes.
    ("rashifal eval: the 110-170 word body rule stops being enforced",
     _F, '    out["body length"] = "" if 110 <= words <= 170 else f"{words} words, want 110-170"',
     '    out["body length"] = ""',
     "test_the_self_test_passes"),

    # A planet name in the prose is the prompt's first STRICT OUTPUT RULE.
    # Re-anchored 2026-12-23: the check gained a second pass over
    # PLANET_ADJECTIVES, so the two-line anchor no longer resolved.
    ("rashifal eval: a named graha in the prose is no longer caught",
     _F, '    out["planet leak"] = ", ".join(leaked) if leaked else ""',
     '    out["planet leak"] = ""',
     "test_the_self_test_passes"),

    # The adjective pass alone, which is the gap a live reading exposed.
    ("rashifal eval: a planet named by its adjective stops being caught",
     _F, '    leaked += [a for a in PLANET_ADJECTIVES if re.search(rf"\\b{a}\\b", body, re.IGNORECASE)]\n',
     "",
     "test_the_self_test_passes"),

    # Only the English body is read, so the Hindi line that actually carried the
    # 2026-12-24 contradiction goes unseen.
    ("rashifal eval: the contradiction check reads only the English body",
     _F, "            hit = pat.search(reading)", "            hit = pat.search(body)",
     "test_denying_a_sourced_result_is_a_failure_in_either_language"),
]
