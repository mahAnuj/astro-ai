"""/privacy must say that the hosting provider's request log stores each visitor's internet
address, and for how long. tests/test_privacy_copy.py."""

_P = "src/astro_ai/templates/privacy.html"
_T = "test_privacy_page_discloses_the_visit_log"

MUTATIONS = [
    ("visit log: /privacy stops saying the log stores the visitor's internet address",
     _P, "An entry holds your internet (IP) address, the city", "An entry holds the city", _T),
    ("visit log: /privacy stops saying a typed question can be in the logged page address",
     _P, "The page address can include a question you ask, a city you type on the Panchang page or,",
     "The page address can include,", _T),
    ("visit log: the retention line drops out of How long we keep it",
     _P, "<li>&bull; <strong>Visit log:</strong> 30 days, then deleted automatically.</li>", "", _T),
]
