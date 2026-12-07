from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_version_acknowledgement_status import (
    ContractVersionAcknowledgementStatus,
    check_contract_version_acknowledgement_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractVersionAcknowledgement")


@_attrs_define
class ContractVersionAcknowledgement:
    """
    Attributes:
        version (Union[Unset, float]):
        status (Union[Unset, ContractVersionAcknowledgementStatus]):
        requested_at (Union[Unset, str]):
        answered_at (Union[Unset, str]):
        answered_by (Union[Unset, str]):
        reason (Union[Unset, str]):
    """

    version: Union[Unset, float] = UNSET
    status: Union[Unset, ContractVersionAcknowledgementStatus] = UNSET
    requested_at: Union[Unset, str] = UNSET
    answered_at: Union[Unset, str] = UNSET
    answered_by: Union[Unset, str] = UNSET
    reason: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        version = self.version

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        requested_at = self.requested_at

        answered_at = self.answered_at

        answered_by = self.answered_by

        reason = self.reason

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if status is not UNSET:
            field_dict["status"] = status
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if answered_at is not UNSET:
            field_dict["answeredAt"] = answered_at
        if answered_by is not UNSET:
            field_dict["answeredBy"] = answered_by
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        version = d.pop("version", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, ContractVersionAcknowledgementStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_version_acknowledgement_status(_status)

        requested_at = d.pop("requestedAt", UNSET)

        answered_at = d.pop("answeredAt", UNSET)

        answered_by = d.pop("answeredBy", UNSET)

        reason = d.pop("reason", UNSET)

        contract_version_acknowledgement = cls(
            version=version,
            status=status,
            requested_at=requested_at,
            answered_at=answered_at,
            answered_by=answered_by,
            reason=reason,
        )

        contract_version_acknowledgement.additional_properties = d
        return contract_version_acknowledgement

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
