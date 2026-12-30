"""2026-12-30: a link we hand to WhatsApp carries three fixed words, so a visit from it can be counted."""

_PY = "src/astro_ai/share_links.py"
_T = "src/astro_ai/templates/"
_ALL = "test_every_whatsapp_link_in_a_template_is_marked"
_KUNDLI = "test_a_shared_kundli_and_the_invite_in_its_place_are_marked"

MUTATIONS = [
    ("shared links: the medium is a word GA4 files under Unassigned", _PY,
     "utm_medium=social", "utm_medium=chat", "test_the_mark_is_three_fixed_words"),
    ("shared links: the mark goes after the hash, where it is never read", _PY,
     """return f"{page}{'&' if '?' in page else '?'}{SHARE_MARK}{hash_}{part}\"""",
     """return f"{url}{'&' if '?' in page else '?'}{SHARE_MARK}\"""",
     "test_the_mark_goes_in_the_query_and_before_the_hash"),
    ("shared links: a sign's card is shared unmarked", _T + "_rashifal_card_content.html",
     "url=counted_share(site_url ~ permalink)", "url=(site_url ~ permalink)", _ALL),
    ("shared links: a sign's page is shared unmarked", _T + "rashifal_single.html",
     "url=counted_share(site_url ~ self_path)", "url=(site_url ~ self_path)", _ALL),
    ("shared links: a year story is shared unmarked", _T + "_rashifal_year_stories.html",
     "counted_share(site_url ~ year_page.path ~ '#' ~ slug)", "(site_url ~ year_page.path ~ '#' ~ slug)", _ALL),
    ("shared links: an article is shared unmarked", _T + "learn_article_base.html",
     "counted_share(site_url ~ '/learn/' ~ article.slug ~ '/')", "(site_url ~ '/learn/' ~ article.slug ~ '/')", _ALL),
    ("shared links: a kundli is shared unmarked", _T + "result.html",
     "        url += '?' + shareMark;\n", "", _KUNDLI),
    ("shared links: the invite shared in a kundli's place is unmarked", _T + "result.html",
     "{{ counted_share('https://shubhagya.com/') | tojson }}", "'https://shubhagya.com/'", _KUNDLI),
    ("shared links: a link between our own pages is marked, which splits the reader's visit", _T + "rashifal_single.html",
     """t(lang, 'rashifal_all_12') }}</a>""",
     """t(lang, 'rashifal_all_12') }}</a><a href="{{ counted_share('/rashifal') }}"></a>""",
     "test_only_links_that_leave_the_site_are_marked"),
]
