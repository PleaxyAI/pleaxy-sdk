from typing import Literal, cast

OrderConfirmationOutcome = Literal[
    "accepted", "backordered", "changed", "partial", "rejected"
]

ORDER_CONFIRMATION_OUTCOME_VALUES: set[OrderConfirmationOutcome] = {
    "accepted",
    "backordered",
    "changed",
    "partial",
    "rejected",
}


def check_order_confirmation_outcome(value: str) -> OrderConfirmationOutcome:
    if value in ORDER_CONFIRMATION_OUTCOME_VALUES:
        return cast(OrderConfirmationOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ORDER_CONFIRMATION_OUTCOME_VALUES!r}"
    )
