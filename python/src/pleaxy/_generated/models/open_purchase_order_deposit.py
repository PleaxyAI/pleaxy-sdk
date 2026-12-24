from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenPurchaseOrderDeposit")


@_attrs_define
class OpenPurchaseOrderDeposit:
    """
    Attributes:
        invoice_id (str | Unset):
        external_invoice_number (str | Unset):
        currency (str | Unset):
        owed (float | Unset):
        available (float | Unset):
        paid_on (str | Unset):
        prepayment (bool | Unset):
        reference (str | Unset):
    """

    invoice_id: str | Unset = UNSET
    external_invoice_number: str | Unset = UNSET
    currency: str | Unset = UNSET
    owed: float | Unset = UNSET
    available: float | Unset = UNSET
    paid_on: str | Unset = UNSET
    prepayment: bool | Unset = UNSET
    reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        external_invoice_number = self.external_invoice_number

        currency = self.currency

        owed = self.owed

        available = self.available

        paid_on = self.paid_on

        prepayment = self.prepayment

        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if currency is not UNSET:
            field_dict["currency"] = currency
        if owed is not UNSET:
            field_dict["owed"] = owed
        if available is not UNSET:
            field_dict["available"] = available
        if paid_on is not UNSET:
            field_dict["paidOn"] = paid_on
        if prepayment is not UNSET:
            field_dict["prepayment"] = prepayment
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        currency = d.pop("currency", UNSET)

        owed = d.pop("owed", UNSET)

        available = d.pop("available", UNSET)

        paid_on = d.pop("paidOn", UNSET)

        prepayment = d.pop("prepayment", UNSET)

        reference = d.pop("reference", UNSET)

        open_purchase_order_deposit = cls(
            invoice_id=invoice_id,
            external_invoice_number=external_invoice_number,
            currency=currency,
            owed=owed,
            available=available,
            paid_on=paid_on,
            prepayment=prepayment,
            reference=reference,
        )

        open_purchase_order_deposit.additional_properties = d
        return open_purchase_order_deposit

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
