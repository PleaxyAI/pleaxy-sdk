from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.statement_message_email_status import (
    StatementMessageEmailStatus,
    check_statement_message_email_status,
)
from ..models.statement_message_kind import (
    StatementMessageKind,
    check_statement_message_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_message_item import StatementMessageItem


T = TypeVar("T", bound="StatementMessage")


@_attrs_define
class StatementMessage:
    """
    Attributes:
        id (str):
        kind (StatementMessageKind | Unset):
        at (str | Unset):
        by (str | Unset):
        by_name (str | Unset):
        count (float | Unset):
        items (list[StatementMessageItem] | Unset):
        notified (bool | Unset):
        email (str | Unset):
        email_status (StatementMessageEmailStatus | Unset):
    """

    id: str
    kind: StatementMessageKind | Unset = UNSET
    at: str | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    count: float | Unset = UNSET
    items: list[StatementMessageItem] | Unset = UNSET
    notified: bool | Unset = UNSET
    email: str | Unset = UNSET
    email_status: StatementMessageEmailStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        at = self.at

        by = self.by

        by_name = self.by_name

        count = self.count

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        notified = self.notified

        email = self.email

        email_status: str | Unset = UNSET
        if not isinstance(self.email_status, Unset):
            email_status = self.email_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if count is not UNSET:
            field_dict["count"] = count
        if items is not UNSET:
            field_dict["items"] = items
        if notified is not UNSET:
            field_dict["notified"] = notified
        if email is not UNSET:
            field_dict["email"] = email
        if email_status is not UNSET:
            field_dict["emailStatus"] = email_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.statement_message_item import StatementMessageItem

        d = dict(src_dict)
        id = d.pop("id")

        _kind = d.pop("kind", UNSET)
        kind: StatementMessageKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_statement_message_kind(_kind)

        at = d.pop("at", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        count = d.pop("count", UNSET)

        _items = d.pop("items", UNSET)
        items: list[StatementMessageItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = StatementMessageItem.from_dict(items_item_data)

                items.append(items_item)

        notified = d.pop("notified", UNSET)

        email = d.pop("email", UNSET)

        _email_status = d.pop("emailStatus", UNSET)
        email_status: StatementMessageEmailStatus | Unset
        if isinstance(_email_status, Unset):
            email_status = UNSET
        else:
            email_status = check_statement_message_email_status(_email_status)

        statement_message = cls(
            id=id,
            kind=kind,
            at=at,
            by=by,
            by_name=by_name,
            count=count,
            items=items,
            notified=notified,
            email=email,
            email_status=email_status,
        )

        statement_message.additional_properties = d
        return statement_message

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
