from typing import Literal, Set, cast

SupplierStatementViewClosingBalanceSource = Literal["entered", "file"]

SUPPLIER_STATEMENT_VIEW_CLOSING_BALANCE_SOURCE_VALUES: Set[
    SupplierStatementViewClosingBalanceSource
] = {
    "entered",
    "file",
}


def check_supplier_statement_view_closing_balance_source(
    value: str,
) -> SupplierStatementViewClosingBalanceSource:
    if value in SUPPLIER_STATEMENT_VIEW_CLOSING_BALANCE_SOURCE_VALUES:
        return cast(SupplierStatementViewClosingBalanceSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_VIEW_CLOSING_BALANCE_SOURCE_VALUES!r}"
    )
