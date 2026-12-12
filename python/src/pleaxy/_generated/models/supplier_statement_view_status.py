from typing import Literal, Set, cast

SupplierStatementViewStatus = Literal["awaiting_upload", "failed", "reading", "ready"]

SUPPLIER_STATEMENT_VIEW_STATUS_VALUES: Set[SupplierStatementViewStatus] = {
    "awaiting_upload",
    "failed",
    "reading",
    "ready",
}


def check_supplier_statement_view_status(value: str) -> SupplierStatementViewStatus:
    if value in SUPPLIER_STATEMENT_VIEW_STATUS_VALUES:
        return cast(SupplierStatementViewStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_VIEW_STATUS_VALUES!r}"
    )
