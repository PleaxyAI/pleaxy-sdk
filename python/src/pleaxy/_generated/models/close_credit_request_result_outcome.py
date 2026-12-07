from typing import Literal, Set, cast

CloseCreditRequestResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

CLOSE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES: Set[CloseCreditRequestResultOutcome] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_close_credit_request_result_outcome(
    value: str,
) -> CloseCreditRequestResultOutcome:
    if value in CLOSE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES:
        return cast(CloseCreditRequestResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLOSE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES!r}"
    )
