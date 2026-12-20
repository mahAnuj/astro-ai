"""#1133 slice 7a / #2012: the Analytics tab's template half (`templates/admin_ops.html`).
Each row breaks one rule the page states and names the test that must go red.
tests/test_ops_analytics_page.py, tests/test_ops_tab_shell.py, tests/test_ops_failures_page.py."""

_T = "src/astro_ai/templates/admin_ops.html"

MUTATIONS = [
    ("#1133 analytics page: the current sub-tab chip loses aria-current",
     _T, '''aria-label="Analytics views">
    {%- for l in analytics.sub_links %}
    <a class="win{{ ' on' if l.current }}" href="{{ l.href }}"{% if l.current %} aria-current="true"{% endif %}>''',
     '''aria-label="Analytics views">
    {%- for l in analytics.sub_links %}
    <a class="win{{ ' on' if l.current }}" href="{{ l.href }}">''',
     "test_the_chip_row_has_three_links_and_exactly_one_current"),
    ("#1133 analytics page: an Impact count chip loses its word (a bare number)",
     _T, "<li><b>{{ c.n }}</b> {{ c.label }}</li>", "<li><b>{{ c.n }}</b></li>",
     "test_every_verdict_word_prints_with_its_number_in_the_fixed_order"),
    ("#1133 analytics page: the confidence sentence is dropped from the verdicts panel",
     _T, '      <p class="ax-meta" role="status">{{ V.confidence.text }}.</p>\n', "",
     "test_every_verdict_word_prints_with_its_number_in_the_fixed_order"),
    ("#1133 analytics page: the hidden text table behind the chart is empty",
     _T, "{% for r in O.table %}<tr><td>", "{% for r in [] %}<tr><td>",
     "test_the_organic_number_is_the_sum_of_the_last_seven_rows_and_the_table_is_the_series"),
    ("#1133 analytics page: a verdict headline from the file is marked safe",
     _T, '<td class="ax-h">{{ r.headline }}</td>', '<td class="ax-h">{{ r.headline|safe }}</td>',
     "test_hostile_strings_render_inert"),
    ("#1133 analytics page: the ax- style block loses its tab guard",
     _T, "{% if tab == 'analytics' %}<style>\n.ax-subs{", "{% if true %}<style>\n.ax-subs{",
     "test_the_ax_style_block_is_tab_gated_tokens_only_and_every_token_is_defined"),
    ("#1133 analytics page: a literal colour in the ax- style block",
     _T, ".ax-more{margin:10px 0 0;font-size:13px;color:var(--ink-dim)}",
     ".ax-more{margin:10px 0 0;font-size:13px;color:#888}",
     "test_the_ax_style_block_is_tab_gated_tokens_only_and_every_token_is_defined"),
    ("#1133 analytics page: the Organic traffic heading is only drawn when the number is ok",
     _T, """<h2 id="ox-h">Organic traffic <span class="lbl">""",
     """<h2 id="ox-h">{% if H.state == 'ok' %}Organic traffic {% endif %}<span class="lbl">""",
     "test_no_gsc_file_keeps_the_heading_and_says_so_in_words_with_no_number"),
    ("#1133 analytics page: Google index status and Traffic show on every sub-tab",
     _T, "{% if tab == 'analytics' and a_sub == 'overview' %}", "{% if tab == 'analytics' %}",
     "test_each_analytics_sub_tab_shows_exactly_its_panels"),
    ("#1133 analytics page: the tokens panel shows on every sub-tab",
     _T, """{% if tab == 'analytics' and a_sub == 'cost' %}
  {# ── What the loop's Claude tokens bought""", """{% if tab == 'analytics' %}
  {# ── What the loop's Claude tokens bought""",
     "test_each_analytics_sub_tab_shows_exactly_its_panels"),
    ("#1133 analytics page: the Cost panel shows on every sub-tab",
     _T, """{% if tab == 'analytics' and a_sub == 'cost' %}
    {# ── Cost. Nulls stay null.""", """{% if tab == 'analytics' %}
    {# ── Cost. Nulls stay null.""",
     "test_each_analytics_sub_tab_shows_exactly_its_panels"),
    ("#2012 page: the gate prints no red-of-open sentence",
     _T, '{% if G.summary %}<p class="sub">{{ G.summary }}.</p>{% endif %}', "",
     "test_the_gate_prints_the_summary_and_caps_a_row_with_a_plus_n_more_count"),
    ("#2012 page: a capped gate row no longer says how many PRs it left out",
     _T, "{% if r.more %} <span class=\"fi-mn\">+{{ r.more }} more</span>{% endif %}", "",
     "test_the_gate_prints_the_summary_and_caps_a_row_with_a_plus_n_more_count"),
    ("#2012 page: the phone rule hides the Bar column with display:none, dropping it from the accessibility tree",
     _T, ".fi-t:not(.fi-g) th:nth-child(4),.fi-t:not(.fi-g) td:nth-child(4){position:absolute;",
     ".fi-t:not(.fi-g) th:nth-child(4),.fi-t:not(.fi-g) td:nth-child(4){display:none;position:absolute;",
     "test_the_phone_rule_takes_the_bar_column_out_of_layout_without_display_none"),
]
