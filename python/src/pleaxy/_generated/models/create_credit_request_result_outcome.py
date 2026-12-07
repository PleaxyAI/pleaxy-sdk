from typing import Literal, Set, cast

CreateCreditRequestResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

CREATE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES: Set[CreateCreditRequestResultOutcome] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_create_credit_request_result_outcome(
    value: str,
) -> CreateCreditRequestResultOutcome:
    if value in CREATE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES:
        return cast(CreateCreditRequestResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CREDIT_REQUEST_RESULT_OUTCOME_VALUES!r}"
    )
