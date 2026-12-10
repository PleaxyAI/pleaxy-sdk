from typing import Literal, Set, cast

ReceiptReadingKind = Literal["goods", "service"]

RECEIPT_READING_KIND_VALUES: Set[ReceiptReadingKind] = {
    "goods",
    "service",
}


def check_receipt_reading_kind(value: str) -> ReceiptReadingKind:
    if value in RECEIPT_READING_KIND_VALUES:
        return cast(ReceiptReadingKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RECEIPT_READING_KIND_VALUES!r}"
    )
