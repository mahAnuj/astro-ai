"""#2176 -- the Sade Sati dates-by-Moon-sign table on /learn/sade-sati/ is pinned cell by cell
against the ephemeris. Each row edits one date cell and names the test that must go red."""

_PAGE = "src/astro_ai/templates/learn/sade-sati.html"

MUTATIONS = [
    ("sade-sati dates: the Pisces end cell drifts a day from the ephemeris",
     _PAGE,
     '<td class="py-2 pr-3 whitespace-nowrap">17 Apr 2030</td>',
     '<td class="py-2 pr-3 whitespace-nowrap">18 Apr 2030</td>',
     "test_every_one_of_the_48_cells_is_what_the_ephemeris_gives"),
    ("sade-sati dates: the Aries next-start cell drifts a year (also breaks the lead)",
     _PAGE,
     '<td class="py-2 whitespace-nowrap">14 May 2054</td>',
     '<td class="py-2 whitespace-nowrap">14 May 2055</td>',
     "test_every_one_of_the_48_cells_is_what_the_ephemeris_gives"),
]
