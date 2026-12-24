from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        index (ContractVersionPriceIncreaseUncheckedIndex | Unset):
        month (str | Unset):
    """

    index: ContractVersionPriceIncreaseUncheckedIndex | Unset = UNSET
    month: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index: str | Unset = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        month = self.month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if month is not UNSET:
            field_dict["month"] = month

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _index = d.pop("index", UNSET)
        index: ContractVersionPriceIncreaseUncheckedIndex | Unset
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
