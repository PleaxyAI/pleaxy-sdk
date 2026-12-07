from typing import Literal, Set, cast

CloseCreditRequestResultSource = Literal["audit", "invoice"]

CLOSE_CREDIT_REQUEST_RESULT_SOURCE_VALUES: Set[CloseCreditRequestResultSource] = {
    "audit",
    "invoice",
}


def check_close_credit_request_result_source(
    value: str,
) -> CloseCreditRequestResultSource:
    if value in CLOSE_CREDIT_REQUEST_RESULT_SOURCE_VALUES:
        return cast(CloseCreditRequestResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLOSE_CREDIT_REQUEST_RESULT_SOURCE_VALUES!r}"
    )
