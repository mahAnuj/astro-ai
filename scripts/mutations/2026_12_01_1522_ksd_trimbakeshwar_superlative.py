"""#1522: the kaal-sarp-dosh remedies list no longer ranks Trimbakeshwar or says people travel there.

Each row restores the removed claim, or drops the replacement sentence, and names the test that
must go red. Anchors are the NEW wording, each occurring exactly once in its file."""

_ARTICLE = "src/astro_ai/templates/learn/kaal-sarp-dosh.html"
_TEMPLATES = "test_no_template_carries_a_banned_phrase"
_ARTICLE_TEST = "test_kaal_sarp_article_says_what_section_3_2_holds"

MUTATIONS = [
    ("#1522: the Trimbakeshwar Puja bullet calls it the most powerful site again",
     _ARTICLE,
     "a puja offered at the Trimbakeshwar temple in Maharashtra. We cite no source for any rule on when it is needed.",
     "the famous Maharashtra temple is considered the most powerful site for Kaal Sarp Shanti. Many travel there specifically for the ritual.",
     _TEMPLATES),
    ("#1522: the Trimbakeshwar Puja bullet drops the 'we cite no source' sentence",
     _ARTICLE,
     " We cite no source for any rule on when it is needed.</li>",
     "</li>",
     _ARTICLE_TEST),
]
