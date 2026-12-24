from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_chain_settings_linked_to import (
    ApprovalChainSettingsLinkedTo,
    check_approval_chain_settings_linked_to,
)
from ..models.approval_chain_settings_process import (
    ApprovalChainSettingsProcess,
    check_approval_chain_settings_process,
)
from ..models.approval_chain_settings_source import (
    ApprovalChainSettingsSource,
    check_approval_chain_settings_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_chain_settings_requester_rule import (
        ApprovalChainSettingsRequesterRule,
    )
    from ..models.approval_stage_group_def import ApprovalStageGroupDef


T = TypeVar("T", bound="ApprovalChainSettings")


@_attrs_define
class ApprovalChainSettings:
    """
    Attributes:
        process (ApprovalChainSettingsProcess | Unset):
        linked_to (ApprovalChainSettingsLinkedTo | Unset):
        groups (list[ApprovalStageGroupDef] | Unset):
        source (ApprovalChainSettingsSource | Unset):
        default_approver_is_admin (bool | Unset):
        requester_rule (ApprovalChainSettingsRequesterRule | Unset):
    """

    process: ApprovalChainSettingsProcess | Unset = UNSET
    linked_to: ApprovalChainSettingsLinkedTo | Unset = UNSET
    groups: list[ApprovalStageGroupDef] | Unset = UNSET
    source: ApprovalChainSettingsSource | Unset = UNSET
    default_approver_is_admin: bool | Unset = UNSET
    requester_rule: ApprovalChainSettingsRequesterRule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process: str | Unset = UNSET
        if not isinstance(self.process, Unset):
            process = self.process

        linked_to: str | Unset = UNSET
        if not isinstance(self.linked_to, Unset):
            linked_to = self.linked_to

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        default_approver_is_admin = self.default_approver_is_admin

        requester_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.requester_rule, Unset):
            requester_rule = self.requester_rule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if process is not UNSET:
            field_dict["process"] = process
        if linked_to is not UNSET:
            field_dict["linkedTo"] = linked_to
        if groups is not UNSET:
            field_dict["groups"] = groups
        if source is not UNSET:
            field_dict["source"] = source
        if default_approver_is_admin is not UNSET:
            field_dict["defaultApproverIsAdmin"] = default_approver_is_admin
        if requester_rule is not UNSET:
            field_dict["requesterRule"] = requester_rule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_chain_settings_requester_rule import (
            ApprovalChainSettingsRequesterRule,
        )
        from ..models.approval_stage_group_def import ApprovalStageGroupDef

        d = dict(src_dict)
        _process = d.pop("process", UNSET)
        process: ApprovalChainSettingsProcess | Unset
        if isinstance(_process, Unset):
            process = UNSET
        else:
            process = check_approval_chain_settings_process(_process)

        _linked_to = d.pop("linkedTo", UNSET)
        linked_to: ApprovalChainSettingsLinkedTo | Unset
        if isinstance(_linked_to, Unset):
            linked_to = UNSET
        else:
            linked_to = check_approval_chain_settings_linked_to(_linked_to)

        _groups = d.pop("groups", UNSET)
        groups: list[ApprovalStageGroupDef] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = ApprovalStageGroupDef.from_dict(groups_item_data)

                groups.append(groups_item)

        _source = d.pop("source", UNSET)
        source: ApprovalChainSettingsSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_approval_chain_settings_source(_source)

        default_approver_is_admin = d.pop("defaultApproverIsAdmin", UNSET)

        _requester_rule = d.pop("requesterRule", UNSET)
        requester_rule: ApprovalChainSettingsRequesterRule | Unset
        if isinstance(_requester_rule, Unset):
            requester_rule = UNSET
        else:
            requester_rule = ApprovalChainSettingsRequesterRule.from_dict(
                _requester_rule
            )

        approval_chain_settings = cls(
            process=process,
            linked_to=linked_to,
            groups=groups,
            source=source,
            default_approver_is_admin=default_approver_is_admin,
            requester_rule=requester_rule,
        )

        approval_chain_settings.additional_properties = d
        return approval_chain_settings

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
