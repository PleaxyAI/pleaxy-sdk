from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_queue_decided import ApprovalQueueDecided
    from ..models.approval_queue_needs_assignment import ApprovalQueueNeedsAssignment
    from ..models.invoice_buyer_view import InvoiceBuyerView
    from ..models.purchase_order import PurchaseOrder
    from ..models.service_entry_sheet_queue_item import ServiceEntrySheetQueueItem


T = TypeVar("T", bound="ApprovalQueue")


@_attrs_define
class ApprovalQueue:
    """
    Attributes:
        purchase_orders (list[PurchaseOrder] | Unset):
        invoices (list[InvoiceBuyerView] | Unset):
        service_entry_sheets (list[ServiceEntrySheetQueueItem] | Unset):
        needs_assignment (ApprovalQueueNeedsAssignment | Unset):
        decided (ApprovalQueueDecided | Unset):
    """

    purchase_orders: list[PurchaseOrder] | Unset = UNSET
    invoices: list[InvoiceBuyerView] | Unset = UNSET
    service_entry_sheets: list[ServiceEntrySheetQueueItem] | Unset = UNSET
    needs_assignment: ApprovalQueueNeedsAssignment | Unset = UNSET
    decided: ApprovalQueueDecided | Unset = UNSET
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

        service_entry_sheets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_entry_sheets, Unset):
            service_entry_sheets = []
            for service_entry_sheets_item_data in self.service_entry_sheets:
                service_entry_sheets_item = service_entry_sheets_item_data.to_dict()
                service_entry_sheets.append(service_entry_sheets_item)

        needs_assignment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.needs_assignment, Unset):
            needs_assignment = self.needs_assignment.to_dict()

        decided: dict[str, Any] | Unset = UNSET
        if not isinstance(self.decided, Unset):
            decided = self.decided.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if purchase_orders is not UNSET:
            field_dict["purchaseOrders"] = purchase_orders
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if service_entry_sheets is not UNSET:
            field_dict["serviceEntrySheets"] = service_entry_sheets
        if needs_assignment is not UNSET:
            field_dict["needsAssignment"] = needs_assignment
        if decided is not UNSET:
            field_dict["decided"] = decided

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_queue_decided import ApprovalQueueDecided
        from ..models.approval_queue_needs_assignment import (
            ApprovalQueueNeedsAssignment,
        )
        from ..models.invoice_buyer_view import InvoiceBuyerView
        from ..models.purchase_order import PurchaseOrder
        from ..models.service_entry_sheet_queue_item import ServiceEntrySheetQueueItem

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

        _service_entry_sheets = d.pop("serviceEntrySheets", UNSET)
        service_entry_sheets: list[ServiceEntrySheetQueueItem] | Unset = UNSET
        if _service_entry_sheets is not UNSET:
            service_entry_sheets = []
            for service_entry_sheets_item_data in _service_entry_sheets:
                service_entry_sheets_item = ServiceEntrySheetQueueItem.from_dict(
                    service_entry_sheets_item_data
                )

                service_entry_sheets.append(service_entry_sheets_item)

        _needs_assignment = d.pop("needsAssignment", UNSET)
        needs_assignment: ApprovalQueueNeedsAssignment | Unset
        if isinstance(_needs_assignment, Unset):
            needs_assignment = UNSET
        else:
            needs_assignment = ApprovalQueueNeedsAssignment.from_dict(_needs_assignment)

        _decided = d.pop("decided", UNSET)
        decided: ApprovalQueueDecided | Unset
        if isinstance(_decided, Unset):
            decided = UNSET
        else:
            decided = ApprovalQueueDecided.from_dict(_decided)

        approval_queue = cls(
            purchase_orders=purchase_orders,
            invoices=invoices,
            service_entry_sheets=service_entry_sheets,
            needs_assignment=needs_assignment,
            decided=decided,
        )

        approval_queue.additional_properties = d
        return approval_queue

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
