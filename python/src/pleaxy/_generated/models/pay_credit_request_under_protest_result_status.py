from typing import Literal, Set, cast

PayCreditRequestUnderProtestResultStatus = Literal["closed", "draft", "requested"]

PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_STATUS_VALUES: Set[
    PayCreditRequestUnderProtestResultStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_pay_credit_request_under_protest_result_status(
    value: str,
) -> PayCreditRequestUnderProtestResultStatus:
    if value in PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_STATUS_VALUES:
        return cast(PayCreditRequestUnderProtestResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAY_CREDIT_REQUEST_UNDER_PROTEST_RESULT_STATUS_VALUES!r}"
    )
