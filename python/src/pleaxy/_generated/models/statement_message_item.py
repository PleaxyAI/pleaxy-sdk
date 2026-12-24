from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.statement_message_item_kind import (
    StatementMessageItemKind,
    check_statement_message_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementMessageItem")


@_attrs_define
class StatementMessageItem:
    """
    Attributes:
        number (str | Unset):
        kind (StatementMessageItemKind | Unset):
        date (str | Unset):
        amount (float | Unset):
        reference (str | Unset):
    """

    number: str | Unset = UNSET
    kind: StatementMessageItemKind | Unset = UNSET
    date: str | Unset = UNSET
    amount: float | Unset = UNSET
    reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        date = self.date

        amount = self.amount

        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if number is not UNSET:
            field_dict["number"] = number
        if kind is not UNSET:
            field_dict["kind"] = kind
        if date is not UNSET:
            field_dict["date"] = date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        number = d.pop("number", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: StatementMessageItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_statement_message_item_kind(_kind)

        date = d.pop("date", UNSET)

        amount = d.pop("amount", UNSET)

        reference = d.pop("reference", UNSET)

        statement_message_item = cls(
            number=number,
            kind=kind,
            date=date,
            amount=amount,
            reference=reference,
        )

        statement_message_item.additional_properties = d
        return statement_message_item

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
