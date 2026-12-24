from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_supplier_view_prior_invoiced_basis import (
    PurchaseOrderSupplierViewPriorInvoicedBasis,
    check_purchase_order_supplier_view_prior_invoiced_basis,
)
from ..models.purchase_order_supplier_view_prior_invoiced_source_system import (
    PurchaseOrderSupplierViewPriorInvoicedSourceSystem,
    check_purchase_order_supplier_view_prior_invoiced_source_system,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseOrderSupplierViewPriorInvoiced")


@_attrs_define
class PurchaseOrderSupplierViewPriorInvoiced:
    """
    Attributes:
        amount (float | Unset):
        currency (str | Unset):
        basis (PurchaseOrderSupplierViewPriorInvoicedBasis | Unset):
        source_system (PurchaseOrderSupplierViewPriorInvoicedSourceSystem | Unset):
        imported_at (str | Unset):
    """

    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    basis: PurchaseOrderSupplierViewPriorInvoicedBasis | Unset = UNSET
    source_system: PurchaseOrderSupplierViewPriorInvoicedSourceSystem | Unset = UNSET
    imported_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency = self.currency

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis

        source_system: str | Unset = UNSET
        if not isinstance(self.source_system, Unset):
            source_system = self.source_system

        imported_at = self.imported_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if basis is not UNSET:
            field_dict["basis"] = basis
        if source_system is not UNSET:
            field_dict["sourceSystem"] = source_system
        if imported_at is not UNSET:
            field_dict["importedAt"] = imported_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _basis = d.pop("basis", UNSET)
        basis: PurchaseOrderSupplierViewPriorInvoicedBasis | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = check_purchase_order_supplier_view_prior_invoiced_basis(_basis)

        _source_system = d.pop("sourceSystem", UNSET)
        source_system: PurchaseOrderSupplierViewPriorInvoicedSourceSystem | Unset
        if isinstance(_source_system, Unset):
            source_system = UNSET
        else:
            source_system = (
                check_purchase_order_supplier_view_prior_invoiced_source_system(
                    _source_system
                )
            )

        imported_at = d.pop("importedAt", UNSET)

        purchase_order_supplier_view_prior_invoiced = cls(
            amount=amount,
            currency=currency,
            basis=basis,
            source_system=source_system,
            imported_at=imported_at,
        )

        purchase_order_supplier_view_prior_invoiced.additional_properties = d
        return purchase_order_supplier_view_prior_invoiced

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
