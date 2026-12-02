"""#1593: the Kaal Sarp remedies page and the Rahu remedies page say what we cite, not what we
hold, and state no Trimbakeshwar trigger rule that no held book records.

Each row restores one removed claim and names the test that must go red. Anchors are the NEW
wording, each occurring exactly once in its file."""

_T = "src/astro_ai/templates/"
_KSD = _T + "learn/kaal-sarp-dosh-remedies.html"
_REG = "src/astro_ai/learn_registry.py"
_TEMPLATES = "test_no_template_carries_a_banned_phrase"
_RAHU = "test_rahu_remedies_trimbakeshwar_faq_states_no_trigger_rule"

MUTATIONS = [
    ("#1593: the KSD remedies callout says 'we hold no source that they cure it' again",
     _KSD,
     "we cite no source that they cure it. The one classical",
     "we hold no source that they cure it. The one classical",
     _TEMPLATES),
    ("#1593: the KSD remedies sources paragraph says 'we hold no source for KSD remedies' again",
     _KSD,
     "we cite no source for KSD remedies.",
     "we hold no source for KSD remedies.",
     _TEMPLATES),
    ("#1593: the rahu-remedies FAQ says Trimbakeshwar is 'only for serious cases' again",
     _REG,
     "We cite no source for any rule on when a Trimbakeshwar visit is needed, so we do not say that you need one. The other practices on this page do not depend on one.",
     "Only for serious cases: full Kaal Sarp Dosh + active Rahu Mahadasha + repeated life shocks. For most Rahu afflictions, daily mantra + weekly Durga + supporting research or a pilgrimage is sufficient.",
     _RAHU),
    ("#1593: the rahu-remedies 'strongest remedy' FAQ calls Nagbali the deepest single ritual again",
     _REG,
     "We cite no source for Trimbakeshwar Nagbali or for any rule on when to do it.",
     "Trimbakeshwar Nagbali is the deepest single ritual but only for severe cases with proper chart confirmation.",
     _RAHU),
    ("#1593: rahu-remedies body says classical tradition prescribes a special puja at Trimbakeshwar again",
     _T + "learn/rahu-remedies.html",
     "The Kalsarp Shanti or Nagbali Puja is performed at <strong>Trimbakeshwar Jyotirlinga</strong> in Nashik, Maharashtra. We cite no source for any rule on when it is needed; the note at the foot of this page says where it sits among the practices here.",
     "For serious Rahu affliction — full Kaal Sarp Dosh with active Rahu Mahadasha, or Rahu conjunct malefics in a dusthana producing repeated life shocks — classical tradition prescribes a special puja at <strong>Trimbakeshwar Jyotirlinga</strong> in Nashik, Maharashtra. This is called <em>Kalsarp Shanti</em> or <em>Nagbali Puja</em>.",
     _RAHU),
]
