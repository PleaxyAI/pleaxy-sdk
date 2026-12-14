from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoicePaymentRecordBankFileCreditsItem")


@_attrs_define
class InvoicePaymentRecordBankFileCreditsItem:
    """
    Attributes:
        credit_note_id (Union[Unset, str]):
        number (Union[Unset, str]):
        amount (Union[Unset, float]):
    """

    credit_note_id: Union[Unset, str] = UNSET
    number: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        credit_note_id = self.credit_note_id

        number = self.number

        amount = self.amount

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if number is not UNSET:
            field_dict["number"] = number
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        credit_note_id = d.pop("creditNoteId", UNSET)

        number = d.pop("number", UNSET)

        amount = d.pop("amount", UNSET)

        invoice_payment_record_bank_file_credits_item = cls(
            credit_note_id=credit_note_id,
            number=number,
            amount=amount,
        )

        invoice_payment_record_bank_file_credits_item.additional_properties = d
        return invoice_payment_record_bank_file_credits_item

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
