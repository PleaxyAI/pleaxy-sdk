from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.webhook_delivery_last_error_code import (
    WebhookDeliveryLastErrorCode,
    check_webhook_delivery_last_error_code,
)
from ..models.webhook_delivery_status import (
    WebhookDeliveryStatus,
    check_webhook_delivery_status,
)
from ..models.webhook_delivery_type import (
    WebhookDeliveryType,
    check_webhook_delivery_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        event_id (str | Unset):
        endpoint_id (str | Unset):
        type_ (WebhookDeliveryType | Unset):
        status (WebhookDeliveryStatus | Unset):
        attempts (float | Unset):
        created_at (str | Unset):
        next_attempt_at (str | Unset):
        last_attempt_at (str | Unset):
        last_status (float | Unset):
        last_error_code (WebhookDeliveryLastErrorCode | Unset):
        delivered_at (str | Unset):
    """

    event_id: str | Unset = UNSET
    endpoint_id: str | Unset = UNSET
    type_: WebhookDeliveryType | Unset = UNSET
    status: WebhookDeliveryStatus | Unset = UNSET
    attempts: float | Unset = UNSET
    created_at: str | Unset = UNSET
    next_attempt_at: str | Unset = UNSET
    last_attempt_at: str | Unset = UNSET
    last_status: float | Unset = UNSET
    last_error_code: WebhookDeliveryLastErrorCode | Unset = UNSET
    delivered_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_id = self.event_id

        endpoint_id = self.endpoint_id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        attempts = self.attempts

        created_at = self.created_at

        next_attempt_at = self.next_attempt_at

        last_attempt_at = self.last_attempt_at

        last_status = self.last_status

        last_error_code: str | Unset = UNSET
        if not isinstance(self.last_error_code, Unset):
            last_error_code = self.last_error_code

        delivered_at = self.delivered_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if event_id is not UNSET:
            field_dict["eventId"] = event_id
        if endpoint_id is not UNSET:
            field_dict["endpointId"] = endpoint_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if next_attempt_at is not UNSET:
            field_dict["nextAttemptAt"] = next_attempt_at
        if last_attempt_at is not UNSET:
            field_dict["lastAttemptAt"] = last_attempt_at
        if last_status is not UNSET:
            field_dict["lastStatus"] = last_status
        if last_error_code is not UNSET:
            field_dict["lastErrorCode"] = last_error_code
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        event_id = d.pop("eventId", UNSET)

        endpoint_id = d.pop("endpointId", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: WebhookDeliveryType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_webhook_delivery_type(_type_)

        _status = d.pop("status", UNSET)
        status: WebhookDeliveryStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_webhook_delivery_status(_status)

        attempts = d.pop("attempts", UNSET)

        created_at = d.pop("createdAt", UNSET)

        next_attempt_at = d.pop("nextAttemptAt", UNSET)

        last_attempt_at = d.pop("lastAttemptAt", UNSET)

        last_status = d.pop("lastStatus", UNSET)

        _last_error_code = d.pop("lastErrorCode", UNSET)
        last_error_code: WebhookDeliveryLastErrorCode | Unset
        if isinstance(_last_error_code, Unset):
            last_error_code = UNSET
        else:
            last_error_code = check_webhook_delivery_last_error_code(_last_error_code)

        delivered_at = d.pop("deliveredAt", UNSET)

        webhook_delivery = cls(
            event_id=event_id,
            endpoint_id=endpoint_id,
            type_=type_,
            status=status,
            attempts=attempts,
            created_at=created_at,
            next_attempt_at=next_attempt_at,
            last_attempt_at=last_attempt_at,
            last_status=last_status,
            last_error_code=last_error_code,
            delivered_at=delivered_at,
        )

        webhook_delivery.additional_properties = d
        return webhook_delivery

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
