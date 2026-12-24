from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiAttributionResponseUnmatchedValuesItem")


@_attrs_define
class AiAttributionResponseUnmatchedValuesItem:
    """
    Attributes:
        invoicer_id (str | Unset):
        key (str | Unset):
        value (str | Unset):
        currency (str | Unset):
        amount (float | Unset):
    """

    invoicer_id: str | Unset = UNSET
    key: str | Unset = UNSET
    value: str | Unset = UNSET
    currency: str | Unset = UNSET
    amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_id = self.invoicer_id

        key = self.key

        value = self.value

        currency = self.currency

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoicer_id is not UNSET:
            field_dict["invoicerId"] = invoicer_id
        if key is not UNSET:
            field_dict["key"] = key
        if value is not UNSET:
            field_dict["value"] = value
        if currency is not UNSET:
            field_dict["currency"] = currency
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoicer_id = d.pop("invoicerId", UNSET)

        key = d.pop("key", UNSET)

        value = d.pop("value", UNSET)

        currency = d.pop("currency", UNSET)

        amount = d.pop("amount", UNSET)

        ai_attribution_response_unmatched_values_item = cls(
            invoicer_id=invoicer_id,
            key=key,
            value=value,
            currency=currency,
            amount=amount,
        )

        ai_attribution_response_unmatched_values_item.additional_properties = d
        return ai_attribution_response_unmatched_values_item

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
