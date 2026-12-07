from typing import Literal, Set, cast

LinkCreditRequestCreditNoteResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES: Set[
    LinkCreditRequestCreditNoteResultOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_link_credit_request_credit_note_result_outcome(
    value: str,
) -> LinkCreditRequestCreditNoteResultOutcome:
    if value in LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES:
        return cast(LinkCreditRequestCreditNoteResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LINK_CREDIT_REQUEST_CREDIT_NOTE_RESULT_OUTCOME_VALUES!r}"
    )
