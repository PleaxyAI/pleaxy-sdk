from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_step_condition import ApprovalStepCondition


T = TypeVar("T", bound="ApprovalRoutingStep")


@_attrs_define
class ApprovalRoutingStep:
    """
    Attributes:
        step_id (str | Unset):
        label (str | Unset):
        applied (bool | Unset):
        conditions (list[ApprovalStepCondition] | Unset):
        high_value_only (bool | Unset):
    """

    step_id: str | Unset = UNSET
    label: str | Unset = UNSET
    applied: bool | Unset = UNSET
    conditions: list[ApprovalStepCondition] | Unset = UNSET
    high_value_only: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_id = self.step_id

        label = self.label

        applied = self.applied

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        high_value_only = self.high_value_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if step_id is not UNSET:
            field_dict["stepId"] = step_id
        if label is not UNSET:
            field_dict["label"] = label
        if applied is not UNSET:
            field_dict["applied"] = applied
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if high_value_only is not UNSET:
            field_dict["highValueOnly"] = high_value_only

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_step_condition import ApprovalStepCondition

        d = dict(src_dict)
        step_id = d.pop("stepId", UNSET)

        label = d.pop("label", UNSET)

        applied = d.pop("applied", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[ApprovalStepCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = ApprovalStepCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        high_value_only = d.pop("highValueOnly", UNSET)

        approval_routing_step = cls(
            step_id=step_id,
            label=label,
            applied=applied,
            conditions=conditions,
            high_value_only=high_value_only,
        )

        approval_routing_step.additional_properties = d
        return approval_routing_step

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
