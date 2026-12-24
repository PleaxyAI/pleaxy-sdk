from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        index (PriceIndexValueIndex | Unset):
        month (str | Unset):
        value (float | Unset):
        entered_at (str | Unset):
        entered_by (str | Unset):
    """

    index: PriceIndexValueIndex | Unset = UNSET
    month: str | Unset = UNSET
    value: float | Unset = UNSET
    entered_at: str | Unset = UNSET
    entered_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index: str | Unset = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        month = self.month

        value = self.value

        entered_at = self.entered_at

        entered_by = self.entered_by

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _index = d.pop("index", UNSET)
        index: PriceIndexValueIndex | Unset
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
