from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.remittance_instructions_account_type import (
    RemittanceInstructionsAccountType,
    check_remittance_instructions_account_type,
)
from ..models.remittance_instructions_method import (
    RemittanceInstructionsMethod,
    check_remittance_instructions_method,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RemittanceInstructions")


@_attrs_define
class RemittanceInstructions:
    """
    Attributes:
        method (RemittanceInstructionsMethod | Unset):
        payee_name (str | Unset):
        bank_name (str | Unset):
        iban (str | Unset):
        account_number (str | Unset):
        bic (str | Unset):
        routing_number (str | Unset):
        account_type (RemittanceInstructionsAccountType | Unset):
        mailing_address (str | Unset):
        payment_reference (str | Unset):
        notes (str | Unset):
    """

    method: RemittanceInstructionsMethod | Unset = UNSET
    payee_name: str | Unset = UNSET
    bank_name: str | Unset = UNSET
    iban: str | Unset = UNSET
    account_number: str | Unset = UNSET
    bic: str | Unset = UNSET
    routing_number: str | Unset = UNSET
    account_type: RemittanceInstructionsAccountType | Unset = UNSET
    mailing_address: str | Unset = UNSET
    payment_reference: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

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
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if payee_name is not UNSET:
            field_dict["payeeName"] = payee_name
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
        _method = d.pop("method", UNSET)
        method: RemittanceInstructionsMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_remittance_instructions_method(_method)

        payee_name = d.pop("payeeName", UNSET)

        bank_name = d.pop("bankName", UNSET)

        iban = d.pop("iban", UNSET)

        account_number = d.pop("accountNumber", UNSET)

        bic = d.pop("bic", UNSET)

        routing_number = d.pop("routingNumber", UNSET)

        _account_type = d.pop("accountType", UNSET)
        account_type: RemittanceInstructionsAccountType | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = check_remittance_instructions_account_type(_account_type)

        mailing_address = d.pop("mailingAddress", UNSET)

        payment_reference = d.pop("paymentReference", UNSET)

        notes = d.pop("notes", UNSET)

        remittance_instructions = cls(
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

        remittance_instructions.additional_properties = d
        return remittance_instructions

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
