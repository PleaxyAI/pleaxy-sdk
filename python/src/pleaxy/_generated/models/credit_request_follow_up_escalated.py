from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.credit_request_follow_up_escalated_reason import (
    CreditRequestFollowUpEscalatedReason,
    check_credit_request_follow_up_escalated_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestFollowUpEscalated")


@_attrs_define
class CreditRequestFollowUpEscalated:
    """
    Attributes:
        at (Union[Unset, str]):
        reason (Union[Unset, CreditRequestFollowUpEscalatedReason]):
    """

    at: Union[Unset, str] = UNSET
    reason: Union[Unset, CreditRequestFollowUpEscalatedReason] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        at = self.at

        reason: Union[Unset, str] = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        at = d.pop("at", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: Union[Unset, CreditRequestFollowUpEscalatedReason]
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_credit_request_follow_up_escalated_reason(_reason)

        credit_request_follow_up_escalated = cls(
            at=at,
            reason=reason,
        )

        credit_request_follow_up_escalated.additional_properties = d
        return credit_request_follow_up_escalated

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
