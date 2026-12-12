from typing import Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        type (Union[Unset, StatementDocumentRefType]):
        number (Union[Unset, str]):
        date (Union[Unset, str]):
        amount (Union[Unset, float]):
        open_ (Union[Unset, float]):
        currency (Union[Unset, str]):
        status (Union[Unset, str]):
        payment_date (Union[Unset, str]):
        payment_reference (Union[Unset, str]):
        invoice_ids (Union[Unset, List[str]]):
    """

    id: str
    type: Union[Unset, StatementDocumentRefType] = UNSET
    number: Union[Unset, str] = UNSET
    date: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    open_: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    status: Union[Unset, str] = UNSET
    payment_date: Union[Unset, str] = UNSET
    payment_reference: Union[Unset, str] = UNSET
    invoice_ids: Union[Unset, List[str]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        type: Union[Unset, str] = UNSET
        if not isinstance(self.type, Unset):
            type = self.type

        number = self.number

        date = self.date

        amount = self.amount

        open_ = self.open_

        currency = self.currency

        status = self.status

        payment_date = self.payment_date

        payment_reference = self.payment_reference

        invoice_ids: Union[Unset, List[str]] = UNSET
        if not isinstance(self.invoice_ids, Unset):
            invoice_ids = self.invoice_ids

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if type is not UNSET:
            field_dict["type"] = type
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        _type = d.pop("type", UNSET)
        type: Union[Unset, StatementDocumentRefType]
        if isinstance(_type, Unset):
            type = UNSET
        else:
            type = check_statement_document_ref_type(_type)

        number = d.pop("number", UNSET)

        date = d.pop("date", UNSET)

        amount = d.pop("amount", UNSET)

        open_ = d.pop("open", UNSET)

        currency = d.pop("currency", UNSET)

        status = d.pop("status", UNSET)

        payment_date = d.pop("paymentDate", UNSET)

        payment_reference = d.pop("paymentReference", UNSET)

        invoice_ids = cast(List[str], d.pop("invoiceIds", UNSET))

        statement_document_ref = cls(
            id=id,
            type=type,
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
