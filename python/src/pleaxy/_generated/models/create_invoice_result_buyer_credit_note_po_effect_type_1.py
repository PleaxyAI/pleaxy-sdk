from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_invoice_result_buyer_credit_note_po_effect_type_1_kind import (
    CreateInvoiceResultBuyerCreditNotePoEffectType1Kind,
    check_create_invoice_result_buyer_credit_note_po_effect_type_1_kind,
)
from ..models.create_invoice_result_buyer_credit_note_po_effect_type_1_why import (
    CreateInvoiceResultBuyerCreditNotePoEffectType1Why,
    check_create_invoice_result_buyer_credit_note_po_effect_type_1_why,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInvoiceResultBuyerCreditNotePoEffectType1")


@_attrs_define
class CreateInvoiceResultBuyerCreditNotePoEffectType1:
    """
    Attributes:
        kind (CreateInvoiceResultBuyerCreditNotePoEffectType1Kind | Unset):
        why (CreateInvoiceResultBuyerCreditNotePoEffectType1Why | Unset):
    """

    kind: CreateInvoiceResultBuyerCreditNotePoEffectType1Kind | Unset = UNSET
    why: CreateInvoiceResultBuyerCreditNotePoEffectType1Why | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        why: str | Unset = UNSET
        if not isinstance(self.why, Unset):
            why = self.why

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if why is not UNSET:
            field_dict["why"] = why

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: CreateInvoiceResultBuyerCreditNotePoEffectType1Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_create_invoice_result_buyer_credit_note_po_effect_type_1_kind(
                _kind
            )

        _why = d.pop("why", UNSET)
        why: CreateInvoiceResultBuyerCreditNotePoEffectType1Why | Unset
        if isinstance(_why, Unset):
            why = UNSET
        else:
            why = check_create_invoice_result_buyer_credit_note_po_effect_type_1_why(
                _why
            )

        create_invoice_result_buyer_credit_note_po_effect_type_1 = cls(
            kind=kind,
            why=why,
        )

        create_invoice_result_buyer_credit_note_po_effect_type_1.additional_properties = d
        return create_invoice_result_buyer_credit_note_po_effect_type_1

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
