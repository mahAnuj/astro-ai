"""#1522: no Kaal Sarp surface claims more absence or association than vedic_reference.md
section 3.4 records, and the checker's result page keeps a SERP-sized description.

Each row restores one removed claim (or the over-long description) and names the test that must go
red. Anchors are the NEW wording, each occurring exactly once in its file."""

_T = "src/astro_ai/templates/"
_ARTICLE = _T + "learn/kaal-sarp-dosh.html"
_DOSHA = "src/astro_ai/routes/dosha.py"
_TEMPLATES = "test_no_template_carries_a_banned_phrase"
_FIELDS = "test_no_learn_article_field_carries_a_banned_phrase"
_FACTS = "test_caveat_states_what_section_3_4_holds_in_english_and_hindi"
_ARTICLE_TEST = "test_kaal_sarp_article_says_what_section_3_2_holds"
_SERP = "test_kaal_sarp_check_result_meta_description_fits_the_serp"
_ERR = "test_kaal_sarp_check_error_path_meta_matches_the_form_page"
_TITLE = "test_kaal_sarp_check_title_does_not_claim_a_classical_source_check"
_TEMPLE = "test_ksy_caveat_body_3_names_no_temple"

MUTATIONS = [
    ("#1522: the result page meta description is 216 characters again",
     _T + "kaal_sarp_check_result.html",
     "An honest look at the Kaal Sarp pattern in your chart: we show the geometry and cannot say whether the classical Sanskrit texts name it, as we do not hold them.",
     "An honest look at the Kaal Sarp pattern in your chart. We show the geometry and the popular Naga label, and say plainly that we cannot tell whether the classical Sanskrit texts name Kaal Sarp, as we do not hold them.",
     _SERP),
    ("#1522: the 400 re-render meta description claims classical-source transparency again",
     _DOSHA,
     'meta_desc=_KAAL_SARP_CHECK_META,\n                prefill={"name"',
     'meta_desc="Honest Kaal Sarp Yoga check with classical-source transparency.",\n                prefill={"name"',
     _ERR),
    ("#1522: the form page title says classical-source-checked again",
     _DOSHA,
     'page_title="Kaal Sarp geometry check — honest",\n            page_lead=',
     'page_title="Kaal Sarp geometry check — honest, classical-source-checked",\n            page_lead=',
     _TITLE),
    ("#1522: the 400 re-render title says classical-source-checked again",
     _DOSHA,
     'page_title="Kaal Sarp geometry check — honest",\n                page_lead=',
     'page_title="Kaal Sarp geometry check — honest, classical-source-checked",\n                page_lead=',
     _ERR),
    ("#1522: the caveat EN body says 'We hold no source for the removal pujas' again",
     "src/astro_ai/i18n.py",
     "We cite no source for the removal pujas sold around it.\",",
     "We hold no source for the removal pujas sold around it.\",",
     _FACTS),
    ("#1522: the article calls the partial-KSD astrologers post-classical again",
     _ARTICLE,
     "Some astrologers distinguish \"full\"",
     "Some modern (post-classical) astrologers distinguish \"full\"",
     _TEMPLATES),
    ("#1522: the article says the remedy industry is associated in popular accounts with Trimbakeshwar again",
     _ARTICLE,
     "We cite no source for any temple or ritual remedy sold around it, Trimbakeshwar included.",
     "The remedy industry around it is associated in popular accounts with the Trimbakeshwar temple in Maharashtra.",
     _TEMPLATES),
    ("#1522: the kaal-sarp-dosh FAQ says associated in popular accounts with Trimbakeshwar again",
     "src/astro_ai/learn_registry.py",
     "We cite no source for any temple or ritual remedy sold around it, Trimbakeshwar included.",
     "The remedy industry around it is associated in popular accounts with Trimbakeshwar in Maharashtra.",
     _FIELDS),
    ("#1522: the article states the no-misfortune claim without the site's-own-view label",
     _ARTICLE,
     "In our own view (no book we hold says it), the pattern can indicate",
     "The pattern can indicate",
     _ARTICLE_TEST),
    ("#1522: the caveat EN body_3 names Trimbakeshwar again (QA FAIL at e5f8e96)",
     "src/astro_ai/i18n.py",
     "especially one urging expensive remedies, with",
     "especially one urging expensive remedies at Trimbakeshwar or elsewhere, with",
     _TEMPLE),
    ("#1522: the caveat HI body_3 names Trimbakeshwar again (QA FAIL at e5f8e96)",
     "src/astro_ai/i18n.py",
     "विशेषकर महँगे उपायों की सलाह",
     "विशेषकर त्र्यंबकेश्वर या अन्यत्र महँगे उपायों की सलाह",
     _TEMPLE),
    ("#1522: the caveat EN body_2 drops 'Rao distinguishes the two node orders' again",
     "src/astro_ai/i18n.py",
     "Rao distinguishes the two node orders, Kala Sarpa and Kala Amrita; Shubh Bhagya",
     "Shubh Bhagya",
     _FACTS),
    ("#1522: the caveat HI body_2 drops the Rao node-orders clause again",
     "src/astro_ai/i18n.py",
     "राव दोनों नोड-क्रमों को अलग मानते हैं, काल सर्प और काल अमृत; शुभ भाग्य",
     "शुभ भाग्य",
     _FACTS),
]
