from typing import Literal, Set, cast

CreditRequestHoldEnding = Literal[
    "debit_note", "export_first", "none", "payment_in_progress", "release"
]

CREDIT_REQUEST_HOLD_ENDING_VALUES: Set[CreditRequestHoldEnding] = {
    "debit_note",
    "export_first",
    "none",
    "payment_in_progress",
    "release",
}


def check_credit_request_hold_ending(value: str) -> CreditRequestHoldEnding:
    if value in CREDIT_REQUEST_HOLD_ENDING_VALUES:
        return cast(CreditRequestHoldEnding, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HOLD_ENDING_VALUES!r}"
    )
