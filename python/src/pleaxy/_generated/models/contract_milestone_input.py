from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractMilestoneInput")


@_attrs_define
class ContractMilestoneInput:
    """
    Attributes:
        name (str): What the milestone is, as an invoice line names it ("Go-live", "Phase 2 acceptance").
        amount (float | Unset): What it may bill, in the contract's currency.
        percent (float | Unset): Or what it may bill as a percentage of the contract's value (its cap): 30 for 30%.
        due_date (str | Unset): When it falls due, YYYY-MM-DD.
    """

    name: str
    amount: float | Unset = UNSET
    percent: float | Unset = UNSET
    due_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        amount = self.amount

        percent = self.percent

        due_date = self.due_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percent is not UNSET:
            field_dict["percent"] = percent
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        amount = d.pop("amount", UNSET)

        percent = d.pop("percent", UNSET)

        due_date = d.pop("dueDate", UNSET)

        contract_milestone_input = cls(
            name=name,
            amount=amount,
            percent=percent,
            due_date=due_date,
        )

        contract_milestone_input.additional_properties = d
        return contract_milestone_input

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
