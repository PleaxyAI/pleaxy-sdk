from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_payment_record_bank_file_format import (
    InvoicePaymentRecordBankFileFormat,
    check_invoice_payment_record_bank_file_format,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_payment_record_bank_file_credits_item import (
        InvoicePaymentRecordBankFileCreditsItem,
    )


T = TypeVar("T", bound="InvoicePaymentRecordBankFile")


@_attrs_define
class InvoicePaymentRecordBankFile:
    """
    Attributes:
        format_ (InvoicePaymentRecordBankFileFormat | Unset):
        at (str | Unset):
        by (str | Unset):
        by_name (str | Unset):
        credits_ (list[InvoicePaymentRecordBankFileCreditsItem] | Unset):
    """

    format_: InvoicePaymentRecordBankFileFormat | Unset = UNSET
    at: str | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    credits_: list[InvoicePaymentRecordBankFileCreditsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_

        at = self.at

        by = self.by

        by_name = self.by_name

        credits_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = []
            for credits_item_data in self.credits_:
                credits_item = credits_item_data.to_dict()
                credits_.append(credits_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if format_ is not UNSET:
            field_dict["format"] = format_
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if credits_ is not UNSET:
            field_dict["credits"] = credits_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_payment_record_bank_file_credits_item import (
            InvoicePaymentRecordBankFileCreditsItem,
        )

        d = dict(src_dict)
        _format_ = d.pop("format", UNSET)
        format_: InvoicePaymentRecordBankFileFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = check_invoice_payment_record_bank_file_format(_format_)

        at = d.pop("at", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        _credits_ = d.pop("credits", UNSET)
        credits_: list[InvoicePaymentRecordBankFileCreditsItem] | Unset = UNSET
        if _credits_ is not UNSET:
            credits_ = []
            for credits_item_data in _credits_:
                credits_item = InvoicePaymentRecordBankFileCreditsItem.from_dict(
                    credits_item_data
                )

                credits_.append(credits_item)

        invoice_payment_record_bank_file = cls(
            format_=format_,
            at=at,
            by=by,
            by_name=by_name,
            credits_=credits_,
        )

        invoice_payment_record_bank_file.additional_properties = d
        return invoice_payment_record_bank_file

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
