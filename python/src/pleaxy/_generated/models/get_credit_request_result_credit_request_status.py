from typing import Literal, Set, cast

GetCreditRequestResultCreditRequestStatus = Literal["closed", "draft", "requested"]

GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_STATUS_VALUES: Set[
    GetCreditRequestResultCreditRequestStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_get_credit_request_result_credit_request_status(
    value: str,
) -> GetCreditRequestResultCreditRequestStatus:
    if value in GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_STATUS_VALUES:
        return cast(GetCreditRequestResultCreditRequestStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CREDIT_REQUEST_RESULT_CREDIT_REQUEST_STATUS_VALUES!r}"
    )
