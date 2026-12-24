from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_request_hold_ending import (
    CreditRequestHoldEnding,
    check_credit_request_hold_ending,
)
from ..models.credit_request_hold_state import (
    CreditRequestHoldState,
    check_credit_request_hold_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credit_request_hold_debit_notes_item import (
        CreditRequestHoldDebitNotesItem,
    )


T = TypeVar("T", bound="CreditRequestHold")


@_attrs_define
class CreditRequestHold:
    """
    Attributes:
        invoice_id (str | Unset):
        external_invoice_number (str | Unset):
        currency (str | Unset):
        amount (float | Unset):
        held (float | Unset):
        state (CreditRequestHoldState | Unset):
        ending (CreditRequestHoldEnding | Unset):
        debit_notes (list[CreditRequestHoldDebitNotesItem] | Unset):
    """

    invoice_id: str | Unset = UNSET
    external_invoice_number: str | Unset = UNSET
    currency: str | Unset = UNSET
    amount: float | Unset = UNSET
    held: float | Unset = UNSET
    state: CreditRequestHoldState | Unset = UNSET
    ending: CreditRequestHoldEnding | Unset = UNSET
    debit_notes: list[CreditRequestHoldDebitNotesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        external_invoice_number = self.external_invoice_number

        currency = self.currency

        amount = self.amount

        held = self.held

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        ending: str | Unset = UNSET
        if not isinstance(self.ending, Unset):
            ending = self.ending

        debit_notes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.debit_notes, Unset):
            debit_notes = []
            for debit_notes_item_data in self.debit_notes:
                debit_notes_item = debit_notes_item_data.to_dict()
                debit_notes.append(debit_notes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if currency is not UNSET:
            field_dict["currency"] = currency
        if amount is not UNSET:
            field_dict["amount"] = amount
        if held is not UNSET:
            field_dict["held"] = held
        if state is not UNSET:
            field_dict["state"] = state
        if ending is not UNSET:
            field_dict["ending"] = ending
        if debit_notes is not UNSET:
            field_dict["debitNotes"] = debit_notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.credit_request_hold_debit_notes_item import (
            CreditRequestHoldDebitNotesItem,
        )

        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        currency = d.pop("currency", UNSET)

        amount = d.pop("amount", UNSET)

        held = d.pop("held", UNSET)

        _state = d.pop("state", UNSET)
        state: CreditRequestHoldState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_credit_request_hold_state(_state)

        _ending = d.pop("ending", UNSET)
        ending: CreditRequestHoldEnding | Unset
        if isinstance(_ending, Unset):
            ending = UNSET
        else:
            ending = check_credit_request_hold_ending(_ending)

        _debit_notes = d.pop("debitNotes", UNSET)
        debit_notes: list[CreditRequestHoldDebitNotesItem] | Unset = UNSET
        if _debit_notes is not UNSET:
            debit_notes = []
            for debit_notes_item_data in _debit_notes:
                debit_notes_item = CreditRequestHoldDebitNotesItem.from_dict(
                    debit_notes_item_data
                )

                debit_notes.append(debit_notes_item)

        credit_request_hold = cls(
            invoice_id=invoice_id,
            external_invoice_number=external_invoice_number,
            currency=currency,
            amount=amount,
            held=held,
            state=state,
            ending=ending,
            debit_notes=debit_notes,
        )

        credit_request_hold.additional_properties = d
        return credit_request_hold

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
