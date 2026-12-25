"""#2217 -- the planet-to-yoga lookup on /learn/panch-mahapurush-yoga/ is pinned cell by cell
against chart._PMP_QUALIFYING_SIGNS. Each row edits one cell and names the test that must go red."""

_PAGE = "src/astro_ai/templates/learn/panch-mahapurush-yoga.html"

MUTATIONS = [
    ("pmp lookup: the Hamsa row drops Cancer",
     _PAGE,
     '<td class="py-2 whitespace-nowrap">Sagittarius, Pisces, Cancer</td>',
     '<td class="py-2 whitespace-nowrap">Sagittarius, Pisces</td>',
     "test_five_rows_in_order_each_planet_with_its_chart_py_signs"),
    ("pmp lookup: the Malavya row swaps Pisces for Aries",
     _PAGE,
     '<td class="py-2 whitespace-nowrap">Taurus, Libra, Pisces</td>',
     '<td class="py-2 whitespace-nowrap">Taurus, Libra, Aries</td>',
     "test_five_rows_in_order_each_planet_with_its_chart_py_signs"),
    ("pmp lookup: the Sasa row swaps Libra for Leo",
     _PAGE,
     '<td class="py-2 whitespace-nowrap">Capricorn, Aquarius, Libra</td>',
     '<td class="py-2 whitespace-nowrap">Capricorn, Aquarius, Leo</td>',
     "test_three_rows_typed_independently"),
    ("pmp lookup: the sentence's 4th house becomes the 5th",
     _PAGE,
     "in the 1st, 4th, 7th or 10th house from the Lagna. Saturn's yoga",
     "in the 1st, 5th, 7th or 10th house from the Lagna. Saturn's yoga",
     "test_the_sentence_names_exactly_the_kendra_houses"),
]
