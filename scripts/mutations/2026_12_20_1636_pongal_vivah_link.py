"""#1636: /learn/vivah-muhurat-2027/ links /learn/pongal-2027/ once, on words, beside Makar Sankranti.

Each row breaks one claim of that inbound edge (the link removed, the link doubled, a date or a reason
added to its sentence) and names the test in tests/test_pongal_2027_claims.py that must go red. Written
with the link so the pin is proven able to fail, not assumed."""

_V = "src/astro_ai/templates/learn/vivah-muhurat-2027.html"
_T = "test_pg_vivah_page_links_here_once_on_words"

_LINK = '<a href="/learn/pongal-2027/">Pongal 2027</a>'

MUTATIONS = [
    ("#1636: the vivah page drops the Pongal 2027 anchor",
     _V,
     "read " + _LINK + ".</li>",
     "read Pongal 2027.</li>",
     _T),
    ("#1636: the vivah page links Pongal 2027 a second time",
     _V,
     "read " + _LINK + ".</li>",
     "read " + _LINK + " (" + _LINK + ").</li>",
     _T),
    ("#1636: the Pongal sentence on the vivah page gives a reason",
     _V,
     "For the four Tamil days and the Tamil sunset reckoning, read",
     "Because the ingress is after sunset, for the four Tamil days read",
     _T),
]
