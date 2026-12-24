from typing import Literal, cast

ReopenCreditRequestResultSource = Literal["audit", "invoice"]

REOPEN_CREDIT_REQUEST_RESULT_SOURCE_VALUES: set[ReopenCreditRequestResultSource] = {
    "audit",
    "invoice",
}


def check_reopen_credit_request_result_source(
    value: str,
) -> ReopenCreditRequestResultSource:
    if value in REOPEN_CREDIT_REQUEST_RESULT_SOURCE_VALUES:
        return cast(ReopenCreditRequestResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REOPEN_CREDIT_REQUEST_RESULT_SOURCE_VALUES!r}"
    )
