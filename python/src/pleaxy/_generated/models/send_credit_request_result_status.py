from typing import Literal, Set, cast

SendCreditRequestResultStatus = Literal["closed", "draft", "requested"]

SEND_CREDIT_REQUEST_RESULT_STATUS_VALUES: Set[SendCreditRequestResultStatus] = {
    "closed",
    "draft",
    "requested",
}


def check_send_credit_request_result_status(
    value: str,
) -> SendCreditRequestResultStatus:
    if value in SEND_CREDIT_REQUEST_RESULT_STATUS_VALUES:
        return cast(SendCreditRequestResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_CREDIT_REQUEST_RESULT_STATUS_VALUES!r}"
    )
