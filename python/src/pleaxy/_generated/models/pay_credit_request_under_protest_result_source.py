from typing import Literal, Set, cast

PayCreditRequestUnderProtestResultSource = Literal["audit", "invoice"]

PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_SOURCE_VALUES: Set[
    PayCreditRequestUnderProtestResultSource
] = {
    "audit",
    "invoice",
}


def check_pay_credit_request_under_protest_result_source(
    value: str,
) -> PayCreditRequestUnderProtestResultSource:
    if value in PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_SOURCE_VALUES:
        return cast(PayCreditRequestUnderProtestResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_SOURCE_VALUES!r}"
    )
