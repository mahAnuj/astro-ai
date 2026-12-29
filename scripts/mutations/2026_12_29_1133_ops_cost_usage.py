"""#1133 slice 7b: the Cost & Usage sub-tab's Claude plan quota and App LLM usage views
(src/astro_ai/ops_analytics.py) and the route that feeds them. Each row re-breaks one rule and the
named test must go red: null is never 0, a hit rate needs consistent counts, every list is capped
before its rows are built, a non-finite quota reads "not reported", and the two files are read on
the Cost sub-tab only."""

_A = "src/astro_ai/ops_analytics.py"
_R = "src/astro_ai/routes/admin.py"

MUTATIONS = [
    ("#1133 7b: a null total token count prints 0 instead of 'not measured'",
     _A, '"tokens_in_text": _num(_count(doc.get("total_input_tokens")), "not measured"),',
     '"tokens_in_text": _num(_count(doc.get("total_input_tokens")), "0"),',
     "test_null_totals_print_not_measured_and_not_zero"),
    ("#1133 7b: the hit rate is no longer guarded for zero calls (a division by zero)",
     _A, "if calls is None or hits is None or calls <= 0 or hits > calls:",
     "if calls is None or hits is None or hits > calls:",
     "test_an_inconsistent_count_has_no_hit_rate"),
    ("#1133 7b: more hits than calls is accepted and given a rate over 100%",
     _A, "if calls is None or hits is None or calls <= 0 or hits > calls:",
     "if calls is None or hits is None or calls <= 0:",
     "test_an_inconsistent_count_has_no_hit_rate"),
    ("#1133 7b: the route list is no longer capped before its rows are built",
     _A, 'key=lambda r: -(_count(r.get("calls")) or 0))[:MAX_ROUTES]',
     'key=lambda r: -(_count(r.get("calls")) or 0))',
     "test_a_hostile_hundred_thousand_routes_is_capped_with_the_count_left"),
    ("#1133 7b: a quota figure that is not a number reads 0% instead of 'not reported'",
     _A, 'if isinstance(v, bool) or not isinstance(v, (int, float)):\n        return NOT_REPORTED',
     'if isinstance(v, bool) or not isinstance(v, (int, float)):\n        return "0%"',
     "test_a_figure_that_is_not_a_quota_fraction_reads_not_reported_never_zero"),
    ("#1133 7b: the NaN guard on a quota fraction is removed (round(nan) raises)",
     _A, '    if isinstance(v, float) and not math.isfinite(v):\n        return NOT_REPORTED\n', '',
     "test_nan_in_every_reading_does_not_raise_and_prints_not_reported"),
    ("#1133 7b: the route reads llm-usage.json on every sub-tab, not only Cost",
     _R, '        if a_sub == "impact":\n            impact_doc = await',
     '        llm_doc = await asyncio.to_thread(ops_data._fetch, "llm-usage.json")\n'
     '        if a_sub == "impact":\n            impact_doc = await',
     "test_the_cost_files_are_fetched_only_on_the_cost_sub_and_lessons_only_on_impact"),
    ("#1133 7b: the '+N more routes' count is dropped",
     _A, '"routes_more": len(routes or []) - len(rows)', '"routes_more": 0',
     "test_a_hostile_hundred_thousand_routes_is_capped_with_the_count_left"),
]
