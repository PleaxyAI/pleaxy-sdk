from typing import Literal, Set, cast

GetCreditRequestResultCreditRequestSource = Literal["audit", "invoice"]

GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_SOURCE_VALUES: Set[
    GetCreditRequestResultCreditRequestSource
] = {
    "audit",
    "invoice",
}


def check_get_credit_request_result_credit_request_source(
    value: str,
) -> GetCreditRequestResultCreditRequestSource:
    if value in GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_SOURCE_VALUES:
        return cast(GetCreditRequestResultCreditRequestSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_SOURCE_VALUES!r}"
    )
