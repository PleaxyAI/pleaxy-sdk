from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sourcing_activity_action import (
    SourcingActivityAction,
    check_sourcing_activity_action,
)
from ..models.sourcing_activity_actor import (
    SourcingActivityActor,
    check_sourcing_activity_actor,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_activity_detail import SourcingActivityDetail


T = TypeVar("T", bound="SourcingActivity")


@_attrs_define
class SourcingActivity:
    """
    Attributes:
        at (str | Unset):
        actor (SourcingActivityActor | Unset):
        actor_name (str | Unset):
        action (SourcingActivityAction | Unset):
        supplier_key (str | Unset):
        supplier_name (str | Unset):
        detail (SourcingActivityDetail | Unset):
    """

    at: str | Unset = UNSET
    actor: SourcingActivityActor | Unset = UNSET
    actor_name: str | Unset = UNSET
    action: SourcingActivityAction | Unset = UNSET
    supplier_key: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    detail: SourcingActivityDetail | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        actor: str | Unset = UNSET
        if not isinstance(self.actor, Unset):
            actor = self.actor

        actor_name = self.actor_name

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        supplier_key = self.supplier_key

        supplier_name = self.supplier_name

        detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail, Unset):
            detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if actor is not UNSET:
            field_dict["actor"] = actor
        if actor_name is not UNSET:
            field_dict["actorName"] = actor_name
        if action is not UNSET:
            field_dict["action"] = action
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_activity_detail import SourcingActivityDetail

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _actor = d.pop("actor", UNSET)
        actor: SourcingActivityActor | Unset
        if isinstance(_actor, Unset):
            actor = UNSET
        else:
            actor = check_sourcing_activity_actor(_actor)

        actor_name = d.pop("actorName", UNSET)

        _action = d.pop("action", UNSET)
        action: SourcingActivityAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_sourcing_activity_action(_action)

        supplier_key = d.pop("supplierKey", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        _detail = d.pop("detail", UNSET)
        detail: SourcingActivityDetail | Unset
        if isinstance(_detail, Unset):
            detail = UNSET
        else:
            detail = SourcingActivityDetail.from_dict(_detail)

        sourcing_activity = cls(
            at=at,
            actor=actor,
            actor_name=actor_name,
            action=action,
            supplier_key=supplier_key,
            supplier_name=supplier_name,
            detail=detail,
        )

        sourcing_activity.additional_properties = d
        return sourcing_activity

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
