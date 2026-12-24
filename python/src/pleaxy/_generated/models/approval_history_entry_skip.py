from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_history_entry_skip_rule import (
    ApprovalHistoryEntrySkipRule,
    check_approval_history_entry_skip_rule,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalHistoryEntrySkip")


@_attrs_define
class ApprovalHistoryEntrySkip:
    """
    Attributes:
        rule (ApprovalHistoryEntrySkipRule | Unset):
        stage_label (str | Unset):
        employee_key (str | Unset):
    """

    rule: ApprovalHistoryEntrySkipRule | Unset = UNSET
    stage_label: str | Unset = UNSET
    employee_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rule: str | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule

        stage_label = self.stage_label

        employee_key = self.employee_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rule is not UNSET:
            field_dict["rule"] = rule
        if stage_label is not UNSET:
            field_dict["stageLabel"] = stage_label
        if employee_key is not UNSET:
            field_dict["employeeKey"] = employee_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _rule = d.pop("rule", UNSET)
        rule: ApprovalHistoryEntrySkipRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = check_approval_history_entry_skip_rule(_rule)

        stage_label = d.pop("stageLabel", UNSET)

        employee_key = d.pop("employeeKey", UNSET)

        approval_history_entry_skip = cls(
            rule=rule,
            stage_label=stage_label,
            employee_key=employee_key,
        )

        approval_history_entry_skip.additional_properties = d
        return approval_history_entry_skip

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
