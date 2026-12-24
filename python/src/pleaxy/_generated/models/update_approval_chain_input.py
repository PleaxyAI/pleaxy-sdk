from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.update_approval_chain_input_linked_to import (
    UpdateApprovalChainInputLinkedTo,
    check_update_approval_chain_input_linked_to,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_stage_def_input import ApprovalStageDefInput
    from ..models.approval_stage_group_def_input import ApprovalStageGroupDefInput


T = TypeVar("T", bound="UpdateApprovalChainInput")


@_attrs_define
class UpdateApprovalChainInput:
    """
    Attributes:
        use_default (bool | Unset): Replace the chain with the region's default: one step, 'Region administrator',
            naming the region's owning administrator (or the first administrator by name). Can't be combined with groups,
            stages or linkedTo.
        linked_to (UpdateApprovalChainInputLinkedTo | Unset): Link this process's chain to another process's configured
            groups, instead of having its own
        stages (list[ApprovalStageDefInput] | Unset): Legacy flat shape, one sequential stage per step - still accepted
            for backward compatibility. Prefer `groups`; sending this persists as an equivalent single-stage-per-group
            chain. When sent, must have at least one stage - an empty chain would mean zero human approval.
        groups (list[ApprovalStageGroupDefInput] | Unset): Sequential across groups, parallel (AND-all-required) within
            a group. When sent, must have at least one group - an empty chain would mean zero human approval.
    """

    use_default: bool | Unset = UNSET
    linked_to: UpdateApprovalChainInputLinkedTo | Unset = UNSET
    stages: list[ApprovalStageDefInput] | Unset = UNSET
    groups: list[ApprovalStageGroupDefInput] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        use_default = self.use_default

        linked_to: str | Unset = UNSET
        if not isinstance(self.linked_to, Unset):
            linked_to = self.linked_to

        stages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.stages, Unset):
            stages = []
            for stages_item_data in self.stages:
                stages_item = stages_item_data.to_dict()
                stages.append(stages_item)

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if use_default is not UNSET:
            field_dict["useDefault"] = use_default
        if linked_to is not UNSET:
            field_dict["linkedTo"] = linked_to
        if stages is not UNSET:
            field_dict["stages"] = stages
        if groups is not UNSET:
            field_dict["groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_stage_def_input import ApprovalStageDefInput
        from ..models.approval_stage_group_def_input import ApprovalStageGroupDefInput

        d = dict(src_dict)
        use_default = d.pop("useDefault", UNSET)

        _linked_to = d.pop("linkedTo", UNSET)
        linked_to: UpdateApprovalChainInputLinkedTo | Unset
        if isinstance(_linked_to, Unset):
            linked_to = UNSET
        else:
            linked_to = check_update_approval_chain_input_linked_to(_linked_to)

        _stages = d.pop("stages", UNSET)
        stages: list[ApprovalStageDefInput] | Unset = UNSET
        if _stages is not UNSET:
            stages = []
            for stages_item_data in _stages:
                stages_item = ApprovalStageDefInput.from_dict(stages_item_data)

                stages.append(stages_item)

        _groups = d.pop("groups", UNSET)
        groups: list[ApprovalStageGroupDefInput] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = ApprovalStageGroupDefInput.from_dict(groups_item_data)

                groups.append(groups_item)

        update_approval_chain_input = cls(
            use_default=use_default,
            linked_to=linked_to,
            stages=stages,
            groups=groups,
        )

        update_approval_chain_input.additional_properties = d
        return update_approval_chain_input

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
