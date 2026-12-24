from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_price_indexes_result_indexes_item import (
        ListPriceIndexesResultIndexesItem,
    )


T = TypeVar("T", bound="ListPriceIndexesResult")


@_attrs_define
class ListPriceIndexesResult:
    """
    Attributes:
        indexes (list[ListPriceIndexesResultIndexesItem] | Unset):
    """

    indexes: list[ListPriceIndexesResultIndexesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        indexes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.indexes, Unset):
            indexes = []
            for indexes_item_data in self.indexes:
                indexes_item = indexes_item_data.to_dict()
                indexes.append(indexes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if indexes is not UNSET:
            field_dict["indexes"] = indexes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_price_indexes_result_indexes_item import (
            ListPriceIndexesResultIndexesItem,
        )

        d = dict(src_dict)
        _indexes = d.pop("indexes", UNSET)
        indexes: list[ListPriceIndexesResultIndexesItem] | Unset = UNSET
        if _indexes is not UNSET:
            indexes = []
            for indexes_item_data in _indexes:
                indexes_item = ListPriceIndexesResultIndexesItem.from_dict(
                    indexes_item_data
                )

                indexes.append(indexes_item)

        list_price_indexes_result = cls(
            indexes=indexes,
        )

        list_price_indexes_result.additional_properties = d
        return list_price_indexes_result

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
