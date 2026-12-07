from typing import Literal, Set, cast

LinkCreditRequestCreditNoteResultSource = Literal["audit", "invoice"]

LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES: Set[
    LinkCreditRequestCreditNoteResultSource
] = {
    "audit",
    "invoice",
}


def check_link_credit_request_credit_note_result_source(
    value: str,
) -> LinkCreditRequestCreditNoteResultSource:
    if value in LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES:
        return cast(LinkCreditRequestCreditNoteResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_SOURCE_VALUES!r}"
    )
