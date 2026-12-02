"""#1630: the kaal-sarp-dosh remedies page no longer says Nagbali works, or why (and the Rahu page
no longer says the puja produces a shift).

Each row restores the removed claim and names the test that must go red. Anchors are the NEW
wording, each occurring exactly once in its file."""

_KSD = "src/astro_ai/templates/learn/kaal-sarp-dosh-remedies.html"
_RAHU = "src/astro_ai/templates/learn/rahu-remedies.html"
_TEMPLATES = "test_no_template_carries_a_banned_phrase"
_PAGE = "test_ksd_remedies_page_asserts_no_efficacy_or_mechanism"

MUTATIONS = [
    ("#1630: the section-5 pullquote says Nagbali works because it is a deliberate journey again",
     _KSD,
     "We cite no source that a Trimbakeshwar Nagbali changes anything. If you choose to go, treat it as a deliberate journey with its own cost in time and travel.",
     "Trimbakeshwar's Nagbali works because it's a deliberate journey, not because of the ritual cost.",
     _PAGE),
    ("#1630: the pullquote claim is restored (template scan)",
     _KSD,
     "We cite no source that a Trimbakeshwar Nagbali changes anything. If you choose to go, treat it as a deliberate journey with its own cost in time and travel.",
     "Trimbakeshwar's Nagbali works because it's a deliberate journey, not because of the ritual cost.",
     _TEMPLATES),
    ("#1630: the 'cannot cancel instantly' bullet says Nagbali produces a shift again",
     _KSD,
     "<strong>We cite no source for what a KSD remedy changes or how long it takes.</strong> A remedy is not an overnight fix, and we do not promise one.",
     "<strong>They cannot cancel the karmic pattern instantly.</strong> Even Trimbakeshwar Nagbali produces a shift, not an overnight fix.",
     _PAGE),
    ("#1630: the 'cannot cancel instantly' bullet claim is restored (template scan)",
     _KSD,
     "<strong>We cite no source for what a KSD remedy changes or how long it takes.</strong> A remedy is not an overnight fix, and we do not promise one.",
     "<strong>They cannot cancel the karmic pattern instantly.</strong> Even Trimbakeshwar Nagbali produces a shift, not an overnight fix.",
     _TEMPLATES),
    ("#1630: the 'cannot guarantee' bullet says the remedy shifts your inner state again",
     _KSD,
     "We cite no source that a remedy changes your state or any outcome.",
     "The remedy shifts your inner state; the outer world responds over time.",
     _PAGE),
    ("#1630: the 'cannot guarantee' bullet mechanism is restored (template scan)",
     _KSD,
     "We cite no source that a remedy changes your state or any outcome.",
     "The remedy shifts your inner state; the outer world responds over time.",
     _TEMPLATES),
    ("#1630: the Rahu page says the Kalsarp Shanti puja produces a shift again",
     _RAHU,
     "<li>We cite no source for what the puja changes, or for what pilgrims report after it</li>",
     "<li>The puja produces a shift in the person's inner state — many pilgrims report a genuine sense of closure on old patterns after completing it</li>",
     _TEMPLATES),
]
