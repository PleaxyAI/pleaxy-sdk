from typing import Literal, Set, cast

ContractActivityInvoicesItemMatchStatus = Literal[
    "discrepancy", "matched", "pending", "unverified"
]

CONTRACT_ACTIVITY_INVOICES_ITEM_MATCH_STATUS_VALUES: Set[
    ContractActivityInvoicesItemMatchStatus
] = {
    "discrepancy",
    "matched",
    "pending",
    "unverified",
}


def check_contract_activity_invoices_item_match_status(
    value: str,
) -> ContractActivityInvoicesItemMatchStatus:
    if value in CONTRACT_ACTIVITY_INVOICES_ITEM_MATCH_STATUS_VALUES:
        return cast(ContractActivityInvoicesItemMatchStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_ACTIVITY_INVOICES_ITEM_MATCH_STATUS_VALUES!r}"
    )
