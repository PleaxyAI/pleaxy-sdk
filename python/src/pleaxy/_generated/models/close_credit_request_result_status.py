from typing import Literal, Set, cast

CloseCreditRequestResultStatus = Literal["closed", "draft", "requested"]

CLOSE_CREDIT_REQUEST_RESULT_STATUS_VALUES: Set[CloseCreditRequestResultStatus] = {
    "closed",
    "draft",
    "requested",
}


def check_close_credit_request_result_status(
    value: str,
) -> CloseCreditRequestResultStatus:
    if value in CLOSE_CREDIT_REQUEST_RESULT_STATUS_VALUES:
        return cast(CloseCreditRequestResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLOSE_CREDIT_REQUEST_RESULT_STATUS_VALUES!r}"
    )
