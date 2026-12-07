from typing import Literal, Set, cast

ReopenCreditRequestResultStatus = Literal["closed", "draft", "requested"]

REOPEN_CREDIT_REQUEST_RESULT_STATUS_VALUES: Set[ReopenCreditRequestResultStatus] = {
    "closed",
    "draft",
    "requested",
}


def check_reopen_credit_request_result_status(
    value: str,
) -> ReopenCreditRequestResultStatus:
    if value in REOPEN_CREDIT_REQUEST_RESULT_STATUS_VALUES:
        return cast(ReopenCreditRequestResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REOPEN_CREDIT_REQUEST_RESULT_STATUS_VALUES!r}"
    )
