from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.breakdown_entry_input import BreakdownEntryInput


T = TypeVar("T", bound="BreakdownGroupInput")


@_attrs_define
class BreakdownGroupInput:
    """
    Attributes:
        total_amount (float):
        breakdown (list[BreakdownEntryInput] | Unset): At most 20. Must sum to totalAmount.
    """

    total_amount: float
    breakdown: list[BreakdownEntryInput] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_amount = self.total_amount

        breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = []
            for breakdown_item_data in self.breakdown:
                breakdown_item = breakdown_item_data.to_dict()
                breakdown.append(breakdown_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "totalAmount": total_amount,
            }
        )
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.breakdown_entry_input import BreakdownEntryInput

        d = dict(src_dict)
        total_amount = d.pop("totalAmount")

        _breakdown = d.pop("breakdown", UNSET)
        breakdown: list[BreakdownEntryInput] | Unset = UNSET
        if _breakdown is not UNSET:
            breakdown = []
            for breakdown_item_data in _breakdown:
                breakdown_item = BreakdownEntryInput.from_dict(breakdown_item_data)

                breakdown.append(breakdown_item)

        breakdown_group_input = cls(
            total_amount=total_amount,
            breakdown=breakdown,
        )

        breakdown_group_input.additional_properties = d
        return breakdown_group_input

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
