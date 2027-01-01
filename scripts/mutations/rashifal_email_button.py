"""#2429: the rashifal pages' email button opens the box with the reader's sign chosen.

Each row restores one way the button could quietly stop working: no sign named on a sign's page, the click not
passing its own element, the selector overwritten after a choice, or the button dropped from the hub."""

MUTATIONS = [
    ("#2429: the click handler forgets to pass the button, so no sign is ever chosen",
     "src/astro_ai/templates/_subscribe_modal.html",
     "e.preventDefault(); showAndPrefill(el); }",
     "e.preventDefault(); showAndPrefill(); }",
     "test_the_click_chooses_the_sign_the_button_names"),
    ("#2429: the prefill overwrites a sign the reader already chose",
     "src/astro_ai/templates/_subscribe_modal.html",
     "if (!slug || !rashiSel || rashiSel.value !== 'all') return;",
     "if (!slug || !rashiSel) return;",
     "test_a_sign_already_chosen_is_not_overwritten"),
    ("#2429: the prefill writes a slug the selector has no option for",
     "src/astro_ai/templates/_subscribe_modal.html",
     "if (opts[i].value === slug) { rashiSel.value = slug; return; }",
     "{ rashiSel.value = slug; return; }",
     "test_an_unknown_sign_leaves_the_selector_on_all"),
    ("#2429: a sign's page stops naming its sign on the button",
     "src/astro_ai/templates/rashifal_single.html",
     ' data-subscribe-rashi="{{ rashi_slug }}"',
     "",
     "test_one_button_in_the_right_language"),
    ("#2429: the hub loses its button",
     "src/astro_ai/templates/rashifal_grid.html",
     "{{ t(lang, 'rashifal_email_cta') }}</button></p>",
     "</button></p>",
     "test_one_button_in_the_right_language"),
]
