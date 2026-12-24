from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.remittance_view_payment_method import (
    RemittanceViewPaymentMethod,
    check_remittance_view_payment_method,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
    from ..models.remittance_view_payment_early_payment_discount import (
        RemittanceViewPaymentEarlyPaymentDiscount,
    )
    from ..models.remittance_view_payment_net_paid import RemittanceViewPaymentNetPaid
    from ..models.remittance_view_payment_paid_in_other_currency import (
        RemittanceViewPaymentPaidInOtherCurrency,
    )


T = TypeVar("T", bound="RemittanceViewPayment")


@_attrs_define
class RemittanceViewPayment:
    """
    Attributes:
        method (RemittanceViewPaymentMethod | Unset):
        payment_date (str | Unset):
        reference (str | Unset):
        recorded_at (str | Unset):
        advice_version (float | Unset):
        withheld (list[InvoiceBreakdownEntry] | Unset):
        early_payment_discount (RemittanceViewPaymentEarlyPaymentDiscount | Unset):
        net_paid (RemittanceViewPaymentNetPaid | Unset):
        paid_in_other_currency (RemittanceViewPaymentPaidInOtherCurrency | Unset):
    """

    method: RemittanceViewPaymentMethod | Unset = UNSET
    payment_date: str | Unset = UNSET
    reference: str | Unset = UNSET
    recorded_at: str | Unset = UNSET
    advice_version: float | Unset = UNSET
    withheld: list[InvoiceBreakdownEntry] | Unset = UNSET
    early_payment_discount: RemittanceViewPaymentEarlyPaymentDiscount | Unset = UNSET
    net_paid: RemittanceViewPaymentNetPaid | Unset = UNSET
    paid_in_other_currency: RemittanceViewPaymentPaidInOtherCurrency | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

        payment_date = self.payment_date

        reference = self.reference

        recorded_at = self.recorded_at

        advice_version = self.advice_version

        withheld: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withheld, Unset):
            withheld = []
            for withheld_item_data in self.withheld:
                withheld_item = withheld_item_data.to_dict()
                withheld.append(withheld_item)

        early_payment_discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment_discount, Unset):
            early_payment_discount = self.early_payment_discount.to_dict()

        net_paid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net_paid, Unset):
            net_paid = self.net_paid.to_dict()

        paid_in_other_currency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paid_in_other_currency, Unset):
            paid_in_other_currency = self.paid_in_other_currency.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if reference is not UNSET:
            field_dict["reference"] = reference
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at
        if advice_version is not UNSET:
            field_dict["adviceVersion"] = advice_version
        if withheld is not UNSET:
            field_dict["withheld"] = withheld
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount
        if net_paid is not UNSET:
            field_dict["netPaid"] = net_paid
        if paid_in_other_currency is not UNSET:
            field_dict["paidInOtherCurrency"] = paid_in_other_currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
        from ..models.remittance_view_payment_early_payment_discount import (
            RemittanceViewPaymentEarlyPaymentDiscount,
        )
        from ..models.remittance_view_payment_net_paid import (
            RemittanceViewPaymentNetPaid,
        )
        from ..models.remittance_view_payment_paid_in_other_currency import (
            RemittanceViewPaymentPaidInOtherCurrency,
        )

        d = dict(src_dict)
        _method = d.pop("method", UNSET)
        method: RemittanceViewPaymentMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_remittance_view_payment_method(_method)

        payment_date = d.pop("paymentDate", UNSET)

        reference = d.pop("reference", UNSET)

        recorded_at = d.pop("recordedAt", UNSET)

        advice_version = d.pop("adviceVersion", UNSET)

        _withheld = d.pop("withheld", UNSET)
        withheld: list[InvoiceBreakdownEntry] | Unset = UNSET
        if _withheld is not UNSET:
            withheld = []
            for withheld_item_data in _withheld:
                withheld_item = InvoiceBreakdownEntry.from_dict(withheld_item_data)

                withheld.append(withheld_item)

        _early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)
        early_payment_discount: RemittanceViewPaymentEarlyPaymentDiscount | Unset
        if isinstance(_early_payment_discount, Unset):
            early_payment_discount = UNSET
        else:
            early_payment_discount = (
                RemittanceViewPaymentEarlyPaymentDiscount.from_dict(
                    _early_payment_discount
                )
            )

        _net_paid = d.pop("netPaid", UNSET)
        net_paid: RemittanceViewPaymentNetPaid | Unset
        if isinstance(_net_paid, Unset):
            net_paid = UNSET
        else:
            net_paid = RemittanceViewPaymentNetPaid.from_dict(_net_paid)

        _paid_in_other_currency = d.pop("paidInOtherCurrency", UNSET)
        paid_in_other_currency: RemittanceViewPaymentPaidInOtherCurrency | Unset
        if isinstance(_paid_in_other_currency, Unset):
            paid_in_other_currency = UNSET
        else:
            paid_in_other_currency = RemittanceViewPaymentPaidInOtherCurrency.from_dict(
                _paid_in_other_currency
            )

        remittance_view_payment = cls(
            method=method,
            payment_date=payment_date,
            reference=reference,
            recorded_at=recorded_at,
            advice_version=advice_version,
            withheld=withheld,
            early_payment_discount=early_payment_discount,
            net_paid=net_paid,
            paid_in_other_currency=paid_in_other_currency,
        )

        remittance_view_payment.additional_properties = d
        return remittance_view_payment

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
