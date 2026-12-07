from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.due_rule_input_from import DueRuleInputFrom, check_due_rule_input_from
from ..types import UNSET, Unset

T = TypeVar("T", bound="DueRuleInput")


@_attrs_define
class DueRuleInput:
    """
    Attributes:
        from_ (DueRuleInputFrom):
        days (Union[Unset, float]): `invoice_date` and `end_of_month`: how many days after (0 to 365).
        day (Union[Unset, float]): `next_month_day`: the day of the month after the invoice's (1 to 31; a shorter
            month's last day).
    """

    from_: DueRuleInputFrom
    days: Union[Unset, float] = UNSET
    day: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from_: str = self.from_

        days = self.days

        day = self.day

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
