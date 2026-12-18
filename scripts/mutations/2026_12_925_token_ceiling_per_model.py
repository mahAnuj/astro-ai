"""#925: the token-ceiling finding judges ONE Groq model's day against the per-model 200k TPD, not the
all-models sum. Each row re-breaks one piece of that and names the test that must go red."""

_S = "src/astro_ai/llm_stats.py"
_D = "scripts/detect_ops_regressions.py"

MUTATIONS = [
    ("#925: the per-model day sum drops the output side",
     _S, '''                                          + _as_int(r.get("input_tokens"))
                                          + _as_int(r.get("output_tokens")))''',
     '''                                          + _as_int(r.get("input_tokens")))''',
     "test_the_peak_is_the_largest_single_groq_model_and_leaves_openai_out"),
    ("#925: the bucket is keyed by the full provider|model key, so groq and groq120 no longer merge",
     _S, 'day_models[model_name] = (day_models.get(model_name, 0)',
     'day_models[str(mkey)] = (day_models.get(str(mkey), 0)',
     "test_groq_and_groq120_on_the_same_model_share_one_bucket"),
    ("#925: the detector prefers the all-models peak again",
     _D, 'peak, peak_day = llm.get("peak_day_model_tokens"), llm.get("peak_day_model_date")',
     'peak, peak_day = llm.get("peak_day_measured_tokens"), llm.get("peak_day_measured")',
     "test_token_ceiling_stays_quiet_when_the_total_is_split_across_models"),
    ("#925: a day with no per-model split is no longer an unsplit candidate (an old spike is silenced)",
     _S, '''        elif day_meas > 0:
            cand_name, cand = None, day_meas''',
     '''        elif day_meas > 0:
            cand_name, cand = None, 0''',
     "test_a_day_without_a_per_model_split_is_an_unsplit_candidate_not_silence"),
]
