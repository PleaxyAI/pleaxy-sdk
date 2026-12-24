from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.list_price_indexes_result_indexes_item_index import (
    ListPriceIndexesResultIndexesItemIndex,
    check_list_price_indexes_result_indexes_item_index,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_index_value import PriceIndexValue
    from ..models.published_price_index_view import PublishedPriceIndexView


T = TypeVar("T", bound="ListPriceIndexesResultIndexesItem")


@_attrs_define
class ListPriceIndexesResultIndexesItem:
    """
    Attributes:
        index (ListPriceIndexesResultIndexesItemIndex | Unset):
        values (list[PriceIndexValue] | Unset):
        published (PublishedPriceIndexView | Unset):
    """

    index: ListPriceIndexesResultIndexesItemIndex | Unset = UNSET
    values: list[PriceIndexValue] | Unset = UNSET
    published: PublishedPriceIndexView | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index: str | Unset = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        published: dict[str, Any] | Unset = UNSET
        if not isinstance(self.published, Unset):
            published = self.published.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if values is not UNSET:
            field_dict["values"] = values
        if published is not UNSET:
            field_dict["published"] = published

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.price_index_value import PriceIndexValue
        from ..models.published_price_index_view import PublishedPriceIndexView

        d = dict(src_dict)
        _index = d.pop("index", UNSET)
        index: ListPriceIndexesResultIndexesItemIndex | Unset
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_list_price_indexes_result_indexes_item_index(_index)

        _values = d.pop("values", UNSET)
        values: list[PriceIndexValue] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = PriceIndexValue.from_dict(values_item_data)

                values.append(values_item)

        _published = d.pop("published", UNSET)
        published: PublishedPriceIndexView | Unset
        if isinstance(_published, Unset):
            published = UNSET
        else:
            published = PublishedPriceIndexView.from_dict(_published)

        list_price_indexes_result_indexes_item = cls(
            index=index,
            values=values,
            published=published,
        )

        list_price_indexes_result_indexes_item.additional_properties = d
        return list_price_indexes_result_indexes_item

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
