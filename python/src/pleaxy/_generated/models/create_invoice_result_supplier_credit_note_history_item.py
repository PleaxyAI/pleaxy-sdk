from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_invoice_result_supplier_credit_note_history_item_action import (
    CreateInvoiceResultSupplierCreditNoteHistoryItemAction,
    check_create_invoice_result_supplier_credit_note_history_item_action,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInvoiceResultSupplierCreditNoteHistoryItem")


@_attrs_define
class CreateInvoiceResultSupplierCreditNoteHistoryItem:
    """
    Attributes:
        at (str | Unset):
        amount (float | Unset):
        invoice_id (str | Unset):
        action (CreateInvoiceResultSupplierCreditNoteHistoryItemAction | Unset):
        export_id (str | Unset):
    """

    at: str | Unset = UNSET
    amount: float | Unset = UNSET
    invoice_id: str | Unset = UNSET
    action: CreateInvoiceResultSupplierCreditNoteHistoryItemAction | Unset = UNSET
    export_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        amount = self.amount

        invoice_id = self.invoice_id

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        export_id = self.export_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if amount is not UNSET:
            field_dict["amount"] = amount
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if action is not UNSET:
            field_dict["action"] = action
        if export_id is not UNSET:
            field_dict["exportId"] = export_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = d.pop("at", UNSET)

        amount = d.pop("amount", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        _action = d.pop("action", UNSET)
        action: CreateInvoiceResultSupplierCreditNoteHistoryItemAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = (
                check_create_invoice_result_supplier_credit_note_history_item_action(
                    _action
                )
            )

        export_id = d.pop("exportId", UNSET)

        create_invoice_result_supplier_credit_note_history_item = cls(
            at=at,
            amount=amount,
            invoice_id=invoice_id,
            action=action,
            export_id=export_id,
        )

        create_invoice_result_supplier_credit_note_history_item.additional_properties = d
        return create_invoice_result_supplier_credit_note_history_item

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
