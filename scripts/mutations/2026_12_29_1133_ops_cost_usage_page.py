"""#1133 slice 7b: the template half of the Claude plan quota and App LLM usage panels
(src/astro_ai/templates/admin_ops.html). Each row re-breaks one rule and the named test must go
red: a file's string is autoescaped, the panels sit on Cost & Usage only, both headings are fixed
literals, and the token total says how many calls it covers."""

_T = "src/astro_ai/templates/admin_ops.html"

MUTATIONS = [
    ("#1133 7b: a route name from the file is rendered |safe (markup injection)",
     _T, '<td class="ax-h">{{ r.route }}</td>', '<td class="ax-h">{{ r.route|safe }}</td>',
     "test_hostile_route_and_workflow_strings_render_inert"),
    ("#1133 7b: the two panels render on every Analytics sub-tab",
     _T, "{% if tab == 'analytics' and a_sub == 'cost' and analytics.cost %}",
     "{% if tab == 'analytics' %}",
     "test_no_other_tab_or_sub_carries_either_panel"),
    ("#1133 7b: the App LLM usage heading is conditional on the file's state",
     _T, '<h2 id="lu-h">App LLM usage <span',
     '<h2 id="lu-h">{% if LU.state == \'ok\' %}App LLM usage{% endif %} <span',
     "test_unavailable_keeps_both_headings_names_the_file_and_prints_no_number"),
    ("#1133 7b: the 'summed over N of M calls' sentence is no longer printed",
     _T, "Output tokens: <b>{{ LU.tokens_out_text }}</b>. {{ LU.tokens_note }}",
     "Output tokens: <b>{{ LU.tokens_out_text }}</b>.",
     "test_the_committed_data_renders_the_numbers_the_files_hold"),
]
