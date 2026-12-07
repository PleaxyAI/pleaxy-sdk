from typing import Literal, Set, cast

CreditRequestDeliveryStatus = Literal["failed", "queued", "sent"]

CREDIT_REQUEST_DELIVERY_STATUS_VALUES: Set[CreditRequestDeliveryStatus] = {
    "failed",
    "queued",
    "sent",
}


def check_credit_request_delivery_status(value: str) -> CreditRequestDeliveryStatus:
    if value in CREDIT_REQUEST_DELIVERY_STATUS_VALUES:
        return cast(CreditRequestDeliveryStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_DELIVERY_STATUS_VALUES!r}"
    )
