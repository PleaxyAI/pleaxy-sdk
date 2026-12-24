from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceAccessRegrant")


@_attrs_define
class InvoiceAccessRegrant:
    """
    Attributes:
        at (str | Unset):
        by_key (str | Unset):
        by_name (str | Unset):
        by_sso (bool | Unset):
    """

    at: str | Unset = UNSET
    by_key: str | Unset = UNSET
    by_name: str | Unset = UNSET
    by_sso: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        by_key = self.by_key

        by_name = self.by_name

        by_sso = self.by_sso

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if by_key is not UNSET:
            field_dict["byKey"] = by_key
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if by_sso is not UNSET:
            field_dict["bySso"] = by_sso

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = d.pop("at", UNSET)

        by_key = d.pop("byKey", UNSET)

        by_name = d.pop("byName", UNSET)

        by_sso = d.pop("bySso", UNSET)

        invoice_access_regrant = cls(
            at=at,
            by_key=by_key,
            by_name=by_name,
            by_sso=by_sso,
        )

        invoice_access_regrant.additional_properties = d
        return invoice_access_regrant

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
