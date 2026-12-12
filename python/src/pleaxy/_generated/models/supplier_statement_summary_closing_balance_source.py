from typing import Literal, Set, cast

SupplierStatementSummaryClosingBalanceSource = Literal["entered", "file"]

SUPPLIER_STATEMENT_SUMMARY_CLOSING_BALANCE_SOURCE_VALUES: Set[
    SupplierStatementSummaryClosingBalanceSource
] = {
    "entered",
    "file",
}


def check_supplier_statement_summary_closing_balance_source(
    value: str,
) -> SupplierStatementSummaryClosingBalanceSource:
    if value in SUPPLIER_STATEMENT_SUMMARY_CLOSING_BALANCE_SOURCE_VALUES:
        return cast(SupplierStatementSummaryClosingBalanceSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_SUMMARY_CLOSING_BALANCE_SOURCE_VALUES!r}"
    )
