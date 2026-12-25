"""#2191 -- the Ascendant-to-7th-lord table on /learn/7th-lord-placement-marriage-guide/ is pinned row by
row against chart.RASHI_LORDS. Each row edits one lord cell and names the test that must go red."""

_PAGE = "src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html"

MUTATIONS = [
    ("7th lord by Ascendant: the Leo-rising row says Sun instead of Saturn",
     _PAGE,
     'whitespace-nowrap">Leo</th><td class="py-2 pr-3 whitespace-nowrap">Aquarius</td><td class="py-2 whitespace-nowrap">Saturn</td>',
     'whitespace-nowrap">Leo</th><td class="py-2 pr-3 whitespace-nowrap">Aquarius</td><td class="py-2 whitespace-nowrap">Sun</td>',
     "test_every_row_is_the_opposite_sign_and_its_lord"),
    ("7th lord by Ascendant: the Capricorn-rising row says Mars instead of Moon",
     _PAGE,
     'whitespace-nowrap">Capricorn</th><td class="py-2 pr-3 whitespace-nowrap">Cancer</td><td class="py-2 whitespace-nowrap">Moon</td>',
     'whitespace-nowrap">Capricorn</th><td class="py-2 pr-3 whitespace-nowrap">Cancer</td><td class="py-2 whitespace-nowrap">Mars</td>',
     "test_every_row_is_the_opposite_sign_and_its_lord"),
]
