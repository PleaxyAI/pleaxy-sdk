from typing import Literal, Set, cast

MarkCreditRequestSentResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

MARK_CREDIT_REQUEST_SENT_RESULT_OUTCOME_VALUES: Set[
    MarkCreditRequestSentResultOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_mark_credit_request_sent_result_outcome(
    value: str,
) -> MarkCreditRequestSentResultOutcome:
    if value in MARK_CREDIT_REQUEST_SENT_RESULT_OUTCOME_VALUES:
        return cast(MarkCreditRequestSentResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {MARK_CREDIT_REQUEST_SENT_RESULT_OUTCOME_VALUES!r}"
    )
