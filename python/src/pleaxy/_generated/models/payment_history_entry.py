from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_history_entry_action import (
    PaymentHistoryEntryAction,
    check_payment_history_entry_action,
)
from ..models.payment_history_entry_bank_file import (
    PaymentHistoryEntryBankFile,
    check_payment_history_entry_bank_file,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approved_by_others_record import ApprovedByOthersRecord
    from ..models.payment_history_entry_record import PaymentHistoryEntryRecord
    from ..models.sole_payer_waiver_record import SolePayerWaiverRecord


T = TypeVar("T", bound="PaymentHistoryEntry")


@_attrs_define
class PaymentHistoryEntry:
    """
    Attributes:
        action (PaymentHistoryEntryAction | Unset):
        at (str | Unset):
        by (str | Unset):
        by_name (str | Unset):
        bank_file (PaymentHistoryEntryBankFile | Unset):
        export_id (str | Unset):
        confirmed_duplicate_of (str | Unset):
        by_supplier (bool | Unset):
        remittance_id (str | Unset):
        credit_note_id (str | Unset):
        amount (float | Unset):
        payment_date (str | Unset):
        reference (str | Unset):
        sole_payer (SolePayerWaiverRecord | Unset):
        approved_by_others (ApprovedByOthersRecord | Unset):
        record (PaymentHistoryEntryRecord | Unset):
    """

    action: PaymentHistoryEntryAction | Unset = UNSET
    at: str | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    bank_file: PaymentHistoryEntryBankFile | Unset = UNSET
    export_id: str | Unset = UNSET
    confirmed_duplicate_of: str | Unset = UNSET
    by_supplier: bool | Unset = UNSET
    remittance_id: str | Unset = UNSET
    credit_note_id: str | Unset = UNSET
    amount: float | Unset = UNSET
    payment_date: str | Unset = UNSET
    reference: str | Unset = UNSET
    sole_payer: SolePayerWaiverRecord | Unset = UNSET
    approved_by_others: ApprovedByOthersRecord | Unset = UNSET
    record: PaymentHistoryEntryRecord | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        at = self.at

        by = self.by

        by_name = self.by_name

        bank_file: str | Unset = UNSET
        if not isinstance(self.bank_file, Unset):
            bank_file = self.bank_file

        export_id = self.export_id

        confirmed_duplicate_of = self.confirmed_duplicate_of

        by_supplier = self.by_supplier

        remittance_id = self.remittance_id

        credit_note_id = self.credit_note_id

        amount = self.amount

        payment_date = self.payment_date

        reference = self.reference

        sole_payer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sole_payer, Unset):
            sole_payer = self.sole_payer.to_dict()

        approved_by_others: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approved_by_others, Unset):
            approved_by_others = self.approved_by_others.to_dict()

        record: dict[str, Any] | Unset = UNSET
        if not isinstance(self.record, Unset):
            record = self.record.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if bank_file is not UNSET:
            field_dict["bankFile"] = bank_file
        if export_id is not UNSET:
            field_dict["exportId"] = export_id
        if confirmed_duplicate_of is not UNSET:
            field_dict["confirmedDuplicateOf"] = confirmed_duplicate_of
        if by_supplier is not UNSET:
            field_dict["bySupplier"] = by_supplier
        if remittance_id is not UNSET:
            field_dict["remittanceId"] = remittance_id
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if reference is not UNSET:
            field_dict["reference"] = reference
        if sole_payer is not UNSET:
            field_dict["solePayer"] = sole_payer
        if approved_by_others is not UNSET:
            field_dict["approvedByOthers"] = approved_by_others
        if record is not UNSET:
            field_dict["record"] = record

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approved_by_others_record import ApprovedByOthersRecord
        from ..models.payment_history_entry_record import PaymentHistoryEntryRecord
        from ..models.sole_payer_waiver_record import SolePayerWaiverRecord

        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: PaymentHistoryEntryAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_payment_history_entry_action(_action)

        at = d.pop("at", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        _bank_file = d.pop("bankFile", UNSET)
        bank_file: PaymentHistoryEntryBankFile | Unset
        if isinstance(_bank_file, Unset):
            bank_file = UNSET
        else:
            bank_file = check_payment_history_entry_bank_file(_bank_file)

        export_id = d.pop("exportId", UNSET)

        confirmed_duplicate_of = d.pop("confirmedDuplicateOf", UNSET)

        by_supplier = d.pop("bySupplier", UNSET)

        remittance_id = d.pop("remittanceId", UNSET)

        credit_note_id = d.pop("creditNoteId", UNSET)

        amount = d.pop("amount", UNSET)

        payment_date = d.pop("paymentDate", UNSET)

        reference = d.pop("reference", UNSET)

        _sole_payer = d.pop("solePayer", UNSET)
        sole_payer: SolePayerWaiverRecord | Unset
        if isinstance(_sole_payer, Unset):
            sole_payer = UNSET
        else:
            sole_payer = SolePayerWaiverRecord.from_dict(_sole_payer)

        _approved_by_others = d.pop("approvedByOthers", UNSET)
        approved_by_others: ApprovedByOthersRecord | Unset
        if isinstance(_approved_by_others, Unset):
            approved_by_others = UNSET
        else:
            approved_by_others = ApprovedByOthersRecord.from_dict(_approved_by_others)

        _record = d.pop("record", UNSET)
        record: PaymentHistoryEntryRecord | Unset
        if isinstance(_record, Unset):
            record = UNSET
        else:
            record = PaymentHistoryEntryRecord.from_dict(_record)

        payment_history_entry = cls(
            action=action,
            at=at,
            by=by,
            by_name=by_name,
            bank_file=bank_file,
            export_id=export_id,
            confirmed_duplicate_of=confirmed_duplicate_of,
            by_supplier=by_supplier,
            remittance_id=remittance_id,
            credit_note_id=credit_note_id,
            amount=amount,
            payment_date=payment_date,
            reference=reference,
            sole_payer=sole_payer,
            approved_by_others=approved_by_others,
            record=record,
        )

        payment_history_entry.additional_properties = d
        return payment_history_entry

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
