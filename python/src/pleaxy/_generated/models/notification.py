from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.notification_audience import (
    NotificationAudience,
    check_notification_audience,
)
from ..models.notification_type import NotificationType, check_notification_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_resolution import NotificationResolution
    from ..models.server_message_params import ServerMessageParams


T = TypeVar("T", bound="Notification")


@_attrs_define
class Notification:
    """
    Attributes:
        id (str):
        audience (NotificationAudience | Unset):
        recipient_employee_key (str | Unset):
        type_ (NotificationType | Unset):
        title (str | Unset):
        body (str | Unset):
        title_message_id (str | Unset):
        title_params (ServerMessageParams | Unset):
        body_message_id (str | Unset):
        body_params (ServerMessageParams | Unset):
        related_id (str | Unset):
        stage_id (str | Unset):
        buyer_workspace_id (str | Unset):
        created_at (str | Unset):
        read (bool | Unset):
        resolution (NotificationResolution | Unset):
    """

    id: str
    audience: NotificationAudience | Unset = UNSET
    recipient_employee_key: str | Unset = UNSET
    type_: NotificationType | Unset = UNSET
    title: str | Unset = UNSET
    body: str | Unset = UNSET
    title_message_id: str | Unset = UNSET
    title_params: ServerMessageParams | Unset = UNSET
    body_message_id: str | Unset = UNSET
    body_params: ServerMessageParams | Unset = UNSET
    related_id: str | Unset = UNSET
    stage_id: str | Unset = UNSET
    buyer_workspace_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    read: bool | Unset = UNSET
    resolution: NotificationResolution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience

        recipient_employee_key = self.recipient_employee_key

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        title = self.title

        body = self.body

        title_message_id = self.title_message_id

        title_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.title_params, Unset):
            title_params = self.title_params.to_dict()

        body_message_id = self.body_message_id

        body_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.body_params, Unset):
            body_params = self.body_params.to_dict()

        related_id = self.related_id

        stage_id = self.stage_id

        buyer_workspace_id = self.buyer_workspace_id

        created_at = self.created_at

        read = self.read

        resolution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resolution, Unset):
            resolution = self.resolution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if audience is not UNSET:
            field_dict["audience"] = audience
        if recipient_employee_key is not UNSET:
            field_dict["recipientEmployeeKey"] = recipient_employee_key
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if body is not UNSET:
            field_dict["body"] = body
        if title_message_id is not UNSET:
            field_dict["titleMessageId"] = title_message_id
        if title_params is not UNSET:
            field_dict["titleParams"] = title_params
        if body_message_id is not UNSET:
            field_dict["bodyMessageId"] = body_message_id
        if body_params is not UNSET:
            field_dict["bodyParams"] = body_params
        if related_id is not UNSET:
            field_dict["relatedId"] = related_id
        if stage_id is not UNSET:
            field_dict["stageId"] = stage_id
        if buyer_workspace_id is not UNSET:
            field_dict["buyerWorkspaceId"] = buyer_workspace_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if read is not UNSET:
            field_dict["read"] = read
        if resolution is not UNSET:
            field_dict["resolution"] = resolution

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.notification_resolution import NotificationResolution
        from ..models.server_message_params import ServerMessageParams

        d = dict(src_dict)
        id = d.pop("id")

        _audience = d.pop("audience", UNSET)
        audience: NotificationAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = check_notification_audience(_audience)

        recipient_employee_key = d.pop("recipientEmployeeKey", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: NotificationType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_notification_type(_type_)

        title = d.pop("title", UNSET)

        body = d.pop("body", UNSET)

        title_message_id = d.pop("titleMessageId", UNSET)

        _title_params = d.pop("titleParams", UNSET)
        title_params: ServerMessageParams | Unset
        if isinstance(_title_params, Unset):
            title_params = UNSET
        else:
            title_params = ServerMessageParams.from_dict(_title_params)

        body_message_id = d.pop("bodyMessageId", UNSET)

        _body_params = d.pop("bodyParams", UNSET)
        body_params: ServerMessageParams | Unset
        if isinstance(_body_params, Unset):
            body_params = UNSET
        else:
            body_params = ServerMessageParams.from_dict(_body_params)

        related_id = d.pop("relatedId", UNSET)

        stage_id = d.pop("stageId", UNSET)

        buyer_workspace_id = d.pop("buyerWorkspaceId", UNSET)

        created_at = d.pop("createdAt", UNSET)

        read = d.pop("read", UNSET)

        _resolution = d.pop("resolution", UNSET)
        resolution: NotificationResolution | Unset
        if isinstance(_resolution, Unset):
            resolution = UNSET
        else:
            resolution = NotificationResolution.from_dict(_resolution)

        notification = cls(
            id=id,
            audience=audience,
            recipient_employee_key=recipient_employee_key,
            type_=type_,
            title=title,
            body=body,
            title_message_id=title_message_id,
            title_params=title_params,
            body_message_id=body_message_id,
            body_params=body_params,
            related_id=related_id,
            stage_id=stage_id,
            buyer_workspace_id=buyer_workspace_id,
            created_at=created_at,
            read=read,
            resolution=resolution,
        )

        notification.additional_properties = d
        return notification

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
