from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_reach_blocked_by import (
    StatementReachBlockedBy,
    check_statement_reach_blocked_by,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_reach_sendable import StatementReachSendable


T = TypeVar("T", bound="StatementReach")


@_attrs_define
class StatementReach:
    """
    Attributes:
        on_pleaxy (Union[Unset, bool]):
        email (Union[Unset, str]):
        can_send (Union[Unset, bool]):
        blocked_by (Union[Unset, StatementReachBlockedBy]):
        sendable (Union[Unset, StatementReachSendable]):
    """

    on_pleaxy: Union[Unset, bool] = UNSET
    email: Union[Unset, str] = UNSET
    can_send: Union[Unset, bool] = UNSET
    blocked_by: Union[Unset, StatementReachBlockedBy] = UNSET
    sendable: Union[Unset, "StatementReachSendable"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        on_pleaxy = self.on_pleaxy

        email = self.email

        can_send = self.can_send

        blocked_by: Union[Unset, str] = UNSET
        if not isinstance(self.blocked_by, Unset):
            blocked_by = self.blocked_by

        sendable: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.sendable, Unset):
            sendable = self.sendable.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if on_pleaxy is not UNSET:
            field_dict["onPleaxy"] = on_pleaxy
        if email is not UNSET:
            field_dict["email"] = email
        if can_send is not UNSET:
            field_dict["canSend"] = can_send
        if blocked_by is not UNSET:
            field_dict["blockedBy"] = blocked_by
        if sendable is not UNSET:
            field_dict["sendable"] = sendable

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.statement_reach_sendable import StatementReachSendable

        d = src_dict.copy()
        on_pleaxy = d.pop("onPleaxy", UNSET)

        email = d.pop("email", UNSET)

        can_send = d.pop("canSend", UNSET)

        _blocked_by = d.pop("blockedBy", UNSET)
        blocked_by: Union[Unset, StatementReachBlockedBy]
        if isinstance(_blocked_by, Unset):
            blocked_by = UNSET
        else:
            blocked_by = check_statement_reach_blocked_by(_blocked_by)

        _sendable = d.pop("sendable", UNSET)
        sendable: Union[Unset, StatementReachSendable]
        if isinstance(_sendable, Unset):
            sendable = UNSET
        else:
            sendable = StatementReachSendable.from_dict(_sendable)

        statement_reach = cls(
            on_pleaxy=on_pleaxy,
            email=email,
            can_send=can_send,
            blocked_by=blocked_by,
            sendable=sendable,
        )

        statement_reach.additional_properties = d
        return statement_reach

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
