from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_activity_purchase_orders_item_status import (
    ContractActivityPurchaseOrdersItemStatus,
    check_contract_activity_purchase_orders_item_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractActivityPurchaseOrdersItem")


@_attrs_define
class ContractActivityPurchaseOrdersItem:
    """
    Attributes:
        id (str):
        amount (float | Unset):
        currency (str | Unset):
        invoiced_amount (float | Unset):
        status (ContractActivityPurchaseOrdersItemStatus | Unset):
        created_at (str | Unset):
        label (str | Unset):
    """

    id: str
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    invoiced_amount: float | Unset = UNSET
    status: ContractActivityPurchaseOrdersItemStatus | Unset = UNSET
    created_at: str | Unset = UNSET
    label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        amount = self.amount

        currency = self.currency

        invoiced_amount = self.invoiced_amount

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if invoiced_amount is not UNSET:
            field_dict["invoicedAmount"] = invoiced_amount
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        invoiced_amount = d.pop("invoicedAmount", UNSET)

        _status = d.pop("status", UNSET)
        status: ContractActivityPurchaseOrdersItemStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_activity_purchase_orders_item_status(_status)

        created_at = d.pop("createdAt", UNSET)

        label = d.pop("label", UNSET)

        contract_activity_purchase_orders_item = cls(
            id=id,
            amount=amount,
            currency=currency,
            invoiced_amount=invoiced_amount,
            status=status,
            created_at=created_at,
            label=label,
        )

        contract_activity_purchase_orders_item.additional_properties = d
        return contract_activity_purchase_orders_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
