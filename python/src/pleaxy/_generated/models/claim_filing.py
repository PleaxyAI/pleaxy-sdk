from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.claim_filing_blocked_by import (
    ClaimFilingBlockedBy,
    check_claim_filing_blocked_by,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ClaimFiling")


@_attrs_define
class ClaimFiling:
    """
    Attributes:
        can_send (Union[Unset, bool]):
        on_pleaxy (Union[Unset, bool]):
        email (Union[Unset, str]):
        blocked_by (Union[Unset, ClaimFilingBlockedBy]):
    """

    can_send: Union[Unset, bool] = UNSET
    on_pleaxy: Union[Unset, bool] = UNSET
    email: Union[Unset, str] = UNSET
    blocked_by: Union[Unset, ClaimFilingBlockedBy] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        can_send = self.can_send

        on_pleaxy = self.on_pleaxy

        email = self.email

        blocked_by: Union[Unset, str] = UNSET
        if not isinstance(self.blocked_by, Unset):
            blocked_by = self.blocked_by

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_send is not UNSET:
            field_dict["canSend"] = can_send
        if on_pleaxy is not UNSET:
            field_dict["onPleaxy"] = on_pleaxy
        if email is not UNSET:
            field_dict["email"] = email
        if blocked_by is not UNSET:
            field_dict["blockedBy"] = blocked_by

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        can_send = d.pop("canSend", UNSET)

        on_pleaxy = d.pop("onPleaxy", UNSET)

        email = d.pop("email", UNSET)

        _blocked_by = d.pop("blockedBy", UNSET)
        blocked_by: Union[Unset, ClaimFilingBlockedBy]
        if isinstance(_blocked_by, Unset):
            blocked_by = UNSET
        else:
            blocked_by = check_claim_filing_blocked_by(_blocked_by)

        claim_filing = cls(
            can_send=can_send,
            on_pleaxy=on_pleaxy,
            email=email,
            blocked_by=blocked_by,
        )

        claim_filing.additional_properties = d
        return claim_filing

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
