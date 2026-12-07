from typing import Literal, Set, cast

CreditRequestHistoryEntryCreditNoteStatus = Literal["rejected", "void"]

CREDIT_REQUEST_HISTORY_ENTRY_CREDIT_NOTE_STATUS_VALUES: Set[
    CreditRequestHistoryEntryCreditNoteStatus
] = {
    "rejected",
    "void",
}


def check_credit_request_history_entry_credit_note_status(
    value: str,
) -> CreditRequestHistoryEntryCreditNoteStatus:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_CREDIT_NOTE_STATUS_VALUES:
        return cast(CreditRequestHistoryEntryCreditNoteStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_CREDIT_NOTE_STATUS_VALUES!r}"
    )
