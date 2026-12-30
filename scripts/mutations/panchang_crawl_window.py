"""The panchang days crawlers are pointed at: a year either side of today, by the links and by robots.txt.
tests/test_panchang_crawl_window.py."""

_W = "src/astro_ai/panchang_window.py"
_S = "src/astro_ai/routes/seo.py"
_T = "src/astro_ai/templates/panchang.html"

MUTATIONS = [
    ("crawl window: every day is a link again, so the calendar has no end",
     _W, "return abs((day - today).days) <= DAYS_EACH_SIDE", "return True",
     "test_a_far_day_opens_for_a_person_and_offers_a_crawler_no_other_day"),
    ("crawl window: robots.txt no longer reaches past the links, so an old copy refuses a linked day",
     _W, "_ROBOTS_MARGIN_DAYS = 7", "_ROBOTS_MARGIN_DAYS = 0",
     "test_robots_allows_every_linked_day_whatever_the_date_is"),
    ("crawl window: robots.txt opens the whole panchang folder again",
     _S, '        "Disallow: /panchang/\\n"\n', "",
     "test_robots_closes_the_far_days_and_nothing_a_reader_searches_for"),
    ("crawl window: robots.txt closes the near days too",
     _S, '        f"{days}"\n', "",
     "test_every_panchang_address_in_the_sitemap_is_open_to_crawlers"),
    ("crawl window: 'Allow: /' goes first, where an older reader stops at it",
     _S, '        f"{days}"\n        "Disallow: /panchang/\\n"', '        "Allow: /\\n"\n        f"{days}"\n        "Disallow: /panchang/\\n"',
     "test_robots_closes_the_far_days_and_nothing_a_reader_searches_for"),
    ("crawl window: the days of a far month are links again",
     _T, "<{% if d.linked %}a href", "<{% if true %}a href",
     "test_a_far_day_opens_for_a_person_and_offers_a_crawler_no_other_day"),
    ("crawl window: the next-day link walks out of the window",
     _T, "{% if next_linked %}<a", "{% if true %}<a",
     "test_near_days_stay_links_and_the_edge_is_where_they_stop"),
]
