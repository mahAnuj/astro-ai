"""The footer's one credit line names the builder and links to his site, in both languages. tests/test_footer_credit.py."""

_P = "src/astro_ai/templates/base.html"
_T = "test_the_footer_credits_the_builder_once_with_a_link_to_his_site"

MUTATIONS = [
    ("footer credit: the English line loses its link",
     _P, 'Built by <a href="https://anujmahajan.com"', 'Built by <a href="/about"', _T),
    ("footer credit: the Hindi line loses its link",
     _P, 'इसे <a href="https://anujmahajan.com"', 'इसे <a href="/about"', _T),
]
