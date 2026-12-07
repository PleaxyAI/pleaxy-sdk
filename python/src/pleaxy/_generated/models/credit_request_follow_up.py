from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credit_request_follow_up_escalated import (
        CreditRequestFollowUpEscalated,
    )


T = TypeVar("T", bound="CreditRequestFollowUp")


@_attrs_define
class CreditRequestFollowUp:
    """
    Attributes:
        respond_by (Union[Unset, str]):
        window_days (Union[Unset, float]):
        reminders (Union[Unset, List[str]]):
        due_guard_on (Union[Unset, str]):
        due_guard_at (Union[Unset, str]):
        escalated (Union[Unset, CreditRequestFollowUpEscalated]):
    """

    respond_by: Union[Unset, str] = UNSET
    window_days: Union[Unset, float] = UNSET
    reminders: Union[Unset, List[str]] = UNSET
    due_guard_on: Union[Unset, str] = UNSET
    due_guard_at: Union[Unset, str] = UNSET
    escalated: Union[Unset, "CreditRequestFollowUpEscalated"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        respond_by = self.respond_by

        window_days = self.window_days

        reminders: Union[Unset, List[str]] = UNSET
        if not isinstance(self.reminders, Unset):
            reminders = self.reminders

        due_guard_on = self.due_guard_on

        due_guard_at = self.due_guard_at

        escalated: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.escalated, Unset):
            escalated = self.escalated.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if respond_by is not UNSET:
            field_dict["respondBy"] = respond_by
        if window_days is not UNSET:
            field_dict["windowDays"] = window_days
        if reminders is not UNSET:
            field_dict["reminders"] = reminders
        if due_guard_on is not UNSET:
            field_dict["dueGuardOn"] = due_guard_on
        if due_guard_at is not UNSET:
            field_dict["dueGuardAt"] = due_guard_at
        if escalated is not UNSET:
            field_dict["escalated"] = escalated

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.credit_request_follow_up_escalated import (
            CreditRequestFollowUpEscalated,
        )

        d = src_dict.copy()
        respond_by = d.pop("respondBy", UNSET)

        window_days = d.pop("windowDays", UNSET)

        reminders = cast(List[str], d.pop("reminders", UNSET))

        due_guard_on = d.pop("dueGuardOn", UNSET)

        due_guard_at = d.pop("dueGuardAt", UNSET)

        _escalated = d.pop("escalated", UNSET)
        escalated: Union[Unset, CreditRequestFollowUpEscalated]
        if isinstance(_escalated, Unset):
            escalated = UNSET
        else:
            escalated = CreditRequestFollowUpEscalated.from_dict(_escalated)

        credit_request_follow_up = cls(
            respond_by=respond_by,
            window_days=window_days,
            reminders=reminders,
            due_guard_on=due_guard_on,
            due_guard_at=due_guard_at,
            escalated=escalated,
        )

        credit_request_follow_up.additional_properties = d
        return credit_request_follow_up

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
