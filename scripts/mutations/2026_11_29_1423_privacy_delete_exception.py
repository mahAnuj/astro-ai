"""#1423: the "Delete your data" item on /privacy must name the sign-out record as the one
exception to "we'll delete it within 7 days". tests/test_privacy_copy.py."""

_P = "src/astro_ai/templates/privacy.html"
_T = "test_privacy_delete_item_states_the_sign_out_record_as_the_exception"

_EXCEPTION = (
    "The one exception is the sign-out record (see \"How long we keep it\" above): deleting your "
    "account does not remove it, because it is what keeps a copy of your sign-in cookie on another "
    "device from working. It holds only your Google account ID and a time, and entries older than "
    "90 days are dropped the next time the record is written, so one can stay a little longer than "
    "90 days. "
)

MUTATIONS = [
    ("#1423: the exception sentence is deleted from the Delete your data item",
     _P, _EXCEPTION, "", _T),
    ("#1423: the Delete item promises removal within 90 days instead of a little longer",
     _P, "so one can stay a little longer than 90 days. If you never signed in",
     "so one is removed within 90 days. If you never signed in", _T),
    ("#1423: the 7-day deletion promise becomes 30 days",
     _P, "we'll delete it within 7 days.", "we'll delete it within 30 days.", _T),
]
