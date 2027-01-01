"""#2430: the hub's remembered-sign line. Each row restores one way it could quietly stop working or turn unsafe."""

MUTATIONS = [
    ("#2430: the hub trusts any stored text instead of matching a card",
     "src/astro_ai/templates/rashifal_grid.html",
     "if (!a) return;",
     "if (!a) a = {querySelector: function () { return null; }, getAttribute: function () { return '/'; }};",
     "test_an_unknown_or_missing_sign_keeps_the_line_hidden"),
    ("#2430: Change no longer clears the stored sign",
     "src/astro_ai/templates/rashifal_grid.html",
     "try { localStorage.removeItem('bhagya_rashifal_sign'); } catch (e) {}",
     "",
     "test_change_clears_the_key_and_hides_the_line"),
    ("#2430: the line is visible in the server HTML",
     "src/astro_ai/templates/rashifal_grid.html",
     'class="no-print text-base text-bhagya-ink" hidden>',
     'class="no-print text-base text-bhagya-ink">',
     "test_hub_line_is_hidden_and_tagged"),
    ("#2430: a sign's page stops remembering its sign",
     "src/astro_ai/templates/rashifal_single.html",
     "localStorage.setItem('bhagya_rashifal_sign', {{ rashi_slug | tojson }})",
     "0",
     "test_sign_page_stores_its_slug_outside_the_spoken_reading"),
]
