"""#1749 (slice 17): the date gate's "for Gujarat" source = the first Krishna Panchami at madhyahna in nija amanta Shravana.

Two rows on the gate edit itself. The resolver is an empirical fit to Drik Panchang for 2026-2028 (Tue 1 September 2026,
Sun 22 August 2027, Thu 10 August 2028), so the tests pin all three. Flipping the tithi index (19 Krishna Panchami to 20
Krishna Shashti) moves every year off Drik; swapping madhyahna for the sunrise reckoning is the near-miss that gives
2 September 2026 and is why 2026 is pinned. Written with the source so the new check is proven able to fail, not assumed."""

_GATE = "scripts/verify_learn_article_dates.py"
_PIN = "test_the_date_gate_resolves_the_gujarat_nag_pancham_day_drik_prints"

MUTATIONS = [
    ("#1749 gujarat source: the resolver looks for Krishna Shashti (index 20) instead of Krishna Panchami (19)",
     _GATE, "if lunar_dates._tithi_index_at_madhyahna(day) == 19:", "if lunar_dates._tithi_index_at_madhyahna(day) == 20:",
     _PIN),
    ("#1749 gujarat source: the resolver reckons the tithi at sunrise instead of madhyahna (2026 lands a day late)",
     _GATE, "if lunar_dates._tithi_index_at_madhyahna(day) == 19:", "if lunar_dates._tithi_index_at_sunrise(day) == 19:",
     _PIN),
]
