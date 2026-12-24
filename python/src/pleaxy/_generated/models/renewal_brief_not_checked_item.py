from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.renewal_brief_not_checked_item_kind import (
    RenewalBriefNotCheckedItemKind,
    check_renewal_brief_not_checked_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefNotCheckedItem")


@_attrs_define
class RenewalBriefNotCheckedItem:
    """
    Attributes:
        kind (RenewalBriefNotCheckedItemKind | Unset):
        summary (str | Unset):
    """

    kind: RenewalBriefNotCheckedItemKind | Unset = UNSET
    summary: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: RenewalBriefNotCheckedItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_renewal_brief_not_checked_item_kind(_kind)

        summary = d.pop("summary", UNSET)

        renewal_brief_not_checked_item = cls(
            kind=kind,
            summary=summary,
        )

        renewal_brief_not_checked_item.additional_properties = d
        return renewal_brief_not_checked_item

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
