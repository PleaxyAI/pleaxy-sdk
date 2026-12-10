from typing import Literal, Set, cast

ReceiptReadingViewStatus = Literal["failed", "reading", "ready"]

RECEIPT_READING_VIEW_STATUS_VALUES: Set[ReceiptReadingViewStatus] = {
    "failed",
    "reading",
    "ready",
}


def check_receipt_reading_view_status(value: str) -> ReceiptReadingViewStatus:
    if value in RECEIPT_READING_VIEW_STATUS_VALUES:
        return cast(ReceiptReadingViewStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RECEIPT_READING_VIEW_STATUS_VALUES!r}"
    )
