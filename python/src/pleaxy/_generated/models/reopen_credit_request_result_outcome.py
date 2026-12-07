from typing import Literal, Set, cast

ReopenCreditRequestResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

REOPEN_CREDIT_REQUEST_RESULT_OUTCOME_VALUES: Set[ReopenCreditRequestResultOutcome] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_reopen_credit_request_result_outcome(
    value: str,
) -> ReopenCreditRequestResultOutcome:
    if value in REOPEN_CREDIT_REQUEST_RESULT_OUTCOME_VALUES:
        return cast(ReopenCreditRequestResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REOPEN_CREDIT_REQUEST_RESULT_OUTCOME_VALUES!r}"
    )
