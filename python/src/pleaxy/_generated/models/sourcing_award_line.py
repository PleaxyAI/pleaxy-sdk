from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingAwardLine")


@_attrs_define
class SourcingAwardLine:
    """
    Attributes:
        line_id (str | Unset):
        name (str | Unset):
        qty (float | Unset):
        unit (str | Unset):
        unit_price (float | Unset):
        total (float | Unset):
    """

    line_id: str | Unset = UNSET
    name: str | Unset = UNSET
    qty: float | Unset = UNSET
    unit: str | Unset = UNSET
    unit_price: float | Unset = UNSET
    total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        name = self.name

        qty = self.qty

        unit = self.unit

        unit_price = self.unit_price

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if name is not UNSET:
            field_dict["name"] = name
        if qty is not UNSET:
            field_dict["qty"] = qty
        if unit is not UNSET:
            field_dict["unit"] = unit
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        line_id = d.pop("lineId", UNSET)

        name = d.pop("name", UNSET)

        qty = d.pop("qty", UNSET)

        unit = d.pop("unit", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        total = d.pop("total", UNSET)

        sourcing_award_line = cls(
            line_id=line_id,
            name=name,
            qty=qty,
            unit=unit,
            unit_price=unit_price,
            total=total,
        )

        sourcing_award_line.additional_properties = d
        return sourcing_award_line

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
