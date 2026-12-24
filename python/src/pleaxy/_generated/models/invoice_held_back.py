from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_held_back_state import (
    InvoiceHeldBackState,
    check_invoice_held_back_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_held_back_paid_later import InvoiceHeldBackPaidLater


T = TypeVar("T", bound="InvoiceHeldBack")


@_attrs_define
class InvoiceHeldBack:
    """
    Attributes:
        amount (float | Unset):
        net (float | Unset):
        tax (float | Unset):
        claim_id (str | Unset):
        decision_id (str | Unset):
        at (str | Unset):
        state (InvoiceHeldBackState | Unset):
        carried_by (str | Unset):
        under_protest (bool | Unset):
        paid_later (InvoiceHeldBackPaidLater | Unset):
        closed_at (str | Unset):
    """

    amount: float | Unset = UNSET
    net: float | Unset = UNSET
    tax: float | Unset = UNSET
    claim_id: str | Unset = UNSET
    decision_id: str | Unset = UNSET
    at: str | Unset = UNSET
    state: InvoiceHeldBackState | Unset = UNSET
    carried_by: str | Unset = UNSET
    under_protest: bool | Unset = UNSET
    paid_later: InvoiceHeldBackPaidLater | Unset = UNSET
    closed_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        net = self.net

        tax = self.tax

        claim_id = self.claim_id

        decision_id = self.decision_id

        at = self.at

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        carried_by = self.carried_by

        under_protest = self.under_protest

        paid_later: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paid_later, Unset):
            paid_later = self.paid_later.to_dict()

        closed_at = self.closed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if net is not UNSET:
            field_dict["net"] = net
        if tax is not UNSET:
            field_dict["tax"] = tax
        if claim_id is not UNSET:
            field_dict["claimId"] = claim_id
        if decision_id is not UNSET:
            field_dict["decisionId"] = decision_id
        if at is not UNSET:
            field_dict["at"] = at
        if state is not UNSET:
            field_dict["state"] = state
        if carried_by is not UNSET:
            field_dict["carriedBy"] = carried_by
        if under_protest is not UNSET:
            field_dict["underProtest"] = under_protest
        if paid_later is not UNSET:
            field_dict["paidLater"] = paid_later
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_held_back_paid_later import InvoiceHeldBackPaidLater

        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        net = d.pop("net", UNSET)

        tax = d.pop("tax", UNSET)

        claim_id = d.pop("claimId", UNSET)

        decision_id = d.pop("decisionId", UNSET)

        at = d.pop("at", UNSET)

        _state = d.pop("state", UNSET)
        state: InvoiceHeldBackState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_invoice_held_back_state(_state)

        carried_by = d.pop("carriedBy", UNSET)

        under_protest = d.pop("underProtest", UNSET)

        _paid_later = d.pop("paidLater", UNSET)
        paid_later: InvoiceHeldBackPaidLater | Unset
        if isinstance(_paid_later, Unset):
            paid_later = UNSET
        else:
            paid_later = InvoiceHeldBackPaidLater.from_dict(_paid_later)

        closed_at = d.pop("closedAt", UNSET)

        invoice_held_back = cls(
            amount=amount,
            net=net,
            tax=tax,
            claim_id=claim_id,
            decision_id=decision_id,
            at=at,
            state=state,
            carried_by=carried_by,
            under_protest=under_protest,
            paid_later=paid_later,
            closed_at=closed_at,
        )

        invoice_held_back.additional_properties = d
        return invoice_held_back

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
