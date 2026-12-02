"""#1570 items 2 and 3: Recent activity drops and counts a future-dated row, and one malformed
cycle `outcome`/`kind`/`minutes` costs a row, not the Agent source
(src/astro_ai/ops_activity.py). One area file, a literal list. Every row names the test in
tests/test_ops_activity.py that must go red.

Not here: the rows' `iso`/`when` text, which the existing 2d rows pin."""

M = "src/astro_ai/ops_activity.py"

MUTATIONS = [
    ("#1570 activity: a live merge dated in the future is listed (agent merged_at check off)",
     M,
     '''            if _future(dt, now):
                future += 1
                continue
            if _pos_int(r.get("pr")):''',
     '''            if False:
                future += 1
                continue
            if _pos_int(r.get("pr")):''',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: a cycle dated in the future is listed (agent started check off)",
     M,
     '''        if _future(dt, now):
            future += 1
            continue
        cands.append((dt, ts, _cycle_row, r))''',
     '''        if False:
            future += 1
            continue
        cands.append((dt, ts, _cycle_row, r))''',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: a workflow last run in the future is listed (workflow last_run check off)",
     M,
     '''        if _future(dt, now):
            future += 1
            continue
        pool[wf] =''',
     '''        if False:
            future += 1
            continue
        pool[wf] =''',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: a live failure dated in the future supersedes a real row (check off)",
     M,
     '''            if _future(dt, now):
                future += 1
                continue      # before it can supersede''',
     '''            if False:
                future += 1
                continue      # before it can supersede''',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: an issue created in the future is listed first (issue created check off)",
     M,
     '''        if _future(dt, now):
            future += 1
            continue
        cands.append((dt, r["created"], _issue_row, r))''',
     '''        if False:
            future += 1
            continue
        cands.append((dt, r["created"], _issue_row, r))''',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: the tolerance is zero, so a row four minutes ahead is dropped",
     M,
     "FUTURE_SKEW = timedelta(minutes=5)",
     "FUTURE_SKEW = timedelta(minutes=0)",
     "test_the_tolerance_keeps_a_row_five_minutes_ahead_and_drops_six"),
    ("#1570 activity: the tolerance is an hour, so a row six minutes ahead is kept",
     M,
     "FUTURE_SKEW = timedelta(minutes=5)",
     "FUTURE_SKEW = timedelta(minutes=60)",
     "test_the_tolerance_keeps_a_row_five_minutes_ahead_and_drops_six"),
    ("#1570 activity: a row exactly on the tolerance is dropped (> becomes >=)",
     M,
     "return dt - now.astimezone(IST) > FUTURE_SKEW",
     "return dt - now.astimezone(IST) >= FUTURE_SKEW",
     "test_the_tolerance_keeps_a_row_five_minutes_ahead_and_drops_six"),
    ("#1570 activity: future rows are dropped without being counted",
     M,
     "            future += fut",
     "            future += 0",
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: the future clause reads 'no readable time'",
     M,
     '(future, "dated in the future")',
     '(future, "no readable time")',
     "test_a_row_dated_beyond_the_tolerance_is_left_out_counted_and_never_the_newest"),
    ("#1570 activity: the skipped total leaves the future rows out",
     M,
     '"skipped": skipped + future,',
     '"skipped": skipped,',
     "test_unreadable_and_future_rows_are_counted_apart_and_each_named"),
    ("#1570 activity: an unhashable cycle outcome fails the whole Agent source (guard removed)",
     M,
     'state, word = _pick(_OUTCOMES, r.get("outcome"), ("unavailable", "outcome not recognised"))',
     'state, word = _OUTCOMES.get(r.get("outcome"), ("unavailable", "outcome not recognised"))',
     "test_an_unhashable_outcome_or_kind_costs_one_row_not_the_source"),
    ("#1570 activity: an unhashable cycle kind fails the whole Agent source (guard removed)",
     M,
     'label = _pick(_KIND_LABELS, r.get("kind"), "Agent cycle")',
     'label = _KIND_LABELS.get(r.get("kind"), "Agent cycle")',
     "test_an_unhashable_outcome_or_kind_costs_one_row_not_the_source"),
    ("#1570 activity: a malformed outcome is painted as a green 'shipped' (_pick default)",
     M,
     "return table.get(key, default) if isinstance(key, str) else default",
     'return table.get(key, default) if isinstance(key, str) else ("ok", "shipped")',
     "test_an_unhashable_outcome_or_kind_costs_one_row_not_the_source"),
    ("#1570 activity: an enormous minutes value raises OverflowError (guard reverted)",
     M,
     "and 0 <= m < 10**6:",
     "and m >= 0:",
     "test_a_cycle_with_an_enormous_minutes_value_builds_and_shows_no_minutes"),
]
