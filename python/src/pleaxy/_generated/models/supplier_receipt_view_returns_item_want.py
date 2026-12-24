from typing import Literal, cast

SupplierReceiptViewReturnsItemWant = Literal["credit_note", "none", "replacement"]

SUPPLIER_RECEIPT_VIEW_RETURNS_ITEM_WANT_VALUES: set[
    SupplierReceiptViewReturnsItemWant
] = {
    "credit_note",
    "none",
    "replacement",
}


def check_supplier_receipt_view_returns_item_want(
    value: str,
) -> SupplierReceiptViewReturnsItemWant:
    if value in SUPPLIER_RECEIPT_VIEW_RETURNS_ITEM_WANT_VALUES:
        return cast(SupplierReceiptViewReturnsItemWant, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_RECEIPT_VIEW_RETURNS_ITEM_WANT_VALUES!r}"
    )
