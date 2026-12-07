from typing import Literal, Set, cast

CreditRequestDeliveryError = Literal["email_off", "email_refused", "no_channel"]

CREDIT_REQUEST_DELIVERY_ERROR_VALUES: Set[CreditRequestDeliveryError] = {
    "email_off",
    "email_refused",
    "no_channel",
}


def check_credit_request_delivery_error(value: str) -> CreditRequestDeliveryError:
    if value in CREDIT_REQUEST_DELIVERY_ERROR_VALUES:
        return cast(CreditRequestDeliveryError, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_DELIVERY_ERROR_VALUES!r}"
    )
