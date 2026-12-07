from typing import Literal, Set, cast

SupplierReceiptViewStatus = Literal[
    "approved", "pending_approval", "rejected", "reversed"
]

SUPPLIER_RECEIPT_VIEW_STATUS_VALUES: Set[SupplierReceiptViewStatus] = {
    "approved",
    "pending_approval",
    "rejected",
    "reversed",
}


def check_supplier_receipt_view_status(value: str) -> SupplierReceiptViewStatus:
    if value in SUPPLIER_RECEIPT_VIEW_STATUS_VALUES:
        return cast(SupplierReceiptViewStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_RECEIPT_VIEW_STATUS_VALUES!r}"
    )
