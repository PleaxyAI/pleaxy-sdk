from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_invoice_result_supplier_credit_note_po_effect_type_0_kind import (
    CreateInvoiceResultSupplierCreditNotePoEffectType0Kind,
    check_create_invoice_result_supplier_credit_note_po_effect_type_0_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInvoiceResultSupplierCreditNotePoEffectType0")


@_attrs_define
class CreateInvoiceResultSupplierCreditNotePoEffectType0:
    """
    Attributes:
        kind (CreateInvoiceResultSupplierCreditNotePoEffectType0Kind | Unset):
        po (str | Unset):
        po_line_no (float | Unset):
        amount (float | Unset):
        qty (float | Unset):
    """

    kind: CreateInvoiceResultSupplierCreditNotePoEffectType0Kind | Unset = UNSET
    po: str | Unset = UNSET
    po_line_no: float | Unset = UNSET
    amount: float | Unset = UNSET
    qty: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        po = self.po

        po_line_no = self.po_line_no

        amount = self.amount

        qty = self.qty

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if po is not UNSET:
            field_dict["po"] = po
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if amount is not UNSET:
            field_dict["amount"] = amount
        if qty is not UNSET:
            field_dict["qty"] = qty

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: CreateInvoiceResultSupplierCreditNotePoEffectType0Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = (
                check_create_invoice_result_supplier_credit_note_po_effect_type_0_kind(
                    _kind
                )
            )

        po = d.pop("po", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        amount = d.pop("amount", UNSET)

        qty = d.pop("qty", UNSET)

        create_invoice_result_supplier_credit_note_po_effect_type_0 = cls(
            kind=kind,
            po=po,
            po_line_no=po_line_no,
            amount=amount,
            qty=qty,
        )

        create_invoice_result_supplier_credit_note_po_effect_type_0.additional_properties = d
        return create_invoice_result_supplier_credit_note_po_effect_type_0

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
