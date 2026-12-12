from typing import Literal, Set, cast

SupplierStatementViewSkippedItemReason = Literal[
    "badDate", "noAmount", "noNumber", "summary"
]

SUPPLIER_STATEMENT_VIEW_SKIPPED_ITEM_REASON_VALUES: Set[
    SupplierStatementViewSkippedItemReason
] = {
    "badDate",
    "noAmount",
    "noNumber",
    "summary",
}


def check_supplier_statement_view_skipped_item_reason(
    value: str,
) -> SupplierStatementViewSkippedItemReason:
    if value in SUPPLIER_STATEMENT_VIEW_SKIPPED_ITEM_REASON_VALUES:
        return cast(SupplierStatementViewSkippedItemReason, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_VIEW_SKIPPED_ITEM_REASON_VALUES!r}"
    )
