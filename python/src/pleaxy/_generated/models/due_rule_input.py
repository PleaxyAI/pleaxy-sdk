from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.due_rule_input_from import DueRuleInputFrom, check_due_rule_input_from
from ..types import UNSET, Unset

T = TypeVar("T", bound="DueRuleInput")


@_attrs_define
class DueRuleInput:
    """
    Attributes:
        from_ (DueRuleInputFrom):
        days (float | Unset): `invoice_date` and `end_of_month`: how many days after (0 to 365).
        day (float | Unset): `next_month_day`: the day of the month after the invoice's (1 to 31; a shorter month's last
            day).
    """

    from_: DueRuleInputFrom
    days: float | Unset = UNSET
    day: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_: str = self.from_

        days = self.days

        day = self.day

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
            }
        )
        if days is not UNSET:
            field_dict["days"] = days
        if day is not UNSET:
            field_dict["day"] = day

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        from_ = check_due_rule_input_from(d.pop("from"))

        days = d.pop("days", UNSET)

        day = d.pop("day", UNSET)

        due_rule_input = cls(
            from_=from_,
            days=days,
            day=day,
        )

        due_rule_input.additional_properties = d
        return due_rule_input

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
