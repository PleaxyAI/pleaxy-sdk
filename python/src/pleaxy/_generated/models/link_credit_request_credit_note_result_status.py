from typing import Literal, Set, cast

LinkCreditRequestCreditNoteResultStatus = Literal["closed", "draft", "requested"]

LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES: Set[
    LinkCreditRequestCreditNoteResultStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_link_credit_request_credit_note_result_status(
    value: str,
) -> LinkCreditRequestCreditNoteResultStatus:
    if value in LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES:
        return cast(LinkCreditRequestCreditNoteResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES!r}"
    )
