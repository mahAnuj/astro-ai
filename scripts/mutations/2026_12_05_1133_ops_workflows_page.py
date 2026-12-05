"""#1133 slice 4b, step 3: the Workflows tab's three panels in templates/admin_ops.html (the
ring, the table and Deployments). One area file, a literal list. Every row names the test
(tests/test_ops_workflows_page.py) that must go red. The data rows are in
2026_12_05_1133_ops_workflows.py.

Not here, and why:
 * the colours, the ring's look, the legend wrapping and whether 375px has a horizontal scroll:
   browser-only. They were looked at in headless Chromium by hand (light and dark, 375x812 and
   1280x800, `document.documentElement.scrollWidth <= 375`), not in a gate. A mutant on a CSS
   rule would survive every test here.
 * dropping the `{% if r.url %}` / `{% if r.sha_url %}` guards: the collector's dict only ever
   holds a valid URL for a row that survives validation, so the guard is unreachable with real
   data and the mutant is equivalent; `test_no_empty_anchor_and_no_empty_href_on_the_tab` reads
   the result."""

T = "src/astro_ai/templates/admin_ops.html"

MUTATIONS = [
    ("#1133 workflows page: the ring loses its aria-label, so a screen reader gets a silent image",
     T,
     'role="img" aria-label="{{ D.aria }}">',
     'role="img">',
     "test_the_ring_is_an_img_whose_label_names_window_units_total_and_every_count"),
    ("#1133 workflows page: the ring's table is no longer a plain table in the hidden div",
     T,
     '<div class="vh"><table>\n          <caption>{{ D.caption }}</caption>',
     '<div class="vh"><table hidden>\n          <caption>{{ D.caption }}</caption>',
     "test_the_hidden_table_carries_the_labels_numbers"),
    ("#1133 workflows page: the visible caption loses its source",
     T,
     "<figcaption>{{ D.caption }} Source: <code>{{ D.source }}</code>{% if D.as_of %}, {{ D.as_of }}{% endif %}.</figcaption>",
     "<figcaption>{{ D.caption }}{% if D.as_of %} {{ D.as_of }}{% endif %}.</figcaption>",
     "test_the_visible_caption_names_period_units_and_source"),
    ("#1133 workflows page: the Deployments label calls verify-production runs 'deployed'",
     T,
     '<span class="lbl">{{ P.label }}</span>{% endif %}</h2>',
     '<span class="lbl">deployed: {{ P.label }}</span>{% endif %}</h2>',
     "test_deployments_say_verify_production_runs_and_never_deployed"),
    ("#1133 workflows page: the Paused chip prints a count of 0 instead of 'unavailable'",
     T,
     '''aria-current="true"{% endif %} href="{{ c.href }}">{{ c.label }}</a>
        {%- endfor %}
      </span></div>
      <p class="sub" role="status" style="margin:0 0 12px">''',
     '''aria-current="true"{% endif %} href="{{ c.href }}">{{ c.label if c.count is not none else '0' }}</a>
        {%- endfor %}
      </span></div>
      <p class="sub" role="status" style="margin:0 0 12px">''',
     "test_filter_chips_are_links_with_one_current_and_paused_says_unavailable"),
    ("#1133 workflows page: a Deployments row prints the SHA text unescaped (|safe)",
     T,
     '<a href="{{ r.sha_url }}">{{ r.sha }}</a>',
     '<a href="{{ r.sha_url }}">{{ r.sha|safe }}</a>',
     "test_nothing_from_the_file_is_marked_safe_in_the_new_block"),
]
