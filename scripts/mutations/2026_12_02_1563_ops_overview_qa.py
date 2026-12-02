"""#1563: Overview wording from the #1133 slice-2c QA round. One area file, a literal list.
Every row names the test (tests/test_ops_loop_health.py or tests/test_ops_loop_health_page.py)
that must go red."""

_H = "src/astro_ai/ops_loop_health.py"
_T = "src/astro_ai/templates/admin_ops.html"

MUTATIONS = [
    ("#1563: a success with no usable run time reads ok again (the age guard is dropped)",
     _H,
     '    elif concl == "success" and age["hours"] is None:\n',
     '    elif False:\n',
     "test_website_success_with_no_usable_run_time_is_watch_not_ok"),
    ("#1563: the Agent health header says '1 cards · 1 groups' again",
     _H,
     '''        "header": (f"{len(cards)} card{'' if len(cards) == 1 else 's'} · "
                   f"{len(groups)} group{'' if len(groups) == 1 else 's'}"),''',
     '''        "header": f"{len(cards)} cards · {len(groups)} groups",''',
     "test_header_is_singular_for_one_card_and_one_group"),
    ("#1563: the unavailable Agent health return drops the skipped count again",
     _H,
     '                "skipped_text": skipped_text, "href": href, "groups": []}',
     '                "skipped_text": "", "href": href, "groups": []}',
     "test_all_cards_skipped_keeps_the_count_in_the_unavailable_branch"),
    ("#1563: the skipped line sits inside the template's else again, so it never renders unavailable",
     _T,
     '''      {% if AH.href %}<a href="{{ AH.href }}">Agents &rarr;</a>{% endif %}</p>
    {% endif %}
    {% if AH.skipped_text %}<p class="sub" role="status"><b>{{ AH.skipped_text }}.</b></p>{% endif %}
''',
     '''      {% if AH.href %}<a href="{{ AH.href }}">Agents &rarr;</a>{% endif %}</p>
    {% if AH.skipped_text %}<p class="sub" role="status"><b>{{ AH.skipped_text }}.</b></p>{% endif %}
    {% endif %}
''',
     "test_all_skipped_cards_render_the_count_under_the_unavailable_reason"),
]
