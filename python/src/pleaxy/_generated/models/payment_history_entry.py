from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        action (Union[Unset, PaymentHistoryEntryAction]):
        at (Union[Unset, str]):
        by (Union[Unset, str]):
        by_name (Union[Unset, str]):
        bank_file (Union[Unset, PaymentHistoryEntryBankFile]):
        export_id (Union[Unset, str]):
        confirmed_duplicate_of (Union[Unset, str]):
        by_supplier (Union[Unset, bool]):
        remittance_id (Union[Unset, str]):
        credit_note_id (Union[Unset, str]):
        amount (Union[Unset, float]):
        payment_date (Union[Unset, str]):
        reference (Union[Unset, str]):
        sole_payer (Union[Unset, SolePayerWaiverRecord]):
        approved_by_others (Union[Unset, ApprovedByOthersRecord]):
        record (Union[Unset, PaymentHistoryEntryRecord]):
    """

    action: Union[Unset, PaymentHistoryEntryAction] = UNSET
    at: Union[Unset, str] = UNSET
    by: Union[Unset, str] = UNSET
    by_name: Union[Unset, str] = UNSET
    bank_file: Union[Unset, PaymentHistoryEntryBankFile] = UNSET
    export_id: Union[Unset, str] = UNSET
    confirmed_duplicate_of: Union[Unset, str] = UNSET
    by_supplier: Union[Unset, bool] = UNSET
    remittance_id: Union[Unset, str] = UNSET
    credit_note_id: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    payment_date: Union[Unset, str] = UNSET
    reference: Union[Unset, str] = UNSET
    sole_payer: Union[Unset, "SolePayerWaiverRecord"] = UNSET
    approved_by_others: Union[Unset, "ApprovedByOthersRecord"] = UNSET
    record: Union[Unset, "PaymentHistoryEntryRecord"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        action: Union[Unset, str] = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        at = self.at

        by = self.by

        by_name = self.by_name

        bank_file: Union[Unset, str] = UNSET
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

        sole_payer: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.sole_payer, Unset):
            sole_payer = self.sole_payer.to_dict()

        approved_by_others: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.approved_by_others, Unset):
            approved_by_others = self.approved_by_others.to_dict()

        record: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.record, Unset):
            record = self.record.to_dict()

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.approved_by_others_record import ApprovedByOthersRecord
        from ..models.payment_history_entry_record import PaymentHistoryEntryRecord
        from ..models.sole_payer_waiver_record import SolePayerWaiverRecord

        d = src_dict.copy()
        _action = d.pop("action", UNSET)
        action: Union[Unset, PaymentHistoryEntryAction]
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_payment_history_entry_action(_action)

        at = d.pop("at", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        _bank_file = d.pop("bankFile", UNSET)
        bank_file: Union[Unset, PaymentHistoryEntryBankFile]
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
        sole_payer: Union[Unset, SolePayerWaiverRecord]
        if isinstance(_sole_payer, Unset):
            sole_payer = UNSET
        else:
            sole_payer = SolePayerWaiverRecord.from_dict(_sole_payer)

        _approved_by_others = d.pop("approvedByOthers", UNSET)
        approved_by_others: Union[Unset, ApprovedByOthersRecord]
        if isinstance(_approved_by_others, Unset):
            approved_by_others = UNSET
        else:
            approved_by_others = ApprovedByOthersRecord.from_dict(_approved_by_others)

        _record = d.pop("record", UNSET)
        record: Union[Unset, PaymentHistoryEntryRecord]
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
