from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.e_invoice_vat_category import (
    EInvoiceVatCategory,
    check_e_invoice_vat_category,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="EInvoiceVat")


@_attrs_define
class EInvoiceVat:
    """
    Attributes:
        category (EInvoiceVatCategory | Unset):
        rate (float | Unset):
    """

    category: EInvoiceVatCategory | Unset = UNSET
    rate: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category

        rate = self.rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if rate is not UNSET:
            field_dict["rate"] = rate

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _category = d.pop("category", UNSET)
        category: EInvoiceVatCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = check_e_invoice_vat_category(_category)

        rate = d.pop("rate", UNSET)

        e_invoice_vat = cls(
            category=category,
            rate=rate,
        )

        e_invoice_vat.additional_properties = d
        return e_invoice_vat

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
