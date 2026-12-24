from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_activity_entry_actor_side import (
    InvoiceActivityEntryActorSide,
    check_invoice_activity_entry_actor_side,
)
from ..models.invoice_activity_entry_kind import (
    InvoiceActivityEntryKind,
    check_invoice_activity_entry_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_comment_view import DocumentCommentView
    from ..models.invoice_activity_entry_data import InvoiceActivityEntryData


T = TypeVar("T", bound="InvoiceActivityEntry")


@_attrs_define
class InvoiceActivityEntry:
    """
    Attributes:
        id (str):
        at (str | Unset):
        kind (InvoiceActivityEntryKind | Unset):
        actor_name (str | Unset):
        actor_key (str | Unset):
        actor_side (InvoiceActivityEntryActorSide | Unset):
        data (InvoiceActivityEntryData | Unset):
        comment (DocumentCommentView | Unset):
    """

    id: str
    at: str | Unset = UNSET
    kind: InvoiceActivityEntryKind | Unset = UNSET
    actor_name: str | Unset = UNSET
    actor_key: str | Unset = UNSET
    actor_side: InvoiceActivityEntryActorSide | Unset = UNSET
    data: InvoiceActivityEntryData | Unset = UNSET
    comment: DocumentCommentView | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        at = self.at

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        actor_name = self.actor_name

        actor_key = self.actor_key

        actor_side: str | Unset = UNSET
        if not isinstance(self.actor_side, Unset):
            actor_side = self.actor_side

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        comment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.comment, Unset):
            comment = self.comment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if kind is not UNSET:
            field_dict["kind"] = kind
        if actor_name is not UNSET:
            field_dict["actorName"] = actor_name
        if actor_key is not UNSET:
            field_dict["actorKey"] = actor_key
        if actor_side is not UNSET:
            field_dict["actorSide"] = actor_side
        if data is not UNSET:
            field_dict["data"] = data
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.document_comment_view import DocumentCommentView
        from ..models.invoice_activity_entry_data import InvoiceActivityEntryData

        d = dict(src_dict)
        id = d.pop("id")

        at = d.pop("at", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: InvoiceActivityEntryKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_invoice_activity_entry_kind(_kind)

        actor_name = d.pop("actorName", UNSET)

        actor_key = d.pop("actorKey", UNSET)

        _actor_side = d.pop("actorSide", UNSET)
        actor_side: InvoiceActivityEntryActorSide | Unset
        if isinstance(_actor_side, Unset):
            actor_side = UNSET
        else:
            actor_side = check_invoice_activity_entry_actor_side(_actor_side)

        _data = d.pop("data", UNSET)
        data: InvoiceActivityEntryData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = InvoiceActivityEntryData.from_dict(_data)

        _comment = d.pop("comment", UNSET)
        comment: DocumentCommentView | Unset
        if isinstance(_comment, Unset):
            comment = UNSET
        else:
            comment = DocumentCommentView.from_dict(_comment)

        invoice_activity_entry = cls(
            id=id,
            at=at,
            kind=kind,
            actor_name=actor_name,
            actor_key=actor_key,
            actor_side=actor_side,
            data=data,
            comment=comment,
        )

        invoice_activity_entry.additional_properties = d
        return invoice_activity_entry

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
