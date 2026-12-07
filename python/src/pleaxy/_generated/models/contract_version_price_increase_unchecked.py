from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_version_price_increase_unchecked_index import (
    ContractVersionPriceIncreaseUncheckedIndex,
    check_contract_version_price_increase_unchecked_index,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractVersionPriceIncreaseUnchecked")


@_attrs_define
class ContractVersionPriceIncreaseUnchecked:
    """
    Attributes:
        index (Union[Unset, ContractVersionPriceIncreaseUncheckedIndex]):
        month (Union[Unset, str]):
    """

    index: Union[Unset, ContractVersionPriceIncreaseUncheckedIndex] = UNSET
    month: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        index: Union[Unset, str] = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        month = self.month

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if month is not UNSET:
            field_dict["month"] = month

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _index = d.pop("index", UNSET)
        index: Union[Unset, ContractVersionPriceIncreaseUncheckedIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_contract_version_price_increase_unchecked_index(_index)

        month = d.pop("month", UNSET)

        contract_version_price_increase_unchecked = cls(
            index=index,
            month=month,
        )

        contract_version_price_increase_unchecked.additional_properties = d
        return contract_version_price_increase_unchecked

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
