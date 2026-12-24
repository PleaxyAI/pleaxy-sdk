from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_price_index_view_values_item import (
        PublishedPriceIndexViewValuesItem,
    )


T = TypeVar("T", bound="PublishedPriceIndexView")


@_attrs_define
class PublishedPriceIndexView:
    """
    Attributes:
        source (str | Unset):
        fetched_at (str | Unset):
        values (list[PublishedPriceIndexViewValuesItem] | Unset):
    """

    source: str | Unset = UNSET
    fetched_at: str | Unset = UNSET
    values: list[PublishedPriceIndexViewValuesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        fetched_at = self.fetched_at

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if fetched_at is not UNSET:
            field_dict["fetchedAt"] = fetched_at
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.published_price_index_view_values_item import (
            PublishedPriceIndexViewValuesItem,
        )

        d = dict(src_dict)
        source = d.pop("source", UNSET)

        fetched_at = d.pop("fetchedAt", UNSET)

        _values = d.pop("values", UNSET)
        values: list[PublishedPriceIndexViewValuesItem] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = PublishedPriceIndexViewValuesItem.from_dict(
                    values_item_data
                )

                values.append(values_item)

        published_price_index_view = cls(
            source=source,
            fetched_at=fetched_at,
            values=values,
        )

        published_price_index_view.additional_properties = d
        return published_price_index_view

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
