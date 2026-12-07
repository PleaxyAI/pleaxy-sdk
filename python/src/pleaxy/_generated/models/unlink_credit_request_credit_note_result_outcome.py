from typing import Literal, Set, cast

UnlinkCreditRequestCreditNoteResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES: Set[
    UnlinkCreditRequestCreditNoteResultOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_unlink_credit_request_credit_note_result_outcome(
    value: str,
) -> UnlinkCreditRequestCreditNoteResultOutcome:
    if value in UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES:
        return cast(UnlinkCreditRequestCreditNoteResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UNLINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES!r}"
    )
