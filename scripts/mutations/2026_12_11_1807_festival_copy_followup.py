"""#1807 (follow-up to #1779): raksha-bandhan's window and body, the pitru-paksha / mahalaya-amavasya pind-daan
sentences, and the Nag Panchami <-> Kaal Sarp tie stop asserting what nothing in the corpus holds.

Each row restores one pre-fix string and names the test in tests/test_festival_copy_1807.py that must go red.
No `note_en` / `note_hi` text moves, so the LLM path (llm.py reads only those) is not covered by any row here."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_TPL = "src/astro_ai/templates/learn/kaal-sarp-dosh-remedies.html"
_WINDOW = "test_raksha_bandhan_window_is_the_sunrise_rule_in_registry_and_table"
_BANNED = "test_each_observance_body_drops_the_unsourced_phrase"
_KEPT = "test_each_observance_body_keeps_what_it_labels"
_FAQ = "test_nag_panchami_faq_labels_the_tie_as_a_custom"
_KEYPOINT = "test_kaal_sarp_keypoint_does_not_call_the_customs_safe_remedies"
_PAGE = "test_remedies_template_and_rendered_page_label_the_nag_panchami_tie"

MUTATIONS = [
    ("#1807: raksha-bandhan window is plain 'aparahna' again (the date follows the sunrise rule, 3 of 3)",
     _REG,
     "rule=\"Shravana Purnima\",\n        observance_window=\"sunrise, Purnima prevailing\",",
     "rule=\"Shravana Purnima\",\n        observance_window=\"aparahna\",",
     _WINDOW),
    ("#1807: raksha-bandhan body says the tying 'is done in the aparahna hours' and bhadra 'traditionally avoided' again",
     _REG,
     "\"Almanacs advise against tying the thread during bhadra, so the tying window they \"\n"
     "            \"print starts once it has ended; on these dates it runs from sunrise to the end of \"\n"
     "            \"Purnima. By common practice, the sister",
     "\"The tying is done in the aparahna hours and, importantly, only after bhadra has ended — \"\n"
     "            \"a bhadra-period tying is traditionally avoided, so the almanac's window matters more \"\n"
     "            \"here than for most festivals. By common practice, the sister",
     _BANNED),
    ("#1807: raksha-bandhan bhadra advice is a flat claim again, not an almanac's statement",
     _REG,
     "Almanacs advise against tying the thread during bhadra, so the tying window they ",
     "Tying the thread during bhadra is wrong, so the tying window they ",
     _KEPT),
    ("#1807: raksha-bandhan aarti/tilak sentence loses its 'By common practice' label",
     _REG,
     "Purnima. By common practice, the sister performs aarti",
     "Purnima. The sister performs aarti",
     _KEPT),
    ("#1807: pitru-paksha pind daan, the four portions and 'given cloth' are flat fact again",
     _REG,
     "By the same practice, families that keep it also \"\n"
     "            \"give pind of rice, set aside portions for the crow, the cow, the dog and the \"\n"
     "            \"fire before eating, and feed a brahmana or a guest. Many also keep \"",
     "Pind daan of rice follows where the \"\n"
     "            \"family keeps it. Portions are set aside for the crow, the cow, the dog and the \"\n"
     "            \"fire before the household eats, and a brahmana or a guest is fed and given \"\n"
     "            \"cloth. Many also keep \"",
     _BANNED),
    ("#1807: pitru-paksha is 'a debt being paid on time' again",
     _REG,
     "\"None of this is mourning.\"",
     "\"None of this is mourning — it is a debt being paid on time.\"",
     _BANNED),
    ("#1807: pitru-paksha loses the 'By the same practice' label on pind daan",
     _REG,
     "By the same practice, families that keep it also ",
     "Families that keep it also ",
     _KEPT),
    ("#1807: mahalaya-amavasya pind daan, the four portions and 'given cloth' are flat fact again",
     _REG,
     "\"By the same practice, pind of rice follows, portions are set aside for the crow, \"\n"
     "            \"the cow, the dog and the fire before anyone in the house eats, and a brahmana \"\n"
     "            \"or a guest is fed. Many speak",
     "\"Pind daan of rice follows. Portions are set aside for the crow, the cow, the \"\n"
     "            \"dog and the fire before anyone in the house eats, and a brahmana or a guest is \"\n"
     "            \"fed and given cloth. Many speak",
     _BANNED),
    ("#1807: mahalaya-amavasya says 'Speak the names aloud if you know them' again",
     _REG,
     "Many speak the names aloud when they know them.",
     "Speak the names aloud if you know them.",
     _BANNED),
    ("#1807: mahalaya-amavasya loses the 'By the same practice' label on pind daan",
     _REG,
     "\"By the same practice, pind of rice follows",
     "\"Pind of rice follows",
     _KEPT),
    ("#1807: kaal-sarp-dosh llm_summary calls the three customs 'Safe remedies' again",
     _LEARN,
     "Customs some people add (we cite no source that they affect it): Kaal Bhairava",
     "Safe remedies (if you feel it applies): Kaal Bhairava",
     _KEYPOINT),
    ("#1807: the Nag Panchami FAQ says 'widely kept for KSD' again",
     _LEARN,
     "serpent-worship day. Some add it to Kaal Sarp remedies as a custom; we cite no source for that tie. Fast",
     "serpent-worship day, widely kept for KSD. Fast",
     _FAQ),
    ("#1807: the remedies page says Nag Panchami is 'widely kept for Kaal Sarp' again",
     _TPL,
     "serpent-worship day. Some people add it to Kaal Sarp remedies as a custom; we cite no source for that tie.</p>",
     "serpent-worship day, widely kept for Kaal Sarp.</p>",
     _PAGE),
]
