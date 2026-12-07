from typing import Literal, Set, cast

SendCreditRequestResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

SEND_CREDIT_REQUEST_RESULT_OUTCOME_VALUES: Set[SendCreditRequestResultOutcome] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_send_credit_request_result_outcome(
    value: str,
) -> SendCreditRequestResultOutcome:
    if value in SEND_CREDIT_REQUEST_RESULT_OUTCOME_VALUES:
        return cast(SendCreditRequestResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_CREDIT_REQUEST_RESULT_OUTCOME_VALUES!r}"
    )
