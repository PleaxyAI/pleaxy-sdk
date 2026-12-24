from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.self_approval_record_basis import (
    SelfApprovalRecordBasis,
    check_self_approval_record_basis,
)
from ..models.self_approval_record_waived_exclusion import (
    SelfApprovalRecordWaivedExclusion,
    check_self_approval_record_waived_exclusion,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SelfApprovalRecord")


@_attrs_define
class SelfApprovalRecord:
    """
    Attributes:
        basis (SelfApprovalRecordBasis | Unset):
        eligible_approver_count (float | Unset):
        evaluated_at (str | Unset):
        waived_exclusion (SelfApprovalRecordWaivedExclusion | Unset):
    """

    basis: SelfApprovalRecordBasis | Unset = UNSET
    eligible_approver_count: float | Unset = UNSET
    evaluated_at: str | Unset = UNSET
    waived_exclusion: SelfApprovalRecordWaivedExclusion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis

        eligible_approver_count = self.eligible_approver_count

        evaluated_at = self.evaluated_at

        waived_exclusion: str | Unset = UNSET
        if not isinstance(self.waived_exclusion, Unset):
            waived_exclusion = self.waived_exclusion

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if basis is not UNSET:
            field_dict["basis"] = basis
        if eligible_approver_count is not UNSET:
            field_dict["eligibleApproverCount"] = eligible_approver_count
        if evaluated_at is not UNSET:
            field_dict["evaluatedAt"] = evaluated_at
        if waived_exclusion is not UNSET:
            field_dict["waivedExclusion"] = waived_exclusion

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _basis = d.pop("basis", UNSET)
        basis: SelfApprovalRecordBasis | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = check_self_approval_record_basis(_basis)

        eligible_approver_count = d.pop("eligibleApproverCount", UNSET)

        evaluated_at = d.pop("evaluatedAt", UNSET)

        _waived_exclusion = d.pop("waivedExclusion", UNSET)
        waived_exclusion: SelfApprovalRecordWaivedExclusion | Unset
        if isinstance(_waived_exclusion, Unset):
            waived_exclusion = UNSET
        else:
            waived_exclusion = check_self_approval_record_waived_exclusion(
                _waived_exclusion
            )

        self_approval_record = cls(
            basis=basis,
            eligible_approver_count=eligible_approver_count,
            evaluated_at=evaluated_at,
            waived_exclusion=waived_exclusion,
        )

        self_approval_record.additional_properties = d
        return self_approval_record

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
