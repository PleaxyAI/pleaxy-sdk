from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_currency_amount_amount_breakdown import (
        InvoiceCurrencyAmountAmountBreakdown,
    )
    from ..models.invoice_currency_exchange_details import (
        InvoiceCurrencyExchangeDetails,
    )


T = TypeVar("T", bound="InvoiceCurrencyAmount")


@_attrs_define
class InvoiceCurrencyAmount:
    """
    Attributes:
        currency_code (str | Unset):
        total_amount (float | Unset):
        total_amount_before_tax (float | Unset):
        amount_breakdown (InvoiceCurrencyAmountAmountBreakdown | Unset):
        currency_exchange_details (InvoiceCurrencyExchangeDetails | Unset):
    """

    currency_code: str | Unset = UNSET
    total_amount: float | Unset = UNSET
    total_amount_before_tax: float | Unset = UNSET
    amount_breakdown: InvoiceCurrencyAmountAmountBreakdown | Unset = UNSET
    currency_exchange_details: InvoiceCurrencyExchangeDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency_code = self.currency_code

        total_amount = self.total_amount

        total_amount_before_tax = self.total_amount_before_tax

        amount_breakdown: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount_breakdown, Unset):
            amount_breakdown = self.amount_breakdown.to_dict()

        currency_exchange_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.currency_exchange_details, Unset):
            currency_exchange_details = self.currency_exchange_details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if total_amount_before_tax is not UNSET:
            field_dict["totalAmountBeforeTax"] = total_amount_before_tax
        if amount_breakdown is not UNSET:
            field_dict["amountBreakdown"] = amount_breakdown
        if currency_exchange_details is not UNSET:
            field_dict["currencyExchangeDetails"] = currency_exchange_details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_currency_amount_amount_breakdown import (
            InvoiceCurrencyAmountAmountBreakdown,
        )
        from ..models.invoice_currency_exchange_details import (
            InvoiceCurrencyExchangeDetails,
        )

        d = dict(src_dict)
        currency_code = d.pop("currencyCode", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        total_amount_before_tax = d.pop("totalAmountBeforeTax", UNSET)

        _amount_breakdown = d.pop("amountBreakdown", UNSET)
        amount_breakdown: InvoiceCurrencyAmountAmountBreakdown | Unset
        if isinstance(_amount_breakdown, Unset):
            amount_breakdown = UNSET
        else:
            amount_breakdown = InvoiceCurrencyAmountAmountBreakdown.from_dict(
                _amount_breakdown
            )

        _currency_exchange_details = d.pop("currencyExchangeDetails", UNSET)
        currency_exchange_details: InvoiceCurrencyExchangeDetails | Unset
        if isinstance(_currency_exchange_details, Unset):
            currency_exchange_details = UNSET
        else:
            currency_exchange_details = InvoiceCurrencyExchangeDetails.from_dict(
                _currency_exchange_details
            )

        invoice_currency_amount = cls(
            currency_code=currency_code,
            total_amount=total_amount,
            total_amount_before_tax=total_amount_before_tax,
            amount_breakdown=amount_breakdown,
            currency_exchange_details=currency_exchange_details,
        )

        invoice_currency_amount.additional_properties = d
        return invoice_currency_amount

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
