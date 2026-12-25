"""#2082: follow-ups to the Hindi hub (#2073) -- the table intro's wording and the meta description.

The old table intro said "...तालिका की भावों की गिनती हैं, घटनाओं का पूर्वानुमान नहीं"; the astro-auditor ruled the new sentence
(docs/decisions/2026-12-22-2073-hindi-readings.md). No native Hindi review exists (#2079), so the sentence is the auditor's text,
not ours. The description now names the six life areas, as the English one does. Each row puts the old state back and names the
test that must go red."""


_H = "src/astro_ai/templates/hi/rashifal-2027.html"

MUTATIONS = [
    ("#2082 hi: the table intro goes back to 'the table counts houses, not a forecast' (the old wording)",
     _H,
     'अनुकूल या अनुकूल नहीं का अर्थ केवल इतना है कि शास्त्रीय तालिका उस भाव को ऐसा गिनती है; यह घटनाओं का पूर्वानुमान नहीं है।',
     'अनुकूल और अनुकूल नहीं तालिका की भावों की गिनती हैं, घटनाओं का पूर्वानुमान नहीं।',
     'test_the_hindi_table_says_what_the_english_table_says'),
    ("#2082 hi: the meta description drops the six life areas and goes back to describing only the table",
     _H,
     'और छह जीवन क्षेत्रों का पठन।{% endblock %}',
     'और शास्त्रीय गोचर तालिका क्या गिनती है।{% endblock %}',
     'test_hindi_page_head_is_hindi_and_self_canonical'),
]
