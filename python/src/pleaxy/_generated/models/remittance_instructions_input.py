from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.remittance_instructions_input_account_type import (
    RemittanceInstructionsInputAccountType,
    check_remittance_instructions_input_account_type,
)
from ..models.remittance_instructions_input_method import (
    RemittanceInstructionsInputMethod,
    check_remittance_instructions_input_method,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RemittanceInstructionsInput")


@_attrs_define
class RemittanceInstructionsInput:
    """
    Attributes:
        method (RemittanceInstructionsInputMethod): bank_transfer needs iban or accountNumber. wire needs iban or
            accountNumber, plus bic or routingNumber. ach needs accountNumber and a 9-digit ABA routingNumber. check needs
            mailingAddress. other needs notes.
        payee_name (str): The account holder, or the payee on a check. 1–140 characters.
        bank_name (str | Unset): At most 140 characters
        iban (str | Unset): Spaces allowed; stored uppercase without them. Must pass the IBAN check digits.
        account_number (str | Unset): Letters, digits, spaces and '-', at most 34 characters
        bic (str | Unset): SWIFT/BIC, 8 or 11 characters
        routing_number (str | Unset): ABA routing number, sort code, BSB or similar: digits, spaces and '-', at most 20
            characters
        account_type (RemittanceInstructionsInputAccountType | Unset): ach only: the receiving account's kind. Left out,
            a checking account. Ignored for other methods.
        mailing_address (str | Unset): Where to mail a check. At most 300 characters.
        payment_reference (str | Unset): What the buyer should quote with the payment. At most 140 characters.
        notes (str | Unset): Anything else the buyer needs to pay. At most 500 characters.
    """

    method: RemittanceInstructionsInputMethod
    payee_name: str
    bank_name: str | Unset = UNSET
    iban: str | Unset = UNSET
    account_number: str | Unset = UNSET
    bic: str | Unset = UNSET
    routing_number: str | Unset = UNSET
    account_type: RemittanceInstructionsInputAccountType | Unset = UNSET
    mailing_address: str | Unset = UNSET
    payment_reference: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        payee_name = self.payee_name

        bank_name = self.bank_name

        iban = self.iban

        account_number = self.account_number

        bic = self.bic

        routing_number = self.routing_number

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type

        mailing_address = self.mailing_address

        payment_reference = self.payment_reference

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "payeeName": payee_name,
            }
        )
        if bank_name is not UNSET:
            field_dict["bankName"] = bank_name
        if iban is not UNSET:
            field_dict["iban"] = iban
        if account_number is not UNSET:
            field_dict["accountNumber"] = account_number
        if bic is not UNSET:
            field_dict["bic"] = bic
        if routing_number is not UNSET:
            field_dict["routingNumber"] = routing_number
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if mailing_address is not UNSET:
            field_dict["mailingAddress"] = mailing_address
        if payment_reference is not UNSET:
            field_dict["paymentReference"] = payment_reference
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        method = check_remittance_instructions_input_method(d.pop("method"))

        payee_name = d.pop("payeeName")

        bank_name = d.pop("bankName", UNSET)

        iban = d.pop("iban", UNSET)

        account_number = d.pop("accountNumber", UNSET)

        bic = d.pop("bic", UNSET)

        routing_number = d.pop("routingNumber", UNSET)

        _account_type = d.pop("accountType", UNSET)
        account_type: RemittanceInstructionsInputAccountType | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = check_remittance_instructions_input_account_type(
                _account_type
            )

        mailing_address = d.pop("mailingAddress", UNSET)

        payment_reference = d.pop("paymentReference", UNSET)

        notes = d.pop("notes", UNSET)

        remittance_instructions_input = cls(
            method=method,
            payee_name=payee_name,
            bank_name=bank_name,
            iban=iban,
            account_number=account_number,
            bic=bic,
            routing_number=routing_number,
            account_type=account_type,
            mailing_address=mailing_address,
            payment_reference=payment_reference,
            notes=notes,
        )

        remittance_instructions_input.additional_properties = d
        return remittance_instructions_input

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
