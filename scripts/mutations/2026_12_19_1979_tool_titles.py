"""#1979: tool-page titles fit 60 chars, keyword first."""

MUTATIONS = [
    ("#1979: the home title grows back to the 89-char brand + feature list",
     "src/astro_ai/templates/index.html",
     "Shubh Bhagya — Free Kundli, Rashifal, Panchang, Numerology{% endif %}{% endblock %}",
     "Shubh Bhagya — Free Kundli, Rashifal, Panchang, Numerology, Muhurat, Ask 3 Free Questions{% endif %}{% endblock %}",
     "test_tool_title_fits_the_serp_window_and_leads_with_its_keyword"),

    ("#1979: the Manglik title regains 'With Classical' (suffix pushes it to 74 chars)",
     "src/astro_ai/routes/dosha.py",
     'page_title="Free Manglik Dosh Check — Cancellation Rules",\n            page_lead',
     'page_title="Free Manglik Dosh Check — With Classical Cancellation Rules",\n            page_lead',
     "test_tool_title_fits_the_serp_window_and_leads_with_its_keyword"),

    ("#1979: the shortened today-branch title leaks into the dated /panchang/<iso> branch",
     "src/astro_ai/templates/panchang.html",
     "{% else %}Panchang {{ today_pretty }} — Tithi, Nakshatra, Rahu Kaal ({{ city_short }}){% endif %}",
     "{% else %}Today's Panchang {{ today_pretty }} — Tithi, Rahu Kaal{% endif %}",
     "test_a_dated_panchang_keeps_its_own_title"),
]
