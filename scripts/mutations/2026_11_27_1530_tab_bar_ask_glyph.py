"""#1530: the mobile tab bar's icons are drawn, never typed characters."""

MUTATIONS = [
    ("#1530: the Ask tab's glyph goes back to the fullwidth question mark (empty box without a CJK font)",
     "src/astro_ai/templates/_tab_bar.html",
     '<span class="text-[13px] leading-tight">{{ _hindi',
     '<span aria-hidden="true">{{ "？" if label == "Ask" }}</span><span class="text-[13px] leading-tight">{{ _hindi',
     "test_ask_tab_glyph_is_ascii_question_mark"),
]
