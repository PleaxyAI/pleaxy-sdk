from typing import Literal, Set, cast

SendCreditRequestResultSource = Literal["audit", "invoice"]

SEND_CREDIT_REQUEST_RESULT_SOURCE_VALUES: Set[SendCreditRequestResultSource] = {
    "audit",
    "invoice",
}


def check_send_credit_request_result_source(
    value: str,
) -> SendCreditRequestResultSource:
    if value in SEND_CREDIT_REQUEST_RESULT_SOURCE_VALUES:
        return cast(SendCreditRequestResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_CREDIT_REQUEST_RESULT_SOURCE_VALUES!r}"
    )
