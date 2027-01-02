"""#2473 -- `fetch_ga4.py --daily` carries kundli_generated per day.
tests/test_ga4_daily_returning.py."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#2473: a no-traffic day reads 0 kundlis instead of null (guard dropped)",
     _GA, 'row["kundli_generated"] = None if (not ok_k or row.get("no_data")) else',
     'row["kundli_generated"] = None if (not ok_k) else',
     "test_kundli_generated_is_per_day_zero_on_a_traffic_day_and_null_on_a_no_traffic_day"),
    ("#2473: a traffic day with no kundli event reads null instead of 0",
     _GA, "else kundli.get(iso, 0)", "else kundli.get(iso)",
     "test_kundli_generated_is_per_day_zero_on_a_traffic_day_and_null_on_a_no_traffic_day"),
    ("#2473: the event-name filter points at another event",
     _GA, '"stringFilter": {"matchType": "EXACT", "value": "kundli_generated"}',
     '"stringFilter": {"matchType": "EXACT", "value": "page_view"}',
     "test_kundli_request_body_filters_on_the_exact_event_name"),
    ("#2473: the kundli request's ApiError is no longer caught (a failure kills the run)",
     _GA, "    except ApiError as e:\n        kundli_status =",
     "    except KeyError as e:\n        kundli_status =",
     "test_a_failing_kundli_request_is_null_and_leaves_the_other_fields"),
]
