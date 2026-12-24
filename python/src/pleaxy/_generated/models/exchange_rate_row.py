from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExchangeRateRow")


@_attrs_define
class ExchangeRateRow:
    """
    Attributes:
        currency (str | Unset):
        provider_rate (float | Unset):
        provider_as_of (str | Unset):
    """

    currency: str | Unset = UNSET
    provider_rate: float | Unset = UNSET
    provider_as_of: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        provider_rate = self.provider_rate

        provider_as_of = self.provider_as_of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if provider_rate is not UNSET:
            field_dict["providerRate"] = provider_rate
        if provider_as_of is not UNSET:
            field_dict["providerAsOf"] = provider_as_of

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        provider_rate = d.pop("providerRate", UNSET)

        provider_as_of = d.pop("providerAsOf", UNSET)

        exchange_rate_row = cls(
            currency=currency,
            provider_rate=provider_rate,
            provider_as_of=provider_as_of,
        )

        exchange_rate_row.additional_properties = d
        return exchange_rate_row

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
