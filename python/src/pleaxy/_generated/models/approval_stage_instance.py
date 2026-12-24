from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_stage_instance_self_approval_basis import (
    ApprovalStageInstanceSelfApprovalBasis,
    check_approval_stage_instance_self_approval_basis,
)
from ..models.approval_stage_instance_status import (
    ApprovalStageInstanceStatus,
    check_approval_stage_instance_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalStageInstance")


@_attrs_define
class ApprovalStageInstance:
    """
    Attributes:
        id (str):
        label (str | Unset):
        approver_employee_key (str | Unset):
        approver_name (str | Unset):
        status (ApprovalStageInstanceStatus | Unset):
        self_approval_basis (ApprovalStageInstanceSelfApprovalBasis | Unset):
    """

    id: str
    label: str | Unset = UNSET
    approver_employee_key: str | Unset = UNSET
    approver_name: str | Unset = UNSET
    status: ApprovalStageInstanceStatus | Unset = UNSET
    self_approval_basis: ApprovalStageInstanceSelfApprovalBasis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label = self.label

        approver_employee_key = self.approver_employee_key

        approver_name = self.approver_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        self_approval_basis: str | Unset = UNSET
        if not isinstance(self.self_approval_basis, Unset):
            self_approval_basis = self.self_approval_basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if approver_employee_key is not UNSET:
            field_dict["approverEmployeeKey"] = approver_employee_key
        if approver_name is not UNSET:
            field_dict["approverName"] = approver_name
        if status is not UNSET:
            field_dict["status"] = status
        if self_approval_basis is not UNSET:
            field_dict["selfApprovalBasis"] = self_approval_basis

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        label = d.pop("label", UNSET)

        approver_employee_key = d.pop("approverEmployeeKey", UNSET)

        approver_name = d.pop("approverName", UNSET)

        _status = d.pop("status", UNSET)
        status: ApprovalStageInstanceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_approval_stage_instance_status(_status)

        _self_approval_basis = d.pop("selfApprovalBasis", UNSET)
        self_approval_basis: ApprovalStageInstanceSelfApprovalBasis | Unset
        if isinstance(_self_approval_basis, Unset):
            self_approval_basis = UNSET
        else:
            self_approval_basis = check_approval_stage_instance_self_approval_basis(
                _self_approval_basis
            )

        approval_stage_instance = cls(
            id=id,
            label=label,
            approver_employee_key=approver_employee_key,
            approver_name=approver_name,
            status=status,
            self_approval_basis=self_approval_basis,
        )

        approval_stage_instance.additional_properties = d
        return approval_stage_instance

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
