"""#2205: the manglik-dosh page answers "does it end at 28 or 30" above the definition."""

MUTATIONS = [
    ("#2205: manglik-dosh drops the age-28/30 answer section above the definition",
     "src/astro_ai/templates/learn/manglik-dosh.html",
     "<h2>Does Manglik Dosh end at 28 or 30?</h2>",
     "<h2>Manglik Dosh and age</h2>",
     "test_manglik_dosh_answers_the_age_28_question_before_the_definition"),
    ("#2205: manglik-dosh loses the anchor the new answer links to",
     "src/astro_ai/templates/learn/manglik-dosh.html",
     '<h3 id="age-28-note">',
     "<h3>",
     "test_manglik_dosh_answers_the_age_28_question_before_the_definition"),
]
