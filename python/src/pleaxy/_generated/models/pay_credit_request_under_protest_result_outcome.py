from typing import Literal, Set, cast

PayCreditRequestUnderProtestResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_OUTCOME_VALUES: Set[
    PayCreditRequestUnderProtestResultOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_pay_credit_request_under_protest_result_outcome(
    value: str,
) -> PayCreditRequestUnderProtestResultOutcome:
    if value in PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_OUTCOME_VALUES:
        return cast(PayCreditRequestUnderProtestResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_OUTCOME_VALUES!r}"
    )
