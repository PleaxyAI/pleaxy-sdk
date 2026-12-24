from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceTierInput")


@_attrs_define
class PriceTierInput:
    """
    Attributes:
        from_ (float): Where the tier starts: volume in tierUnit (quantity tiers) or spend in the contract's currency
            (spend tiers). 0 for the first.
        up_to (float | Unset): Where it ends; absent for the last, open-ended tier.
        unit_price (float | Unset): Quantity tiers: the price per tierUnit in this tier.
        percent (float | Unset): Spend tiers: the discount percentage in this tier (5 for 5%).
    """

    from_: float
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
        field_dict.update(
            {
                "from": from_,
            }
        )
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
        from_ = d.pop("from")

        up_to = d.pop("upTo", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        percent = d.pop("percent", UNSET)

        price_tier_input = cls(
            from_=from_,
            up_to=up_to,
            unit_price=unit_price,
            percent=percent,
        )

        price_tier_input.additional_properties = d
        return price_tier_input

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
