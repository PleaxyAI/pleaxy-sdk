from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.inbound_email_decision_action import (
    InboundEmailDecisionAction,
    check_inbound_email_decision_action,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InboundEmailDecision")


@_attrs_define
class InboundEmailDecision:
    """
    Attributes:
        action (InboundEmailDecisionAction | Unset):
        by (str | Unset):
        at (str | Unset):
        confirmation_id (str | Unset):
        shipment_id (str | Unset):
    """

    action: InboundEmailDecisionAction | Unset = UNSET
    by: str | Unset = UNSET
    at: str | Unset = UNSET
    confirmation_id: str | Unset = UNSET
    shipment_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        by = self.by

        at = self.at

        confirmation_id = self.confirmation_id

        shipment_id = self.shipment_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if by is not UNSET:
            field_dict["by"] = by
        if at is not UNSET:
            field_dict["at"] = at
        if confirmation_id is not UNSET:
            field_dict["confirmationId"] = confirmation_id
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: InboundEmailDecisionAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_inbound_email_decision_action(_action)

        by = d.pop("by", UNSET)

        at = d.pop("at", UNSET)

        confirmation_id = d.pop("confirmationId", UNSET)

        shipment_id = d.pop("shipmentId", UNSET)

        inbound_email_decision = cls(
            action=action,
            by=by,
            at=at,
            confirmation_id=confirmation_id,
            shipment_id=shipment_id,
        )

        inbound_email_decision.additional_properties = d
        return inbound_email_decision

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
