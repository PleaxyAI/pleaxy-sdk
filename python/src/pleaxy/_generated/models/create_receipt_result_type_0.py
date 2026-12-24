from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.purchase_order_supplier_view import PurchaseOrderSupplierView
    from ..models.supplier_receipt_view import SupplierReceiptView


T = TypeVar("T", bound="CreateReceiptResultType0")


@_attrs_define
class CreateReceiptResultType0:
    """
    Attributes:
        receipt (SupplierReceiptView | Unset):
        purchase_order (PurchaseOrderSupplierView | Unset):
    """

    receipt: SupplierReceiptView | Unset = UNSET
    purchase_order: PurchaseOrderSupplierView | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        receipt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.receipt, Unset):
            receipt = self.receipt.to_dict()

        purchase_order: dict[str, Any] | Unset = UNSET
        if not isinstance(self.purchase_order, Unset):
            purchase_order = self.purchase_order.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if receipt is not UNSET:
            field_dict["receipt"] = receipt
        if purchase_order is not UNSET:
            field_dict["purchaseOrder"] = purchase_order

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.purchase_order_supplier_view import PurchaseOrderSupplierView
        from ..models.supplier_receipt_view import SupplierReceiptView

        d = dict(src_dict)
        _receipt = d.pop("receipt", UNSET)
        receipt: SupplierReceiptView | Unset
        if isinstance(_receipt, Unset):
            receipt = UNSET
        else:
            receipt = SupplierReceiptView.from_dict(_receipt)

        _purchase_order = d.pop("purchaseOrder", UNSET)
        purchase_order: PurchaseOrderSupplierView | Unset
        if isinstance(_purchase_order, Unset):
            purchase_order = UNSET
        else:
            purchase_order = PurchaseOrderSupplierView.from_dict(_purchase_order)

        create_receipt_result_type_0 = cls(
            receipt=receipt,
            purchase_order=purchase_order,
        )

        create_receipt_result_type_0.additional_properties = d
        return create_receipt_result_type_0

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
