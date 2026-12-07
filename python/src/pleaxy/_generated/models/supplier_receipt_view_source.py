from typing import Literal, Set, cast

SupplierReceiptViewSource = Literal["api", "app", "assistant", "import", "supplier"]

SUPPLIER_RECEIPT_VIEW_SOURCE_VALUES: Set[SupplierReceiptViewSource] = {
    "api",
    "app",
    "assistant",
    "import",
    "supplier",
}


def check_supplier_receipt_view_source(value: str) -> SupplierReceiptViewSource:
    if value in SUPPLIER_RECEIPT_VIEW_SOURCE_VALUES:
        return cast(SupplierReceiptViewSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_RECEIPT_VIEW_SOURCE_VALUES!r}"
    )
