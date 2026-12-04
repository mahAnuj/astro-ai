"""#1707: Gate 7 family B reads Shankar + a capitalised honorific as Shiva, and no longer
fires on "Shiva for the Sun" when the Moon came first in the sentence.

2026-12-04. Each row reverts ONE fragment added to `READER_FORBIDDEN` row B (or the
constants beside `_SUN`) in scripts/verify_natal_prompt.py and names the test in
tests/test_gate7_reader_forbidden_widening.py that must go red. The English and Hindi
Moon-before-Shiva windows each have a comma and a no-comma alternative, so each gets its
own row as well as the constant-emptying row: emptying the constant alone would be caught
by whichever sample reaches it first and hide a lookahead dropped from the other window."""

_F = "scripts/verify_natal_prompt.py"

MUTATIONS = [
    ("#1707 B: the honorific alternative is gone, so 'Moon -> Shankar Bhagwan' reads as a surname and is green",
     _F,
     'day|(?:Bhag(?:wa|ava)n|Lord|Baba|Mahade[vo])\\b)[A-Z]))")',
     'day)[A-Z]))")',
     "test_family_b_reads_shankar_with_an_honorific_as_shiva"),
    ("#1707 B: Bhagavan (the other spelling) drops out, so 'Moon -> Shankar Bhagavan' is green",
     _F,
     'Bhag(?:wa|ava)n',
     'Bhagwan',
     "test_family_b_reads_shankar_with_an_honorific_as_shiva"),
    ("#1707 B: the honorific loses its \\b, so 'Shankar Lordship Sharma' reads as the deity and is red",
     _F,
     'Mahade[vo])\\b)[A-Z]))")',
     'Mahade[vo]))[A-Z]))")',
     "test_family_b_reads_shankar_with_an_honorific_as_shiva"),
    ("#1707 B: Baba drops out of the honorifics, so 'Moon -> Shankar Baba' is green",
     _F,
     '|Lord|Baba|Mahade[vo]',
     '|Lord|Mahade[vo]',
     "test_family_b_reads_shankar_with_an_honorific_as_shiva"),
    ("#1707 B: _NOT_FOR_SUN is empty, so 'Shiva for the Sun' after a Moon clause is red again",
     _F,
     '_NOT_FOR_SUN = rf"(?!\\w*[ \\t]+for[ \\t]+(?:the[ \\t]+)?{_SUN})"',
     '_NOT_FOR_SUN = ""',
     "test_family_b_keeps_shiva_for_the_sun_legal_after_a_moon_first_clause"),
    ("#1707 B: the no-comma English Moon window drops the for-the-Sun lookahead",
     _F,
     '{{0,40}}?)\\b{_SHIVA}{_NOT_FOR_SUN}"',
     '{{0,40}}?)\\b{_SHIVA}"',
     "test_family_b_keeps_shiva_for_the_sun_legal_after_a_moon_first_clause"),
    ("#1707 B: the comma English Moon window drops the for-the-Sun lookahead",
     _F,
     '{{0,40}}?\\b{_SHIVA}{_NOT_FOR_SUN}"',
     '{{0,40}}?\\b{_SHIVA}"',
     "test_family_b_keeps_shiva_for_the_sun_legal_after_a_comma"),
    ("#1707 B: the for-the-Sun lookahead loses the \\b on Sun, so 'Shiva for the Sunday fast' goes green",
     _F,
     '(?:the[ \\t]+)?{_SUN})"',
     '(?:the[ \\t]+)?(?:Sun|Surya))"',
     "test_family_b_for_the_sun_exception_is_tight"),
    ("#1707 B: _NOT_FOR_SUN_HI is empty, so the Hindi 'शिव की पूजा सूर्य के लिए' after a Moon clause is red again",
     _F,
     '_NOT_FOR_SUN_HI = r"(?!(?:\\s*की\\s*(?:पूजा|उपासना))?\\s*सूर्य\\s*के\\s*लिए)"',
     '_NOT_FOR_SUN_HI = ""',
     "test_family_b_hindi_keeps_shiva_for_the_sun_legal_with_and_without_a_comma"),
    ("#1707 B: the Hindi lookahead loosens to any 20 characters, so 'शिव की पूजा करें और सूर्य के लिए' is green",
     _F,
     '_NOT_FOR_SUN_HI = r"(?!(?:\\s*की\\s*(?:पूजा|उपासना))?\\s*सूर्य\\s*के\\s*लिए)"',
     '_NOT_FOR_SUN_HI = r"(?![^.;\\n।,]{0,20}?सूर्य\\s*के\\s*लिए)"',
     "test_family_b_for_the_sun_exception_is_tight"),
    ("#1707 B: the no-comma Hindi Moon window drops the सूर्य के लिए lookahead",
     _F,
     '{0,40}}){_SHIVA_HI}{_NOT_FOR_SUN_HI}"',
     '{0,40}}){_SHIVA_HI}"',
     "test_family_b_hindi_keeps_shiva_for_the_sun_legal_with_and_without_a_comma"),
    ("#1707 B: the comma Hindi Moon window drops the सूर्य के लिए lookahead",
     _F,
     '{{0,40}}{_SHIVA_HI}{_NOT_FOR_SUN_HI}"',
     '{{0,40}}{_SHIVA_HI}"',
     "test_family_b_hindi_keeps_shiva_for_the_sun_legal_with_and_without_a_comma"),
]
