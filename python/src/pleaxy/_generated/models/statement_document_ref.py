from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.statement_document_ref_type import (
    StatementDocumentRefType,
    check_statement_document_ref_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementDocumentRef")


@_attrs_define
class StatementDocumentRef:
    """
    Attributes:
        id (str):
        type_ (StatementDocumentRefType | Unset):
        number (str | Unset):
        date (str | Unset):
        amount (float | Unset):
        open_ (float | Unset):
        currency (str | Unset):
        status (str | Unset):
        payment_date (str | Unset):
        payment_reference (str | Unset):
        invoice_ids (list[str] | Unset):
    """

    id: str
    type_: StatementDocumentRefType | Unset = UNSET
    number: str | Unset = UNSET
    date: str | Unset = UNSET
    amount: float | Unset = UNSET
    open_: float | Unset = UNSET
    currency: str | Unset = UNSET
    status: str | Unset = UNSET
    payment_date: str | Unset = UNSET
    payment_reference: str | Unset = UNSET
    invoice_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        number = self.number

        date = self.date

        amount = self.amount

        open_ = self.open_

        currency = self.currency

        status = self.status

        payment_date = self.payment_date

        payment_reference = self.payment_reference

        invoice_ids: list[str] | Unset = UNSET
        if not isinstance(self.invoice_ids, Unset):
            invoice_ids = self.invoice_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if number is not UNSET:
            field_dict["number"] = number
        if date is not UNSET:
            field_dict["date"] = date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if open_ is not UNSET:
            field_dict["open"] = open_
        if currency is not UNSET:
            field_dict["currency"] = currency
        if status is not UNSET:
            field_dict["status"] = status
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if payment_reference is not UNSET:
            field_dict["paymentReference"] = payment_reference
        if invoice_ids is not UNSET:
            field_dict["invoiceIds"] = invoice_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        _type_ = d.pop("type", UNSET)
        type_: StatementDocumentRefType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_statement_document_ref_type(_type_)

        number = d.pop("number", UNSET)

        date = d.pop("date", UNSET)

        amount = d.pop("amount", UNSET)

        open_ = d.pop("open", UNSET)

        currency = d.pop("currency", UNSET)

        status = d.pop("status", UNSET)

        payment_date = d.pop("paymentDate", UNSET)

        payment_reference = d.pop("paymentReference", UNSET)

        invoice_ids = cast(list[str], d.pop("invoiceIds", UNSET))

        statement_document_ref = cls(
            id=id,
            type_=type_,
            number=number,
            date=date,
            amount=amount,
            open_=open_,
            currency=currency,
            status=status,
            payment_date=payment_date,
            payment_reference=payment_reference,
            invoice_ids=invoice_ids,
        )

        statement_document_ref.additional_properties = d
        return statement_document_ref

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
