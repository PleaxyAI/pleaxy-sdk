from typing import Literal, Set, cast

UnlinkCreditRequestCreditNoteResultSource = Literal["audit", "invoice"]

UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES: Set[
    UnlinkCreditRequestCreditNoteResultSource
] = {
    "audit",
    "invoice",
}


def check_unlink_credit_request_credit_note_result_source(
    value: str,
) -> UnlinkCreditRequestCreditNoteResultSource:
    if value in UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES:
        return cast(UnlinkCreditRequestCreditNoteResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES!r}"
    )
