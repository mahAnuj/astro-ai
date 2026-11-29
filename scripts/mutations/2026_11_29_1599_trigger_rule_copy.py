"""#1599: the Rahu, Kaal Sarp and Pitru Dosh remedies pages state no rule for when a
Trimbakeshwar Nagbali or a Gaya visit is needed, in headings, summaries, FAQs or body copy.
vedic_reference.md section 3.4 records no Trimbakeshwar trigger and the corpus holds no Gaya fact.

Each row restores one removed claim and names the test that must go red. Anchors are the NEW
wording, each occurring exactly once in its file."""

_T = "src/astro_ai/templates/learn/"
_REG = "src/astro_ai/learn_registry.py"
_RAHU = _T + "rahu-remedies.html"
_KSD = _T + "kaal-sarp-dosh-remedies.html"
_PITRU = _T + "pitru-dosh-remedies.html"
_TEMPLATES = "test_no_template_carries_a_banned_phrase"
_ARTICLES = "test_no_learn_article_field_carries_a_banned_phrase"
_TRIGGER = "test_trigger_rules_for_trimbakeshwar_and_gaya_are_not_stated"
_GAYA_FAQ = "test_gaya_faq_states_no_trigger_rule"

MUTATIONS = [
    ("#1599: the rahu-remedies summary says Trimbakeshwar Nagbali is 'for severe cases' again",
     _REG,
     "Saturday charity, and Trimbakeshwar Nagbali (we cite no source for any rule on when it is needed). This guide walks the 7",
     "Saturday charity, and — for severe cases — Trimbakeshwar Nagbali. This guide walks the 7",
     _ARTICLES),
    ("#1599: the rahu-remedies llm_summary says Nagbali is 'for severe cases' again",
     _REG,
     "(7) Trimbakeshwar Nagbali (no cited rule for when it is needed)\\n• Presiding deity: Durga",
     "(7) Trimbakeshwar Nagbali for severe cases\\n• Presiding deity: Durga",
     _ARTICLES),
    ("#1599: the rahu-remedies H2 says Nagbali is for severe Kaal Sarp / heavy Rahu affliction again",
     _RAHU,
     "<h2>6. Trimbakeshwar Nagbali Puja</h2>",
     "<h2>6. Trimbakeshwar Nagbali Puja — for severe Kaal Sarp / heavy Rahu affliction</h2>",
     _TRIGGER),
    ("#1599: the kaal-sarp-dosh-remedies summary says Nagbali is 'for severe cases' again",
     _REG,
     "with Trimbakeshwar Nagbali (we cite no source for any rule on when it is needed). This guide walks seven",
     "with Trimbakeshwar Nagbali for severe cases. This guide walks seven",
     _ARTICLES),
    ("#1599: the kaal-sarp-dosh-remedies llm_summary says Nagbali is 'for severe cases' again",
     _REG,
     "(5) Trimbakeshwar Nagbali Puja (no cited rule for when it is needed), (6)",
     "(5) Trimbakeshwar Nagbali Puja for severe cases, (6)",
     _ARTICLES),
    ("#1599: the kaal-sarp-dosh-remedies H2 says Nagbali is 'for severe cases' again",
     _KSD,
     "<h2>5. Trimbakeshwar Nagbali Puja</h2>",
     "<h2>5. Trimbakeshwar Nagbali Puja — for severe cases</h2>",
     _TRIGGER),
    ("#1599: the kaal-sarp-dosh-remedies body calls Nagbali the traditional 'big remedy' for full KSD again",
     _KSD,
     "<p>The <strong>Nagbali + Kalsarp Shanti puja at Trimbakeshwar Jyotirlinga</strong> in Nashik district, Maharashtra, is a puja offered for KSD. We cite no source for any rule on when it is needed. Details:</p>",
     "<p>The traditional \"big remedy\" for full KSD is the <strong>Nagbali + Kalsarp Shanti puja at Trimbakeshwar Jyotirlinga</strong> in Nashik district, Maharashtra. Details:</p>",
     _TEMPLATES),
    ("#1599: the kaal-sarp-dosh-remedies list says to include tri-pindi shraddha if Pitru Dosh is present again",
     _KSD,
     "<li>Tri-pindi shraddha may be offered alongside it; we cite no source for when that is needed</li>",
     "<li>Include tri-pindi shraddha if Pitru Dosh also present</li>",
     _TEMPLATES),
    ("#1599: the kaal-sarp-dosh-remedies closing paragraph says to save the pilgrimage for when you are certain again",
     _KSD,
     "We cite no source for any rule on when a Trimbakeshwar pilgrimage is needed; if you choose to go, give it the time to do it well.",
     "Save the Trimbakeshwar pilgrimage for when you're certain and have the time to do it well.",
     _TEMPLATES),
    ("#1599: the 'Can I do KSD remedy at home' FAQ says to save the pilgrimage for when you are certain again",
     _REG,
     "We cite no source for any rule on when a Trimbakeshwar pilgrimage is needed; if you choose to go, give it the time to do it well.\"}",
     "Save the Trimbakeshwar pilgrimage for when you're certain of the diagnosis and have the time to do it well.\"}",
     _ARTICLES),
    ("#1599: the pitru-dosh-remedies 'In short' callout says Gaya is 'for serious cases' again",
     _PITRU,
     "and pilgrimage to Gaya for tri-pindi shraddha (we cite no source for any rule on when it is needed).",
     "and — for serious cases — pilgrimage to Gaya for tri-pindi shraddha.",
     _TEMPLATES),
    ("#1599: the pitru-dosh-remedies section 4 says 'for serious Pitru Dosh' the classical prescription is Gaya again",
     _PITRU,
     "<p>A traditional observance is a <strong>pilgrimage to Gaya (Bihar)</strong> to perform tri-pindi shraddha at the Vishnupad temple. We cite no source for any rule on when it is needed, and none that ranks it against the other remedies here.</p>",
     "<p>For serious Pitru Dosh — chronic obstacles, repeated pattern across generations, or specific classical signatures — the classical prescription is a <strong>pilgrimage to Gaya (Bihar)</strong> to perform tri-pindi shraddha at the Vishnupad temple. This is regarded as the most complete Pitru Dosh remedy in Sanatana Dharma.</p>",
     _TEMPLATES),
    ("#1599: the pitru-dosh-remedies summary says Gaya tri-pindi is 'for serious cases' again",
     _REG,
     "and Gaya tri-pindi shraddha (we cite no source for any rule on when it is needed). This guide walks the traditional",
     "and Gaya tri-pindi shraddha for serious cases. This guide walks the traditional",
     _ARTICLES),
    ("#1599: the 'Do I need to go to Gaya?' FAQ says 'Only for serious Pitru Dosh' again",
     _REG,
     "We cite no source for any rule on when a Gaya visit is needed, so we do not say that you need one.",
     "Only for serious Pitru Dosh — chronic career/marriage/children obstacles, repeated pattern across generations.",
     _GAYA_FAQ),
    ("#1599: the 'Do I need to go to Gaya?' FAQ says annual Pitru Paksha observance is often sufficient again",
     _REG,
     "We cite no source for whether annual Pitru Paksha observance is enough on its own.",
     "Consistent annual Pitru Paksha observance is often sufficient.",
     _GAYA_FAQ),
    ("#1599: the pitru-dosh-remedies llm_summary says Gaya tri-pindi is 'for serious cases' again",
     _REG,
     "(4) Gaya tri-pindi shraddha (no cited rule for when it is needed), (5)",
     "(4) Gaya tri-pindi shraddha for serious cases, (5)",
     _ARTICLES),
]
