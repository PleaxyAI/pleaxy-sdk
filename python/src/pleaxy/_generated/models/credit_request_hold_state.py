from typing import Literal, Set, cast

CreditRequestHoldState = Literal["answered", "carried", "open", "paid", "released"]

CREDIT_REQUEST_HOLD_STATE_VALUES: Set[CreditRequestHoldState] = {
    "answered",
    "carried",
    "open",
    "paid",
    "released",
}


def check_credit_request_hold_state(value: str) -> CreditRequestHoldState:
    if value in CREDIT_REQUEST_HOLD_STATE_VALUES:
        return cast(CreditRequestHoldState, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HOLD_STATE_VALUES!r}"
    )
