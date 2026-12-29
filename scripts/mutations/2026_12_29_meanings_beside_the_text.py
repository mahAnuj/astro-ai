"""Redesign, step 3: meanings beside the text (tests/test_meanings_beside_the_text.py)."""

_M = "src/astro_ai/meanings.py"
_T = "src/astro_ai/templates/learn_article_base.html"

MUTATIONS = [
    ("meanings: the note goes in before its block and splits it", _M,
     "out += [html[last:end], _note(fresh, lang)]\n            last,", "out += [html[last:end - 1], _note(fresh, lang)]\n            last,",
     "test_no_article_loses_or_changes_a_single_letter"),
    ("meanings: a word is explained every time", _M,
     "            said.add(m.word)\n", "",
     "test_no_article_loses_or_changes_a_single_letter"),
    ("meanings: headings and verses get notes", _M,
     'if not (tag in _BLOCKS or "callout" in cls):', "if False:",
     "test_where_a_note_would_be_noise_there_is_none"),
    ("meanings: an article about a word explains it in its own margin", _M,
     "said, since, notes = [], 0, set(skip), APART, 0", "said, since, notes = [], 0, set(), APART, 0",
     "test_a_page_about_a_word_does_not_explain_it_in_the_margin"),
    ("meanings: notes on every line", _M,
     "if fresh is None and since >= APART:", "if fresh is None:",
     "test_two_notes_are_never_crowded"),
    ("meanings: a dated festival page gets notes inside its text", _T,
     "{% set _own_words = article.path or article.slug[-4:].isdigit() %}", "{% set _own_words = false %}",
     "test_a_dated_festival_page_keeps_to_its_own_sentences_and_explains_its_words_after_them"),
    ("meanings: on a computer the notes sit in the text's column", _T,
     ".learn-text > .tika { grid-column: 2;", ".learn-text > .tika { grid-column: 1;",
     "test_on_a_computer_the_notes_stand_in_a_margin_and_the_text_keeps_its_column"),
    ("meanings: a reader who chose Hindi gets the note in English", _M,
     'if lang == "hi" else', 'if lang == "xx" else',
     "test_a_reader_who_chose_hindi_gets_the_meaning_in_hindi"),
]
