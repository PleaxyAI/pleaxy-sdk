from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_activity_invoices_item import ContractActivityInvoicesItem
    from ..models.contract_activity_purchase_orders_item import (
        ContractActivityPurchaseOrdersItem,
    )
    from ..models.contract_activity_spend import ContractActivitySpend


T = TypeVar("T", bound="ContractActivity")


@_attrs_define
class ContractActivity:
    """
    Attributes:
        contract_id (str | Unset):
        purchase_orders (list[ContractActivityPurchaseOrdersItem] | Unset):
        invoices (list[ContractActivityInvoicesItem] | Unset):
        spend (ContractActivitySpend | Unset):
    """

    contract_id: str | Unset = UNSET
    purchase_orders: list[ContractActivityPurchaseOrdersItem] | Unset = UNSET
    invoices: list[ContractActivityInvoicesItem] | Unset = UNSET
    spend: ContractActivitySpend | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        purchase_orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.purchase_orders, Unset):
            purchase_orders = []
            for purchase_orders_item_data in self.purchase_orders:
                purchase_orders_item = purchase_orders_item_data.to_dict()
                purchase_orders.append(purchase_orders_item)

        invoices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = []
            for invoices_item_data in self.invoices:
                invoices_item = invoices_item_data.to_dict()
                invoices.append(invoices_item)

        spend: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spend, Unset):
            spend = self.spend.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if purchase_orders is not UNSET:
            field_dict["purchaseOrders"] = purchase_orders
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if spend is not UNSET:
            field_dict["spend"] = spend

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_activity_invoices_item import (
            ContractActivityInvoicesItem,
        )
        from ..models.contract_activity_purchase_orders_item import (
            ContractActivityPurchaseOrdersItem,
        )
        from ..models.contract_activity_spend import ContractActivitySpend

        d = dict(src_dict)
        contract_id = d.pop("contractId", UNSET)

        _purchase_orders = d.pop("purchaseOrders", UNSET)
        purchase_orders: list[ContractActivityPurchaseOrdersItem] | Unset = UNSET
        if _purchase_orders is not UNSET:
            purchase_orders = []
            for purchase_orders_item_data in _purchase_orders:
                purchase_orders_item = ContractActivityPurchaseOrdersItem.from_dict(
                    purchase_orders_item_data
                )

                purchase_orders.append(purchase_orders_item)

        _invoices = d.pop("invoices", UNSET)
        invoices: list[ContractActivityInvoicesItem] | Unset = UNSET
        if _invoices is not UNSET:
            invoices = []
            for invoices_item_data in _invoices:
                invoices_item = ContractActivityInvoicesItem.from_dict(
                    invoices_item_data
                )

                invoices.append(invoices_item)

        _spend = d.pop("spend", UNSET)
        spend: ContractActivitySpend | Unset
        if isinstance(_spend, Unset):
            spend = UNSET
        else:
            spend = ContractActivitySpend.from_dict(_spend)

        contract_activity = cls(
            contract_id=contract_id,
            purchase_orders=purchase_orders,
            invoices=invoices,
            spend=spend,
        )

        contract_activity.additional_properties = d
        return contract_activity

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
