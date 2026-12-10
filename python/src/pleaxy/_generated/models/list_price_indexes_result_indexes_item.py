from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        index (Union[Unset, ListPriceIndexesResultIndexesItemIndex]):
        values (Union[Unset, List['PriceIndexValue']]):
        published (Union[Unset, PublishedPriceIndexView]):
    """

    index: Union[Unset, ListPriceIndexesResultIndexesItemIndex] = UNSET
    values: Union[Unset, List["PriceIndexValue"]] = UNSET
    published: Union[Unset, "PublishedPriceIndexView"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        index: Union[Unset, str] = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        values: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        published: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.published, Unset):
            published = self.published.to_dict()

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.price_index_value import PriceIndexValue
        from ..models.published_price_index_view import PublishedPriceIndexView

        d = src_dict.copy()
        _index = d.pop("index", UNSET)
        index: Union[Unset, ListPriceIndexesResultIndexesItemIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_list_price_indexes_result_indexes_item_index(_index)

        values = []
        _values = d.pop("values", UNSET)
        for values_item_data in _values or []:
            values_item = PriceIndexValue.from_dict(values_item_data)

            values.append(values_item)

        _published = d.pop("published", UNSET)
        published: Union[Unset, PublishedPriceIndexView]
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
