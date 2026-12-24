from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_stage_group_def_mode import (
    ApprovalStageGroupDefMode,
    check_approval_stage_group_def_mode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_stage_def import ApprovalStageDef
    from ..models.approval_step_condition import ApprovalStepCondition


T = TypeVar("T", bound="ApprovalStageGroupDef")


@_attrs_define
class ApprovalStageGroupDef:
    """
    Attributes:
        id (str):
        mode (ApprovalStageGroupDefMode | Unset):
        label (str | Unset):
        stages (list[ApprovalStageDef] | Unset):
        conditions (list[ApprovalStepCondition] | Unset):
    """

    id: str
    mode: ApprovalStageGroupDefMode | Unset = UNSET
    label: str | Unset = UNSET
    stages: list[ApprovalStageDef] | Unset = UNSET
    conditions: list[ApprovalStepCondition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode

        label = self.label

        stages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.stages, Unset):
            stages = []
            for stages_item_data in self.stages:
                stages_item = stages_item_data.to_dict()
                stages.append(stages_item)

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode
        if label is not UNSET:
            field_dict["label"] = label
        if stages is not UNSET:
            field_dict["stages"] = stages
        if conditions is not UNSET:
            field_dict["conditions"] = conditions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_stage_def import ApprovalStageDef
        from ..models.approval_step_condition import ApprovalStepCondition

        d = dict(src_dict)
        id = d.pop("id")

        _mode = d.pop("mode", UNSET)
        mode: ApprovalStageGroupDefMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = check_approval_stage_group_def_mode(_mode)

        label = d.pop("label", UNSET)

        _stages = d.pop("stages", UNSET)
        stages: list[ApprovalStageDef] | Unset = UNSET
        if _stages is not UNSET:
            stages = []
            for stages_item_data in _stages:
                stages_item = ApprovalStageDef.from_dict(stages_item_data)

                stages.append(stages_item)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[ApprovalStepCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = ApprovalStepCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        approval_stage_group_def = cls(
            id=id,
            mode=mode,
            label=label,
            stages=stages,
            conditions=conditions,
        )

        approval_stage_group_def.additional_properties = d
        return approval_stage_group_def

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
