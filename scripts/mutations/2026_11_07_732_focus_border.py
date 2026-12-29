"""#732: the focused form-field border is >= 3:1 (WCAG 1.4.11), not the turmeric's 1.70:1."""

MUTATIONS = [
    ("#732: the focus border is turmeric (1.70:1 on white)",
     "src/astro_ai/templates/base.html",
     "    border-color: #37406B;\n",
     "    border-color: #F6BE2C;\n",
     "test_served_page_carries_a_focus_border_rule_that_passes_3_to_1"),
    ("#732: the override rule is removed from the page",
     "src/astro_ai/templates/base.html",
     'input[class*="focus:border-bhagya-turmeric"]:focus,\n',
     'input[class*="focus:border-bhagya-turmeric-x"]:focus,\n',
     "test_served_page_carries_a_focus_border_rule_that_passes_3_to_1"),
    ("#732: the override paints a form field's border on the header's language picker",
     "src/astro_ai/templates/base.html",
     ':not([name="lang"]):focus',
     ':focus',
     "test_language_picker_keeps_its_saffron_border_on_the_night_nav"),
]
