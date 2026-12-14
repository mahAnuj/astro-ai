"""#1560: a row dropped from an ops panel is counted on that panel -- the trend days on the Issue-flow
panel, the stripped gsc rows in the organic footer. tests/test_ops_series_row_tolerance.py."""

_D = "src/astro_ai/ops_data.py"
_T = "src/astro_ai/ops_trends.py"
_H = "src/astro_ai/templates/admin_ops.html"

_LINE = ("    {% if F and F.skipped_days %}<p class=\"lbl\" style=\"color:var(--open)\">{{ F.skipped_days }} "
         "day{{ '' if F.skipped_days == 1 else 's' }} left out of the chart and the counts: "
         "unreadable counts in issues.json.</p>{% endif %}\n")

MUTATIONS = [
    ("#1560: _organic stops adding the rows _traffic_view stripped, so the footer undercounts again",
     _T, "        skipped += _int(tr.get(\"gsc_dropped\")) or 0\n",
     "        skipped += 0\n",
     "test_ops_trends_footer_counts_the_null_gsc_rows_the_view_stripped"),
    ("#1560: _traffic_view reports no dropped gsc rows",
     _D, '        "gsc_dropped": gsc_dropped,\n',
     '        "gsc_dropped": 0,\n',
     "test_gsc_dropped_counts_the_non_dict_rows_and_gsc_rows_stays_dict_only"),
    ("#1560: the skipped-days line prints even when no day was left out",
     _H, "{% if F and F.skipped_days %}<p class=\"lbl\"", "{% if True %}<p class=\"lbl\"",
     "test_the_backlog_panel_is_silent_when_no_day_was_left_out"),
    ("#1560: the skipped-days line is deleted, so a dropped trend day is silent again",
     _H, _LINE, "",
     "test_the_backlog_panel_says_how_many_trend_days_were_left_out"),
]
