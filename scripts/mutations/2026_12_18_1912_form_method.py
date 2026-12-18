"""#1912 -- the subscribe modal and feedback widget must POST. Each row re-breaks one
way it rots: the method dropped (back to a GET that puts the email in the URL), the
action dropped (a POST to whatever page the visitor is on), and hx-boost="false" dropped
(the body's hx-boost would make a script-handled submit a second real POST)."""

_SUB = "src/astro_ai/templates/_subscribe_modal.html"
_FB = "src/astro_ai/templates/_feedback_widget.html"

MUTATIONS = [
    ("#1912: the subscribe modal loses method=\"post\" (no-script submit is a GET with the email in the URL)",
     _SUB,
     '<form id="subscribe-modal-form" method="post" ',
     '<form id="subscribe-modal-form" ',
     "test_the_subscribe_modal_form_posts_to_subscribe_without_boost"),
    ("#1912: the subscribe modal loses action=\"/subscribe\" (POSTs to the current page)",
     _SUB,
     ' action="/subscribe" hx-boost="false"',
     ' hx-boost="false"',
     "test_the_subscribe_modal_form_posts_to_subscribe_without_boost"),
    ("#1912: the subscribe modal loses hx-boost=\"false\" (boosted submit double-posts)",
     _SUB,
     ' action="/subscribe" hx-boost="false"',
     ' action="/subscribe"',
     "test_the_subscribe_modal_form_posts_to_subscribe_without_boost"),
    ("#1912: the feedback widget loses method=\"post\" (no-script submit is a GET with the message in the URL)",
     _FB,
     '<form id="feedback-form" method="post" ',
     '<form id="feedback-form" ',
     "test_the_feedback_form_posts_to_feedback_without_boost"),
    ("#1912: the feedback widget loses action=\"/feedback\" (POSTs to the current page)",
     _FB,
     ' action="/feedback" hx-boost="false"',
     ' hx-boost="false"',
     "test_the_feedback_form_posts_to_feedback_without_boost"),
    ("#1912: the feedback widget loses hx-boost=\"false\" (boosted submit double-posts)",
     _FB,
     ' action="/feedback" hx-boost="false"',
     ' action="/feedback"',
     "test_the_feedback_form_posts_to_feedback_without_boost"),
    ("#1912: the subscribe form loses method (the all-templates scan flags the form with no method)",
     _SUB,
     '<form id="subscribe-modal-form" method="post" ',
     '<form id="subscribe-modal-form" ',
     "test_every_template_form_declares_its_method"),
    ("#1912: the method regex loses its lookbehind (data-method=\"post\" counts, so the can-fail guard goes red)",
     "tests/test_form_method_declared.py",
     '_METHOD = re.compile(r\'(?<![\\w-])method="(post|get)"\')',
     '_METHOD = re.compile(r\'method="(post|get)"\')',
     "test_the_scan_can_fail"),
]
