from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CurrencyExchangeDetailsInput")


@_attrs_define
class CurrencyExchangeDetailsInput:
    """
    Attributes:
        rate (float): 1 source = rate target, as printed on the invoice. Greater than 0.
        source_currency_code (str | Unset): The invoice's currency. Filled in when omitted.
        target_currency_code (str | Unset): This object's currencyCode. Filled in when omitted.
        rate_date (str | Unset): YYYY-MM-DD the rate applies to. Not in the future, and at most one day after the
            invoice date.
        rate_source (str | Unset): Where the rate comes from, as the invoice says, e.g. "Banco Nación" or "AWS". Up to
            80 characters.
    """

    rate: float
    source_currency_code: str | Unset = UNSET
    target_currency_code: str | Unset = UNSET
    rate_date: str | Unset = UNSET
    rate_source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rate = self.rate

        source_currency_code = self.source_currency_code

        target_currency_code = self.target_currency_code

        rate_date = self.rate_date

        rate_source = self.rate_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rate": rate,
            }
        )
        if source_currency_code is not UNSET:
            field_dict["sourceCurrencyCode"] = source_currency_code
        if target_currency_code is not UNSET:
            field_dict["targetCurrencyCode"] = target_currency_code
        if rate_date is not UNSET:
            field_dict["rateDate"] = rate_date
        if rate_source is not UNSET:
            field_dict["rateSource"] = rate_source

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rate = d.pop("rate")

        source_currency_code = d.pop("sourceCurrencyCode", UNSET)

        target_currency_code = d.pop("targetCurrencyCode", UNSET)

        rate_date = d.pop("rateDate", UNSET)

        rate_source = d.pop("rateSource", UNSET)

        currency_exchange_details_input = cls(
            rate=rate,
            source_currency_code=source_currency_code,
            target_currency_code=target_currency_code,
            rate_date=rate_date,
            rate_source=rate_source,
        )

        currency_exchange_details_input.additional_properties = d
        return currency_exchange_details_input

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
