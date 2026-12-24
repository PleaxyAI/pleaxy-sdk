from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_bank_account_history_entry_check import (
    SupplierBankAccountHistoryEntryCheck,
    check_supplier_bank_account_history_entry_check,
)
from ..models.supplier_bank_account_history_entry_event import (
    SupplierBankAccountHistoryEntryEvent,
    check_supplier_bank_account_history_entry_event,
)
from ..models.supplier_bank_account_history_entry_verification import (
    SupplierBankAccountHistoryEntryVerification,
    check_supplier_bank_account_history_entry_verification,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierBankAccountHistoryEntry")


@_attrs_define
class SupplierBankAccountHistoryEntry:
    """
    Attributes:
        at (str | Unset):
        event (SupplierBankAccountHistoryEntryEvent | Unset):
        masked (str | Unset):
        invoice_id (str | Unset):
        by (str | Unset):
        verification (SupplierBankAccountHistoryEntryVerification | Unset):
        check (SupplierBankAccountHistoryEntryCheck | Unset):
    """

    at: str | Unset = UNSET
    event: SupplierBankAccountHistoryEntryEvent | Unset = UNSET
    masked: str | Unset = UNSET
    invoice_id: str | Unset = UNSET
    by: str | Unset = UNSET
    verification: SupplierBankAccountHistoryEntryVerification | Unset = UNSET
    check: SupplierBankAccountHistoryEntryCheck | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        event: str | Unset = UNSET
        if not isinstance(self.event, Unset):
            event = self.event

        masked = self.masked

        invoice_id = self.invoice_id

        by = self.by

        verification: str | Unset = UNSET
        if not isinstance(self.verification, Unset):
            verification = self.verification

        check: str | Unset = UNSET
        if not isinstance(self.check, Unset):
            check = self.check

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if event is not UNSET:
            field_dict["event"] = event
        if masked is not UNSET:
            field_dict["masked"] = masked
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if by is not UNSET:
            field_dict["by"] = by
        if verification is not UNSET:
            field_dict["verification"] = verification
        if check is not UNSET:
            field_dict["check"] = check

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _event = d.pop("event", UNSET)
        event: SupplierBankAccountHistoryEntryEvent | Unset
        if isinstance(_event, Unset):
            event = UNSET
        else:
            event = check_supplier_bank_account_history_entry_event(_event)

        masked = d.pop("masked", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        by = d.pop("by", UNSET)

        _verification = d.pop("verification", UNSET)
        verification: SupplierBankAccountHistoryEntryVerification | Unset
        if isinstance(_verification, Unset):
            verification = UNSET
        else:
            verification = check_supplier_bank_account_history_entry_verification(
                _verification
            )

        _check = d.pop("check", UNSET)
        check: SupplierBankAccountHistoryEntryCheck | Unset
        if isinstance(_check, Unset):
            check = UNSET
        else:
            check = check_supplier_bank_account_history_entry_check(_check)

        supplier_bank_account_history_entry = cls(
            at=at,
            event=event,
            masked=masked,
            invoice_id=invoice_id,
            by=by,
            verification=verification,
            check=check,
        )

        supplier_bank_account_history_entry.additional_properties = d
        return supplier_bank_account_history_entry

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
