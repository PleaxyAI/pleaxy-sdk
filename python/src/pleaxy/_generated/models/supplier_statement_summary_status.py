from typing import Literal, Set, cast

SupplierStatementSummaryStatus = Literal[
    "awaiting_upload", "failed", "reading", "ready"
]

SUPPLIER_STATEMENT_SUMMARY_STATUS_VALUES: Set[SupplierStatementSummaryStatus] = {
    "awaiting_upload",
    "failed",
    "reading",
    "ready",
}


def check_supplier_statement_summary_status(
    value: str,
) -> SupplierStatementSummaryStatus:
    if value in SUPPLIER_STATEMENT_SUMMARY_STATUS_VALUES:
        return cast(SupplierStatementSummaryStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_SUMMARY_STATUS_VALUES!r}"
    )
