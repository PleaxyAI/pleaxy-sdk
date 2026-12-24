from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalFxSupplierStated")


@_attrs_define
class ApprovalFxSupplierStated:
    """
    Attributes:
        amount (float | Unset):
        rate_source (str | Unset):
        rate_date (str | Unset):
    """

    amount: float | Unset = UNSET
    rate_source: str | Unset = UNSET
    rate_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        rate_source = self.rate_source

        rate_date = self.rate_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if rate_source is not UNSET:
            field_dict["rateSource"] = rate_source
        if rate_date is not UNSET:
            field_dict["rateDate"] = rate_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        rate_source = d.pop("rateSource", UNSET)

        rate_date = d.pop("rateDate", UNSET)

        approval_fx_supplier_stated = cls(
            amount=amount,
            rate_source=rate_source,
            rate_date=rate_date,
        )

        approval_fx_supplier_stated.additional_properties = d
        return approval_fx_supplier_stated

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
