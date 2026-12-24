"""#2123: the festival card links the article whose slug year matches the date it prints.
Exercised by tests/test_learn_article_year_2123.py. One area file, a literal list
(test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("learn_article_for: the year check is dropped, the first slug match wins again",
     "src/astro_ai/festival_registry.py",
     "            elif str(on.year) in years:\n                return article\n",
     "            elif True:\n                return article\n",
     "test_no_card_links_an_article_of_another_year_than_its_date"),
    ("next_with_articles: the festival date is not passed, so the lookup is year-blind",
     "src/astro_ai/festival_registry.py",
     "article = learn_article_for(fest, fest_date)",
     "article = learn_article_for(fest)",
     "test_next_with_articles_obeys_the_same_rule"),
    ("slug year pattern: only a trailing year is read, so a span slug loses its first year",
     "src/astro_ai/festival_registry.py",
     '_SLUG_YEAR_RE = re.compile(r"-(20\\d\\d)(?=-|$)")',
     '_SLUG_YEAR_RE = re.compile(r"-(20\\d\\d)$")',
     "test_a_span_slug_is_eligible_in_both_years"),
]
