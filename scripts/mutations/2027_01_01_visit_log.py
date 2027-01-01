"""/privacy must say that the hosting provider's request log stores each visitor's internet
address, and for how long. tests/test_privacy_copy.py."""

_P = "src/astro_ai/templates/privacy.html"
_T = "test_privacy_page_discloses_the_visit_log"
_D = "test_privacy_delete_item_states_the_logs_as_an_exception"

MUTATIONS = [
    ("visit log: /privacy stops saying the log stores the visitor's internet address",
     _P, "An entry holds your internet (IP) address, the city", "An entry holds the city", _T),
    ("visit log: /privacy stops saying a typed question can be in the logged page address",
     _P, "The page address can include a question you ask, a city you type on the Panchang page or,",
     "The page address can include,", _T),
    ("visit log: the retention line drops out of How long we keep it",
     _P, "<li>&bull; <strong>Visit log:</strong> 30 days, then deleted automatically.</li>", "", _T),
    ("visit log: the Delete your data item stops naming the logs as an exception",
     _P, "The first is our logs, meaning the visit log and the operational logs (see \"How long we keep "
     "it\" above): we do not remove single entries from them, and each entry is deleted automatically "
     "after 30 days. ", "", _D),
    ("visit log: the operational logs line goes back to a few weeks, unlike the Delete item",
     _P, "<strong>Operational logs:</strong> 30 days for debugging",
     "<strong>Operational logs:</strong> a few weeks for debugging", _D),
]
