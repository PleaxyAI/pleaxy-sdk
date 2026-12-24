from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.validate_feed_invoice_result_credit_note_credit_note_reason import (
    ValidateFeedInvoiceResultCreditNoteCreditNoteReason,
    check_validate_feed_invoice_result_credit_note_credit_note_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_adjustment import InvoiceAdjustment
    from ..models.invoice_line_item import InvoiceLineItem


T = TypeVar("T", bound="ValidateFeedInvoiceResultCreditNoteCreditNote")


@_attrs_define
class ValidateFeedInvoiceResultCreditNoteCreditNote:
    """
    Attributes:
        invoice_id (str | Unset):
        external_invoice_number (str | Unset):
        adjustments (list[InvoiceAdjustment] | Unset):
        line_items (list[InvoiceLineItem] | Unset):
        tax_amount (float | Unset):
        refunded (float | Unset):
        amount (float | Unset):
        corrects_billing (bool | Unset):
        external_credit_note_number (str | Unset):
        issue_date (str | Unset):
        currency (str | Unset):
        reason (ValidateFeedInvoiceResultCreditNoteCreditNoteReason | Unset):
    """

    invoice_id: str | Unset = UNSET
    external_invoice_number: str | Unset = UNSET
    adjustments: list[InvoiceAdjustment] | Unset = UNSET
    line_items: list[InvoiceLineItem] | Unset = UNSET
    tax_amount: float | Unset = UNSET
    refunded: float | Unset = UNSET
    amount: float | Unset = UNSET
    corrects_billing: bool | Unset = UNSET
    external_credit_note_number: str | Unset = UNSET
    issue_date: str | Unset = UNSET
    currency: str | Unset = UNSET
    reason: ValidateFeedInvoiceResultCreditNoteCreditNoteReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        external_invoice_number = self.external_invoice_number

        adjustments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adjustments, Unset):
            adjustments = []
            for adjustments_item_data in self.adjustments:
                adjustments_item = adjustments_item_data.to_dict()
                adjustments.append(adjustments_item)

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        tax_amount = self.tax_amount

        refunded = self.refunded

        amount = self.amount

        corrects_billing = self.corrects_billing

        external_credit_note_number = self.external_credit_note_number

        issue_date = self.issue_date

        currency = self.currency

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if adjustments is not UNSET:
            field_dict["adjustments"] = adjustments
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if refunded is not UNSET:
            field_dict["refunded"] = refunded
        if amount is not UNSET:
            field_dict["amount"] = amount
        if corrects_billing is not UNSET:
            field_dict["correctsBilling"] = corrects_billing
        if external_credit_note_number is not UNSET:
            field_dict["externalCreditNoteNumber"] = external_credit_note_number
        if issue_date is not UNSET:
            field_dict["issueDate"] = issue_date
        if currency is not UNSET:
            field_dict["currency"] = currency
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_adjustment import InvoiceAdjustment
        from ..models.invoice_line_item import InvoiceLineItem

        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        _adjustments = d.pop("adjustments", UNSET)
        adjustments: list[InvoiceAdjustment] | Unset = UNSET
        if _adjustments is not UNSET:
            adjustments = []
            for adjustments_item_data in _adjustments:
                adjustments_item = InvoiceAdjustment.from_dict(adjustments_item_data)

                adjustments.append(adjustments_item)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[InvoiceLineItem] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = InvoiceLineItem.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        tax_amount = d.pop("taxAmount", UNSET)

        refunded = d.pop("refunded", UNSET)

        amount = d.pop("amount", UNSET)

        corrects_billing = d.pop("correctsBilling", UNSET)

        external_credit_note_number = d.pop("externalCreditNoteNumber", UNSET)

        issue_date = d.pop("issueDate", UNSET)

        currency = d.pop("currency", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: ValidateFeedInvoiceResultCreditNoteCreditNoteReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_validate_feed_invoice_result_credit_note_credit_note_reason(
                _reason
            )

        validate_feed_invoice_result_credit_note_credit_note = cls(
            invoice_id=invoice_id,
            external_invoice_number=external_invoice_number,
            adjustments=adjustments,
            line_items=line_items,
            tax_amount=tax_amount,
            refunded=refunded,
            amount=amount,
            corrects_billing=corrects_billing,
            external_credit_note_number=external_credit_note_number,
            issue_date=issue_date,
            currency=currency,
            reason=reason,
        )

        validate_feed_invoice_result_credit_note_credit_note.additional_properties = d
        return validate_feed_invoice_result_credit_note_credit_note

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
