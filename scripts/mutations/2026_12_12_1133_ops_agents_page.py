"""#1133 slice 5, template half: the Agents tab's roster and loop scorecards in
templates/admin_ops.html. One area file, a literal list. Every row names the test
(tests/test_ops_agents_page.py) that must go red. The data rows are in
2026_12_12_1133_ops_agents.py and the route rows in 2026_12_12_1133_ops_agents_route.py.

Not here, and why:
 * the colours, the table's look, the dot's shape and whether 375px has a horizontal page scroll:
   browser-only. They were looked at in headless Chromium by hand (light and dark, 375x812 and
   1280x800, `document.documentElement.scrollWidth <= viewport`), not in a gate. A mutant on a
   colour or a width in the second <style> would survive every test here, apart from a literal
   colour or an undefined token, which the rows below do kill.
 * the tab-gated block is invisible to `verify_contrast` gate 6 (it reads the FIRST <style>)."""

T = "src/astro_ai/templates/admin_ops.html"

_SC_H2 = ('<h2 id="sc-h">Loop scorecards{% if T and T.state == \'ok\' %} <span class="lbl">'
          '{{ T.window.label }}</span>\n      <span class="age" title="from measurements/loop.json, '
          'ending {{ T.window.ends_iso }}">to {{ T.window.ends_text }}</span>{% endif %}</h2>\n'
          '    <div class="body">\n    {% if not T %}\n')

MUTATIONS = [
    ("#1133 agents page: the Per agent cell is deleted from every metric row",
     T, "<td>{{ m.per_agent }}</td></tr>", "</tr>",
     "test_every_metric_row_has_a_definition_an_n_a_window_and_per_agent"),
    ("#1133 agents page: the Definition cell is deleted from every metric row",
     T, "<td>{{ m.definition }}</td>", "",
     "test_every_metric_row_has_a_definition_an_n_a_window_and_per_agent"),
    ("#1133 agents page: the n cell is deleted from every metric row",
     T, "<td>{{ m.n_text }}</td>", "",
     "test_every_metric_row_has_a_definition_an_n_a_window_and_per_agent"),
    ("#1133 agents page: the Window cell is deleted from every metric row",
     T, "<td>{{ m.window_text }}</td>", "",
     "test_every_metric_row_has_a_definition_an_n_a_window_and_per_agent"),
    ("#1133 agents page: a not-measurable value is printed as 0",
     T, "<td>{{ m.value_text }}</td>", "<td>{{ '0' if m.state == 'nm' else m.value_text }}</td>",
     "test_a_not_measurable_metric_is_never_printed_as_zero"),
    ("#1133 agents page: the roster State drops its word, so the dot's colour is the only signal",
     T, '<i aria-hidden="true"></i>{{ r.state_word }}</span>', '<i aria-hidden="true"></i></span>',
     "test_a_state_is_a_word_beside_the_dot_never_colour_alone"),
    ("#1133 agents page: a chip for a group no agent is in",
     T, 'aria-label="Filter the roster by group">\n        {%- for c in T.roster.filters %}',
     'aria-label="Filter the roster by group">\n        <a class="win" href="?tab=agents&amp;window=7&amp;grp=operate">operate: 0</a>\n'
     '        {%- for c in T.roster.filters %}',
     "test_the_roster_has_a_row_per_card_and_the_chips_add_up"),
    ("#1133 agents page: the second <style> loses its tab guard, so six tabs carry its bytes",
     T, "{% if tab == 'agents' %}<style>\n.as-bar", "{% if True %}<style>\n.as-bar",
     "test_the_agents_style_and_panels_are_on_no_other_tab"),
    ("#1133 agents page: the Loop scorecards h2 is only drawn when the file is readable",
     T, _SC_H2, _SC_H2.replace('<h2 id="sc-h">', "{% if T and T.state == 'ok' %}<h2 id=\"sc-h\">", 1)
     .replace("{% endif %}</h2>\n    <div", "{% endif %}</h2>{% endif %}\n    <div", 1),
     "test_every_state_renders_both_h2s_with_words_and_no_table"),
    ("#1133 agents page: a roster link is built from the agent's name, not from a repo URL",
     T, '<tr><td>{% if r.url %}<a href="{{ r.url }}">', '<tr><td>{% if r.url %}<a href="{{ r.name }}">',
     "test_every_href_is_a_repo_link_or_an_agents_tab_query_and_none_is_empty"),
    ("#1133 agents page: a roster name is printed unescaped",
     T, "{% else %}{{ r.name }}{% endif %}</td><td>{{ r.group }}",
     "{% else %}{{ r.name|safe }}{% endif %}</td><td>{{ r.group }}",
     "test_hostile_file_strings_are_escaped_and_never_become_a_class_or_a_link"),
    ("#1133 agents page: the state class is built from the group string, not the closed state word",
     T, '<span class="rs-s {{ r.state }}">', '<span class="rs-s {{ r.group }}">',
     "test_a_state_is_a_word_beside_the_dot_never_colour_alone"),
    ("#1133 agents page: a metric row takes a good colour class",
     T, '<tr class="m-{{ m.state }}">', '<tr class="m-{{ m.state }}{{ \' good\' if m.state == \'ok\' }}">',
     "test_no_good_or_bad_word_or_status_colour_on_a_metric"),
    ("#1133 agents page: the unclassified sentence is dropped",
     T, '<p class="sub" role="status">{{ T.unclassified.text }}</p>', "",
     "test_the_unclassified_row_is_counted_in_one_sentence_and_in_no_card"),
    ("#1133 agents page: the repo-wide regression line is dropped",
     T, '<p class="sub" role="status">{{ T.regression_repo.text }}</p>', "",
     "test_the_repo_wide_line_is_labelled_and_the_billing_note_says_list_price"),
    ("#1133 agents page: a pooled 'all loops' line is added under the cards",
     T, '<p class="sub" role="status">{{ T.unclassified.text }}</p>',
     '<p class="sub" role="status">All loops: {{ T.loops|sum(attribute=\'n\') }} cycles.</p>'
     '<p class="sub" role="status">{{ T.unclassified.text }}</p>',
     "test_no_pooled_all_loops_line"),
    ("#1133 agents page: a literal colour in the second <style>",
     T, ".as-src{margin-left:6px;font:400 12px/1.4 var(--mono);color:var(--ink-mute)}",
     ".as-src{margin-left:6px;font:400 12px/1.4 var(--mono);color:#888888}",
     "test_the_agents_style_block_is_tokens_only_and_every_token_is_defined"),
    ("#1133 agents page: a token the page never defines in the second <style>",
     T, ".as-t a{color:var(--link)}", ".as-t a{color:var(--link-text)}",
     "test_the_agents_style_block_is_tokens_only_and_every_token_is_defined"),
    ("#1133 agents page: the scorecard table takes `.loops` back, so every metric name is uppercase 12px dim",
     T, '<table class="as-t sc-t">', '<table class="loops as-t sc-t">',
     "test_the_roster_and_scorecard_tables_are_not_dot_loops"),
    ("#1133 agents page: the roster table takes `.loops` back",
     T, '<table class="as-t rs-t">', '<table class="loops as-t rs-t">',
     "test_the_roster_and_scorecard_tables_are_not_dot_loops"),
]
