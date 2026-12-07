from typing import Literal, Set, cast

UnlinkCreditRequestCreditNoteResultStatus = Literal["closed", "draft", "requested"]

UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES: Set[
    UnlinkCreditRequestCreditNoteResultStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_unlink_credit_request_credit_note_result_status(
    value: str,
) -> UnlinkCreditRequestCreditNoteResultStatus:
    if value in UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES:
        return cast(UnlinkCreditRequestCreditNoteResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_STATUS_VALUES!r}"
    )
