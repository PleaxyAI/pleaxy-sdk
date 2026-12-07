from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.price_index_value_index import (
    PriceIndexValueIndex,
    check_price_index_value_index,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceIndexValue")


@_attrs_define
class PriceIndexValue:
    """
    Attributes:
        index (Union[Unset, PriceIndexValueIndex]):
        month (Union[Unset, str]):
        value (Union[Unset, float]):
        entered_at (Union[Unset, str]):
        entered_by (Union[Unset, str]):
    """

    index: Union[Unset, PriceIndexValueIndex] = UNSET
    month: Union[Unset, str] = UNSET
    value: Union[Unset, float] = UNSET
    entered_at: Union[Unset, str] = UNSET
    entered_by: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        index: Union[Unset, str] = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        month = self.month

        value = self.value

        entered_at = self.entered_at

        entered_by = self.entered_by

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if month is not UNSET:
            field_dict["month"] = month
        if value is not UNSET:
            field_dict["value"] = value
        if entered_at is not UNSET:
            field_dict["enteredAt"] = entered_at
        if entered_by is not UNSET:
            field_dict["enteredBy"] = entered_by

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _index = d.pop("index", UNSET)
        index: Union[Unset, PriceIndexValueIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_price_index_value_index(_index)

        month = d.pop("month", UNSET)

        value = d.pop("value", UNSET)

        entered_at = d.pop("enteredAt", UNSET)

        entered_by = d.pop("enteredBy", UNSET)

        price_index_value = cls(
            index=index,
            month=month,
            value=value,
            entered_at=entered_at,
            entered_by=entered_by,
        )

        price_index_value.additional_properties = d
        return price_index_value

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
