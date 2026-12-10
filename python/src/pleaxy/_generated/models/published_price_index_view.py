from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        source (Union[Unset, str]):
        fetched_at (Union[Unset, str]):
        values (Union[Unset, List['PublishedPriceIndexViewValuesItem']]):
    """

    source: Union[Unset, str] = UNSET
    fetched_at: Union[Unset, str] = UNSET
    values: Union[Unset, List["PublishedPriceIndexViewValuesItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        source = self.source

        fetched_at = self.fetched_at

        values: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.published_price_index_view_values_item import (
            PublishedPriceIndexViewValuesItem,
        )

        d = src_dict.copy()
        source = d.pop("source", UNSET)

        fetched_at = d.pop("fetchedAt", UNSET)

        values = []
        _values = d.pop("values", UNSET)
        for values_item_data in _values or []:
            values_item = PublishedPriceIndexViewValuesItem.from_dict(values_item_data)

            values.append(values_item)

        published_price_index_view = cls(
            source=source,
            fetched_at=fetched_at,
            values=values,
        )

        published_price_index_view.additional_properties = d
        return published_price_index_view

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
