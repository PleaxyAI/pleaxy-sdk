from typing import Literal, Set, cast

SupplierReceiptViewKind = Literal["goods_receipt", "service_entry_sheet"]

SUPPLIER_RECEIPT_VIEW_KIND_VALUES: Set[SupplierReceiptViewKind] = {
    "goods_receipt",
    "service_entry_sheet",
}


def check_supplier_receipt_view_kind(value: str) -> SupplierReceiptViewKind:
    if value in SUPPLIER_RECEIPT_VIEW_KIND_VALUES:
        return cast(SupplierReceiptViewKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_RECEIPT_VIEW_KIND_VALUES!r}"
    )
