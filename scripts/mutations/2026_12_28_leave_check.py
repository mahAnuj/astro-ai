"""The weekly leave check: which page readers leave, and what a fix must show (2026-12-28).

docs/decisions/2026-12-28-weekly-leave-check.md. tests/test_leave_check.py."""

_GA = "scripts/fetch_ga4.py"
_LC = "scripts/leave_check.py"
_WF = ".github/workflows/agent-discover.yml"
_COUNT = "test_a_page_is_its_people_and_how_many_of_them_reached_a_second_page"
_ASKED = "test_the_second_page_request_leaves_out_the_page_itself_and_direct"

MUTATIONS = [
    ("leaving: automated Direct traffic is counted as readers", _GA,
     'LEAVING_SKIP_CHANNELS = ("Direct", "Unassigned")', 'LEAVING_SKIP_CHANNELS = ("Unassigned",)', _COUNT),
    ("leaving: a saved chart's address is written to the file", _GA,
     'path.startswith(("/r/", "/admin"))', 'path.startswith("/admin")', "test_no_saved_chart_or_admin_address_is_written"),
    ("leaving: the page itself counts as the second page", _GA,
     '_not(_one_of("pagePath", same | {NOT_SET, ""})),', '_not(_one_of("pagePath", {NOT_SET, ""})),', _ASKED),
    ("leaving: the other spelling of the same page counts as the second page", _GA,
     'same = p["raw"] | {path, path.rstrip("/") + "/"}', "same = {path}", _ASKED),
    ("leaving: opening your sign from the daily hub counts as a second page", _GA,
     "        if path in SAME_STEP:\n", "        if False:\n", "test_opening_your_sign_from_the_daily_hub_is_not_a_second_page"),
    ("leaving: the year's rashifal does not count as a second page", _GA,
     'SIGN_PAGE = r"(/hi)?/rashifal/[a-z]+/?"', 'SIGN_PAGE = r"(/hi)?/rashifal/[a-z0-9]+/?"',
     "test_opening_your_sign_from_the_daily_hub_is_not_a_second_page"),
    ("leaving: engaged readers who went on are counted as having left", _GA,
     'after_reading = min(max(p["engaged"] - went_on, 0), left)', 'after_reading = min(p["engaged"], left)', _COUNT),
    ("leave check: a reader who got a quick answer is counted as lost", _LC,
     'lost = row["left_quickly"] if answer else row["left"]', 'lost = row["left"]',
     "test_a_reader_who_got_a_quick_answer_is_not_a_reader_lost"),
    ("leave check: the year's rashifal is read as a quick answer", _LC,
     "rashifal(/[a-z]+)?|panchang", "rashifal(/.*)?|panchang", "test_which_pages_are_opened_for_a_quick_answer"),
    ("leave check: a page is picked on too little data", _LC,
     "enough = [c for c in rows if c[\"enough_data\"]]", "enough = rows", "test_too_little_data_is_said_and_nothing_is_picked"),
    ("leave check: a page with a handful of visits passes the arithmetic", _LC,
     'row["sessions"] >= MIN_SESSIONS and rise <= MAX_RISE', "rise <= MAX_RISE", "test_too_little_data_is_said_and_nothing_is_picked"),
    ("leave check: a busy page gets a target too small to matter", _LC,
     "rate + max(rise, MIN_RISE)", "rate + rise", "test_the_target_is_a_rise_the_traffic_can_show_and_never_a_token_one"),
    ("leave check: a page is picked again while its fix is being scored", _LC,
     'free = [c for c in enough if c["path"] not in busy]', "free = enough", "test_a_page_whose_fix_is_open_or_being_scored_is_left_alone"),
    ("leave check: a second run in the week picks a second page", _LC,
     "    if recent:\n", "    if False:\n", "test_one_pick_a_week_even_when_the_run_happens_twice"),
    ("leave check: anyone's issue can stop the pick", _LC,
     '(i.get("user") or {}).get("login") not in TRUSTED', "False", "test_a_strangers_issue_does_not_steer_the_pick"),
    ("leave check: earlier picks that could not be read count as none", _LC,
     "    if issues is None:\n", "    if False:\n", "test_when_the_earlier_picks_cannot_be_read_nothing_is_picked"),
    ("leave check: a run that ignored it leaves no trace in the report", _LC,
     "if have and HEADING not in have:", "if False:", "test_a_report_that_says_nothing_about_the_check_gets_its_table"),
    ("leave check: a failed fetch stops the whole weekly run", _WF,
     "      - name: Pick the page where readers leave\n        continue-on-error: true\n",
     "      - name: Pick the page where readers leave\n",
     "test_discover_runs_the_check_before_the_agent_and_cannot_be_failed_by_it"),
]
