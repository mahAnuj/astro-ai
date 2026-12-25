"""The /festivals Related guides come from the printed-year card rows (#2142)."""

_F = "src/astro_ai/routes/festivals.py"
_T = "test_no_guide_is_linked_when_no_article_covers_the_printed_year"

MUTATIONS = [
    ("festivals related guides: a row with no article for the printed year still makes a card",
     _F,
     'f["slug"] == _slug and f.get("learn_url")',
     'f["slug"] == _slug',
     "test_a_festival_row_with_no_article_for_its_printed_year_makes_no_guide_card"),
    ("festivals related guides: the Diwali card is not built",
     _F,
     '("diwali", "The five days',
     '("diwali-x", "The five days',
     "test_the_2027_guides_are_linked_when_the_cards_print_2027"),
]
