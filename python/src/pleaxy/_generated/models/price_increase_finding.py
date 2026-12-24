from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.price_increase_finding_index import (
    PriceIncreaseFindingIndex,
    check_price_increase_finding_index,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceIncreaseFinding")


@_attrs_define
class PriceIncreaseFinding:
    """
    Attributes:
        term_description (str | Unset):
        from_ (float | Unset):
        to (float | Unset):
        rise_percent (float | Unset):
        cap_percent (float | Unset):
        index (PriceIncreaseFindingIndex | Unset):
        index_change_percent (float | Unset):
        index_month (str | Unset):
        since_version (float | Unset):
    """

    term_description: str | Unset = UNSET
    from_: float | Unset = UNSET
    to: float | Unset = UNSET
    rise_percent: float | Unset = UNSET
    cap_percent: float | Unset = UNSET
    index: PriceIncreaseFindingIndex | Unset = UNSET
    index_change_percent: float | Unset = UNSET
    index_month: str | Unset = UNSET
    since_version: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        term_description = self.term_description

        from_ = self.from_

        to = self.to

        rise_percent = self.rise_percent

        cap_percent = self.cap_percent

        index: str | Unset = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        index_change_percent = self.index_change_percent

        index_month = self.index_month

        since_version = self.since_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if term_description is not UNSET:
            field_dict["termDescription"] = term_description
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rise_percent is not UNSET:
            field_dict["risePercent"] = rise_percent
        if cap_percent is not UNSET:
            field_dict["capPercent"] = cap_percent
        if index is not UNSET:
            field_dict["index"] = index
        if index_change_percent is not UNSET:
            field_dict["indexChangePercent"] = index_change_percent
        if index_month is not UNSET:
            field_dict["indexMonth"] = index_month
        if since_version is not UNSET:
            field_dict["sinceVersion"] = since_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        term_description = d.pop("termDescription", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        rise_percent = d.pop("risePercent", UNSET)

        cap_percent = d.pop("capPercent", UNSET)

        _index = d.pop("index", UNSET)
        index: PriceIncreaseFindingIndex | Unset
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_price_increase_finding_index(_index)

        index_change_percent = d.pop("indexChangePercent", UNSET)

        index_month = d.pop("indexMonth", UNSET)

        since_version = d.pop("sinceVersion", UNSET)

        price_increase_finding = cls(
            term_description=term_description,
            from_=from_,
            to=to,
            rise_percent=rise_percent,
            cap_percent=cap_percent,
            index=index,
            index_change_percent=index_change_percent,
            index_month=index_month,
            since_version=since_version,
        )

        price_increase_finding.additional_properties = d
        return price_increase_finding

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
