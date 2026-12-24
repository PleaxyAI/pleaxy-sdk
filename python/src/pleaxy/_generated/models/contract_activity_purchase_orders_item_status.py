from typing import Literal, cast

ContractActivityPurchaseOrdersItemStatus = Literal[
    "awaiting_fulfillment",
    "canceled",
    "closed",
    "draft",
    "expired",
    "invoiced",
    "paid",
    "pending_approval",
    "rejected",
]

CONTRACT_ACTIVITY_PURCHASE_ORDERS_ITEM_STATUS_VALUES: set[
    ContractActivityPurchaseOrdersItemStatus
] = {
    "awaiting_fulfillment",
    "canceled",
    "closed",
    "draft",
    "expired",
    "invoiced",
    "paid",
    "pending_approval",
    "rejected",
}


def check_contract_activity_purchase_orders_item_status(
    value: str,
) -> ContractActivityPurchaseOrdersItemStatus:
    if value in CONTRACT_ACTIVITY_PURCHASE_ORDERS_ITEM_STATUS_VALUES:
        return cast(ContractActivityPurchaseOrdersItemStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_ACTIVITY_PURCHASE_ORDERS_ITEM_STATUS_VALUES!r}"
    )
