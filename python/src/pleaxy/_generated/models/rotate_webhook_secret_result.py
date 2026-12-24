from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rotate_webhook_secret_result_events_item import (
    RotateWebhookSecretResultEventsItem,
    check_rotate_webhook_secret_result_events_item,
)
from ..models.rotate_webhook_secret_result_last_error_code import (
    RotateWebhookSecretResultLastErrorCode,
    check_rotate_webhook_secret_result_last_error_code,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RotateWebhookSecretResult")


@_attrs_define
class RotateWebhookSecretResult:
    """
    Attributes:
        id (str):
        url (str | Unset):
        description (str | Unset):
        events (list[RotateWebhookSecretResultEventsItem] | Unset):
        enabled (bool | Unset):
        created_at (str | Unset):
        created_by (str | Unset):
        updated_at (str | Unset):
        last_attempt_at (str | Unset):
        last_status (float | Unset):
        last_error_code (RotateWebhookSecretResultLastErrorCode | Unset):
        last_success_at (str | Unset):
        failed_deliveries (float | Unset):
        secret_hint (str | Unset):
        secret (str | Unset):
    """

    id: str
    url: str | Unset = UNSET
    description: str | Unset = UNSET
    events: list[RotateWebhookSecretResultEventsItem] | Unset = UNSET
    enabled: bool | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    last_attempt_at: str | Unset = UNSET
    last_status: float | Unset = UNSET
    last_error_code: RotateWebhookSecretResultLastErrorCode | Unset = UNSET
    last_success_at: str | Unset = UNSET
    failed_deliveries: float | Unset = UNSET
    secret_hint: str | Unset = UNSET
    secret: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        description = self.description

        events: list[str] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item: str = events_item_data
                events.append(events_item)

        enabled = self.enabled

        created_at = self.created_at

        created_by = self.created_by

        updated_at = self.updated_at

        last_attempt_at = self.last_attempt_at

        last_status = self.last_status

        last_error_code: str | Unset = UNSET
        if not isinstance(self.last_error_code, Unset):
            last_error_code = self.last_error_code

        last_success_at = self.last_success_at

        failed_deliveries = self.failed_deliveries

        secret_hint = self.secret_hint

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url
        if description is not UNSET:
            field_dict["description"] = description
        if events is not UNSET:
            field_dict["events"] = events
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if last_attempt_at is not UNSET:
            field_dict["lastAttemptAt"] = last_attempt_at
        if last_status is not UNSET:
            field_dict["lastStatus"] = last_status
        if last_error_code is not UNSET:
            field_dict["lastErrorCode"] = last_error_code
        if last_success_at is not UNSET:
            field_dict["lastSuccessAt"] = last_success_at
        if failed_deliveries is not UNSET:
            field_dict["failedDeliveries"] = failed_deliveries
        if secret_hint is not UNSET:
            field_dict["secretHint"] = secret_hint
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url", UNSET)

        description = d.pop("description", UNSET)

        _events = d.pop("events", UNSET)
        events: list[RotateWebhookSecretResultEventsItem] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = check_rotate_webhook_secret_result_events_item(
                    events_item_data
                )

                events.append(events_item)

        enabled = d.pop("enabled", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        last_attempt_at = d.pop("lastAttemptAt", UNSET)

        last_status = d.pop("lastStatus", UNSET)

        _last_error_code = d.pop("lastErrorCode", UNSET)
        last_error_code: RotateWebhookSecretResultLastErrorCode | Unset
        if isinstance(_last_error_code, Unset):
            last_error_code = UNSET
        else:
            last_error_code = check_rotate_webhook_secret_result_last_error_code(
                _last_error_code
            )

        last_success_at = d.pop("lastSuccessAt", UNSET)

        failed_deliveries = d.pop("failedDeliveries", UNSET)

        secret_hint = d.pop("secretHint", UNSET)

        secret = d.pop("secret", UNSET)

        rotate_webhook_secret_result = cls(
            id=id,
            url=url,
            description=description,
            events=events,
            enabled=enabled,
            created_at=created_at,
            created_by=created_by,
            updated_at=updated_at,
            last_attempt_at=last_attempt_at,
            last_status=last_status,
            last_error_code=last_error_code,
            last_success_at=last_success_at,
            failed_deliveries=failed_deliveries,
            secret_hint=secret_hint,
            secret=secret,
        )

        rotate_webhook_secret_result.additional_properties = d
        return rotate_webhook_secret_result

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
