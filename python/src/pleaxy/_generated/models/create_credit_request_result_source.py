from typing import Literal, Set, cast

CreateCreditRequestResultSource = Literal["audit", "invoice"]

CREATE_CREDIT_REQUEST_RESULT_SOURCE_VALUES: Set[CreateCreditRequestResultSource] = {
    "audit",
    "invoice",
}


def check_create_credit_request_result_source(
    value: str,
) -> CreateCreditRequestResultSource:
    if value in CREATE_CREDIT_REQUEST_RESULT_SOURCE_VALUES:
        return cast(CreateCreditRequestResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CREDIT_REQUEST_RESULT_SOURCE_VALUES!r}"
    )
