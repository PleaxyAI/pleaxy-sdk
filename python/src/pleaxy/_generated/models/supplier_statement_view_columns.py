from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierStatementViewColumns")


@_attrs_define
class SupplierStatementViewColumns:
    """
    Attributes:
        number (str | Unset):
        date (str | Unset):
        amount (str | Unset):
        currency (str | Unset):
        due_date (str | Unset):
        credit (str | Unset):
        open_ (str | Unset):
        kind (str | Unset):
        debit (str | Unset):
        description (str | Unset):
        po_number (str | Unset):
    """

    number: str | Unset = UNSET
    date: str | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    due_date: str | Unset = UNSET
    credit: str | Unset = UNSET
    open_: str | Unset = UNSET
    kind: str | Unset = UNSET
    debit: str | Unset = UNSET
    description: str | Unset = UNSET
    po_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        date = self.date

        amount = self.amount

        currency = self.currency

        due_date = self.due_date

        credit = self.credit

        open_ = self.open_

        kind = self.kind

        debit = self.debit

        description = self.description

        po_number = self.po_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if number is not UNSET:
            field_dict["number"] = number
        if date is not UNSET:
            field_dict["date"] = date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if credit is not UNSET:
            field_dict["credit"] = credit
        if open_ is not UNSET:
            field_dict["open"] = open_
        if kind is not UNSET:
            field_dict["kind"] = kind
        if debit is not UNSET:
            field_dict["debit"] = debit
        if description is not UNSET:
            field_dict["description"] = description
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        number = d.pop("number", UNSET)

        date = d.pop("date", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        due_date = d.pop("dueDate", UNSET)

        credit = d.pop("credit", UNSET)

        open_ = d.pop("open", UNSET)

        kind = d.pop("kind", UNSET)

        debit = d.pop("debit", UNSET)

        description = d.pop("description", UNSET)

        po_number = d.pop("poNumber", UNSET)

        supplier_statement_view_columns = cls(
            number=number,
            date=date,
            amount=amount,
            currency=currency,
            due_date=due_date,
            credit=credit,
            open_=open_,
            kind=kind,
            debit=debit,
            description=description,
            po_number=po_number,
        )

        supplier_statement_view_columns.additional_properties = d
        return supplier_statement_view_columns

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
