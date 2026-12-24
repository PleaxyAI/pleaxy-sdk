from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_breakdown_group import InvoiceBreakdownGroup


T = TypeVar("T", bound="InvoiceBaseCurrencyAmountAmountBreakdown")


@_attrs_define
class InvoiceBaseCurrencyAmountAmountBreakdown:
    """
    Attributes:
        sub_total_amount (float | Unset):
        discounts (InvoiceBreakdownGroup | Unset):
        fees (InvoiceBreakdownGroup | Unset):
        taxes (InvoiceBreakdownGroup | Unset):
    """

    sub_total_amount: float | Unset = UNSET
    discounts: InvoiceBreakdownGroup | Unset = UNSET
    fees: InvoiceBreakdownGroup | Unset = UNSET
    taxes: InvoiceBreakdownGroup | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_total_amount = self.sub_total_amount

        discounts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = self.discounts.to_dict()

        fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = self.fees.to_dict()

        taxes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.taxes, Unset):
            taxes = self.taxes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sub_total_amount is not UNSET:
            field_dict["subTotalAmount"] = sub_total_amount
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if fees is not UNSET:
            field_dict["fees"] = fees
        if taxes is not UNSET:
            field_dict["taxes"] = taxes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_breakdown_group import InvoiceBreakdownGroup

        d = dict(src_dict)
        sub_total_amount = d.pop("subTotalAmount", UNSET)

        _discounts = d.pop("discounts", UNSET)
        discounts: InvoiceBreakdownGroup | Unset
        if isinstance(_discounts, Unset):
            discounts = UNSET
        else:
            discounts = InvoiceBreakdownGroup.from_dict(_discounts)

        _fees = d.pop("fees", UNSET)
        fees: InvoiceBreakdownGroup | Unset
        if isinstance(_fees, Unset):
            fees = UNSET
        else:
            fees = InvoiceBreakdownGroup.from_dict(_fees)

        _taxes = d.pop("taxes", UNSET)
        taxes: InvoiceBreakdownGroup | Unset
        if isinstance(_taxes, Unset):
            taxes = UNSET
        else:
            taxes = InvoiceBreakdownGroup.from_dict(_taxes)

        invoice_base_currency_amount_amount_breakdown = cls(
            sub_total_amount=sub_total_amount,
            discounts=discounts,
            fees=fees,
            taxes=taxes,
        )

        invoice_base_currency_amount_amount_breakdown.additional_properties = d
        return invoice_base_currency_amount_amount_breakdown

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
