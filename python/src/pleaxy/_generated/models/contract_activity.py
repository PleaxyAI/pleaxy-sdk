from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        contract_id (Union[Unset, str]):
        purchase_orders (Union[Unset, List['ContractActivityPurchaseOrdersItem']]):
        invoices (Union[Unset, List['ContractActivityInvoicesItem']]):
        spend (Union[Unset, ContractActivitySpend]):
    """

    contract_id: Union[Unset, str] = UNSET
    purchase_orders: Union[Unset, List["ContractActivityPurchaseOrdersItem"]] = UNSET
    invoices: Union[Unset, List["ContractActivityInvoicesItem"]] = UNSET
    spend: Union[Unset, "ContractActivitySpend"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        contract_id = self.contract_id

        purchase_orders: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.purchase_orders, Unset):
            purchase_orders = []
            for purchase_orders_item_data in self.purchase_orders:
                purchase_orders_item = purchase_orders_item_data.to_dict()
                purchase_orders.append(purchase_orders_item)

        invoices: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = []
            for invoices_item_data in self.invoices:
                invoices_item = invoices_item_data.to_dict()
                invoices.append(invoices_item)

        spend: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.spend, Unset):
            spend = self.spend.to_dict()

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_activity_invoices_item import (
            ContractActivityInvoicesItem,
        )
        from ..models.contract_activity_purchase_orders_item import (
            ContractActivityPurchaseOrdersItem,
        )
        from ..models.contract_activity_spend import ContractActivitySpend

        d = src_dict.copy()
        contract_id = d.pop("contractId", UNSET)

        purchase_orders = []
        _purchase_orders = d.pop("purchaseOrders", UNSET)
        for purchase_orders_item_data in _purchase_orders or []:
            purchase_orders_item = ContractActivityPurchaseOrdersItem.from_dict(
                purchase_orders_item_data
            )

            purchase_orders.append(purchase_orders_item)

        invoices = []
        _invoices = d.pop("invoices", UNSET)
        for invoices_item_data in _invoices or []:
            invoices_item = ContractActivityInvoicesItem.from_dict(invoices_item_data)

            invoices.append(invoices_item)

        _spend = d.pop("spend", UNSET)
        spend: Union[Unset, ContractActivitySpend]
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
