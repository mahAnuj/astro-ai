"""#1959 -- a native form POST's reply page follows the form's own `lang` field.
Each row re-breaks one way it rots: form_reply ignores the field (a no-script /hi/ visitor
reads an English page, once per form), any non-empty value overrides (an explicit `en` or
junk clobbers the ?lang=hi / cookie language), a route stops handing the field over, or the
feedback widget stops posting it (no request test can see that: the route default is "")."""

_REPLY = "src/astro_ai/routes/form_reply.py"
_SUB = "src/astro_ai/routes/subscribe.py"
_FBR = "src/astro_ai/routes/feedback.py"
_FB = "src/astro_ai/templates/_feedback_widget.html"

MUTATIONS = [
    ("#1959: form_reply ignores submitted_lang (subscribe page reads English)",
     _REPLY,
     'lang = "hi" if submitted_lang == "hi" else _lang(request)',
     'lang = _lang(request)',
     "test_subscribe_native_post_with_lang_hi_field_renders_hindi"),
    ("#1959: form_reply ignores submitted_lang (feedback page reads English)",
     _REPLY,
     'lang = "hi" if submitted_lang == "hi" else _lang(request)',
     'lang = _lang(request)',
     "test_feedback_native_post_with_lang_hi_renders_hindi"),
    ("#1959: any non-empty submitted_lang overrides (an explicit en clobbers ?lang=hi)",
     _REPLY,
     'lang = "hi" if submitted_lang == "hi" else _lang(request)',
     'lang = (submitted_lang if submitted_lang in ("en", "hi") else _lang(request))',
     "test_subscribe_lang_en_or_junk_or_absent_does_not_override_the_url_language"),
    ("#1959: subscribe drops submitted_lang on the success reply",
     _SUB,
     'body_key="form_subscribed_body", submitted_lang=lang)',
     'body_key="form_subscribed_body")',
     "test_subscribe_native_post_with_lang_hi_field_renders_hindi"),
    ("#1959: subscribe drops submitted_lang on the validation-error reply",
     _SUB,
     'body=msg, status=400, submitted_lang=lang)',
     'body=msg, status=400)',
     "test_subscribe_error_page_follows_the_submitted_lang"),
    ("#1959: feedback drops submitted_lang on the success reply",
     _FBR,
     'body_key="form_feedback_thanks_body", submitted_lang=lang)',
     'body_key="form_feedback_thanks_body")',
     "test_feedback_native_post_with_lang_hi_renders_hindi"),
    ("#1959: feedback drops submitted_lang on the error reply",
     _FBR,
     'body=msg, status=400, submitted_lang=lang)',
     'body=msg, status=400)',
     "test_feedback_native_post_with_lang_hi_renders_hindi"),
    ("#1959: the feedback widget stops posting a lang field",
     _FB,
     '<input type="hidden" name="lang" value="{{ lang }}">',
     '',
     "test_feedback_widget_posts_a_lang_field"),
]
