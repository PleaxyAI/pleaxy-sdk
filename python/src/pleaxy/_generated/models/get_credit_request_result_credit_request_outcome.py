from typing import Literal, Set, cast

GetCreditRequestResultCreditRequestOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_OUTCOME_VALUES: Set[
    GetCreditRequestResultCreditRequestOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_get_credit_request_result_credit_request_outcome(
    value: str,
) -> GetCreditRequestResultCreditRequestOutcome:
    if value in GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_OUTCOME_VALUES:
        return cast(GetCreditRequestResultCreditRequestOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_OUTCOME_VALUES!r}"
    )
