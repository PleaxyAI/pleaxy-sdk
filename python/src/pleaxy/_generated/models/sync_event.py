from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sync_event_document_type import (
    SyncEventDocumentType,
    check_sync_event_document_type,
)
from ..models.sync_event_type import SyncEventType, check_sync_event_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="SyncEvent")


@_attrs_define
class SyncEvent:
    """
    Attributes:
        id (str):
        at (str | Unset):
        type_ (SyncEventType | Unset):
        document_type (SyncEventDocumentType | Unset):
        document_id (str | Unset):
        buyer_workspace_id (str | Unset):
    """

    id: str
    at: str | Unset = UNSET
    type_: SyncEventType | Unset = UNSET
    document_type: SyncEventDocumentType | Unset = UNSET
    document_id: str | Unset = UNSET
    buyer_workspace_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        at = self.at

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        document_id = self.document_id

        buyer_workspace_id = self.buyer_workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if type_ is not UNSET:
            field_dict["type"] = type_
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if buyer_workspace_id is not UNSET:
            field_dict["buyerWorkspaceId"] = buyer_workspace_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        at = d.pop("at", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SyncEventType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_sync_event_type(_type_)

        _document_type = d.pop("documentType", UNSET)
        document_type: SyncEventDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_sync_event_document_type(_document_type)

        document_id = d.pop("documentId", UNSET)

        buyer_workspace_id = d.pop("buyerWorkspaceId", UNSET)

        sync_event = cls(
            id=id,
            at=at,
            type_=type_,
            document_type=document_type,
            document_id=document_id,
            buyer_workspace_id=buyer_workspace_id,
        )

        sync_event.additional_properties = d
        return sync_event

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
