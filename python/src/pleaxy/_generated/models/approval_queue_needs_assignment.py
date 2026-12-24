from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_buyer_view import InvoiceBuyerView
    from ..models.purchase_order import PurchaseOrder


T = TypeVar("T", bound="ApprovalQueueNeedsAssignment")


@_attrs_define
class ApprovalQueueNeedsAssignment:
    """
    Attributes:
        purchase_orders (list[PurchaseOrder] | Unset):
        invoices (list[InvoiceBuyerView] | Unset):
    """

    purchase_orders: list[PurchaseOrder] | Unset = UNSET
    invoices: list[InvoiceBuyerView] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if purchase_orders is not UNSET:
            field_dict["purchaseOrders"] = purchase_orders
        if invoices is not UNSET:
            field_dict["invoices"] = invoices

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_buyer_view import InvoiceBuyerView
        from ..models.purchase_order import PurchaseOrder

        d = dict(src_dict)
        _purchase_orders = d.pop("purchaseOrders", UNSET)
        purchase_orders: list[PurchaseOrder] | Unset = UNSET
        if _purchase_orders is not UNSET:
            purchase_orders = []
            for purchase_orders_item_data in _purchase_orders:
                purchase_orders_item = PurchaseOrder.from_dict(
                    purchase_orders_item_data
                )

                purchase_orders.append(purchase_orders_item)

        _invoices = d.pop("invoices", UNSET)
        invoices: list[InvoiceBuyerView] | Unset = UNSET
        if _invoices is not UNSET:
            invoices = []
            for invoices_item_data in _invoices:
                invoices_item = InvoiceBuyerView.from_dict(invoices_item_data)

                invoices.append(invoices_item)

        approval_queue_needs_assignment = cls(
            purchase_orders=purchase_orders,
            invoices=invoices,
        )

        approval_queue_needs_assignment.additional_properties = d
        return approval_queue_needs_assignment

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
