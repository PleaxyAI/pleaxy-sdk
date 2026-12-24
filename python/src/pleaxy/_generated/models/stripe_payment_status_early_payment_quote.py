from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stripe_payment_status_early_payment_quote_currency import (
    StripePaymentStatusEarlyPaymentQuoteCurrency,
    check_stripe_payment_status_early_payment_quote_currency,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StripePaymentStatusEarlyPaymentQuote")


@_attrs_define
class StripePaymentStatusEarlyPaymentQuote:
    """
    Attributes:
        amount (float | Unset):
        fee (float | Unset):
        total (float | Unset):
        currency (StripePaymentStatusEarlyPaymentQuoteCurrency | Unset):
    """

    amount: float | Unset = UNSET
    fee: float | Unset = UNSET
    total: float | Unset = UNSET
    currency: StripePaymentStatusEarlyPaymentQuoteCurrency | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        fee = self.fee

        total = self.total

        currency: str | Unset = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if fee is not UNSET:
            field_dict["fee"] = fee
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        fee = d.pop("fee", UNSET)

        total = d.pop("total", UNSET)

        _currency = d.pop("currency", UNSET)
        currency: StripePaymentStatusEarlyPaymentQuoteCurrency | Unset
        if isinstance(_currency, Unset):
            currency = UNSET
        else:
            currency = check_stripe_payment_status_early_payment_quote_currency(
                _currency
            )

        stripe_payment_status_early_payment_quote = cls(
            amount=amount,
            fee=fee,
            total=total,
            currency=currency,
        )

        stripe_payment_status_early_payment_quote.additional_properties = d
        return stripe_payment_status_early_payment_quote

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
