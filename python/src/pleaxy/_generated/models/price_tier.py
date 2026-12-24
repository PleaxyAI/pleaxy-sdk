from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceTier")


@_attrs_define
class PriceTier:
    """
    Attributes:
        from_ (float | Unset):
        up_to (float | Unset):
        unit_price (float | Unset):
        percent (float | Unset):
    """

    from_: float | Unset = UNSET
    up_to: float | Unset = UNSET
    unit_price: float | Unset = UNSET
    percent: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        up_to = self.up_to

        unit_price = self.unit_price

        percent = self.percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if up_to is not UNSET:
            field_dict["upTo"] = up_to
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if percent is not UNSET:
            field_dict["percent"] = percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        from_ = d.pop("from", UNSET)

        up_to = d.pop("upTo", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        percent = d.pop("percent", UNSET)

        price_tier = cls(
            from_=from_,
            up_to=up_to,
            unit_price=unit_price,
            percent=percent,
        )

        price_tier.additional_properties = d
        return price_tier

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
