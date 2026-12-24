from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.close_credit_request_input_outcome import (
    CloseCreditRequestInputOutcome,
    check_close_credit_request_input_outcome,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.held_back_payment_input import HeldBackPaymentInput


T = TypeVar("T", bound="CloseCreditRequestInput")


@_attrs_define
class CloseCreditRequestInput:
    """
    Attributes:
        outcome (CloseCreditRequestInputOutcome): credited needs a linked credit note, and is recorded as
            partly_credited when they cover less than asked. declined needs reason.
        reason (str | Unset): declined: the supplier's reason, up to 1000 characters.
        debit_note_id (str | Unset): Only for a request that stands for an amount held back on an invoice already paid
            without it: the supplier's debit note against that invoice that pays what is still held back (hold.debitNotes on
            GetCreditRequest).
        payment (HeldBackPaymentInput | Unset):
    """

    outcome: CloseCreditRequestInputOutcome
    reason: str | Unset = UNSET
    debit_note_id: str | Unset = UNSET
    payment: HeldBackPaymentInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcome: str = self.outcome

        reason = self.reason

        debit_note_id = self.debit_note_id

        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if debit_note_id is not UNSET:
            field_dict["debitNoteId"] = debit_note_id
        if payment is not UNSET:
            field_dict["payment"] = payment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.held_back_payment_input import HeldBackPaymentInput

        d = dict(src_dict)
        outcome = check_close_credit_request_input_outcome(d.pop("outcome"))

        reason = d.pop("reason", UNSET)

        debit_note_id = d.pop("debitNoteId", UNSET)

        _payment = d.pop("payment", UNSET)
        payment: HeldBackPaymentInput | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = HeldBackPaymentInput.from_dict(_payment)

        close_credit_request_input = cls(
            outcome=outcome,
            reason=reason,
            debit_note_id=debit_note_id,
            payment=payment,
        )

        close_credit_request_input.additional_properties = d
        return close_credit_request_input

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
