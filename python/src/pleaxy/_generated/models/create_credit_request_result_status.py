from typing import Literal, Set, cast

CreateCreditRequestResultStatus = Literal["closed", "draft", "requested"]

CREATE_CREDIT_REQUEST_RESULT_STATUS_VALUES: Set[CreateCreditRequestResultStatus] = {
    "closed",
    "draft",
    "requested",
}


def check_create_credit_request_result_status(
    value: str,
) -> CreateCreditRequestResultStatus:
    if value in CREATE_CREDIT_REQUEST_RESULT_STATUS_VALUES:
        return cast(CreateCreditRequestResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CREDIT_REQUEST_RESULT_STATUS_VALUES!r}"
    )
