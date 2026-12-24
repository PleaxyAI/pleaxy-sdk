from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.add_invoice_replacement_links_result_receipt_check_skipped_reason import (
    AddInvoiceReplacementLinksResultReceiptCheckSkippedReason,
    check_add_invoice_replacement_links_result_receipt_check_skipped_reason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_control_finding import InvoiceControlFinding


T = TypeVar("T", bound="AddInvoiceReplacementLinksResultReceiptCheckSkipped")


@_attrs_define
class AddInvoiceReplacementLinksResultReceiptCheckSkipped:
    """
    Attributes:
        reason (AddInvoiceReplacementLinksResultReceiptCheckSkippedReason | Unset):
        at (str | Unset):
        findings (list[InvoiceControlFinding] | Unset):
    """

    reason: AddInvoiceReplacementLinksResultReceiptCheckSkippedReason | Unset = UNSET
    at: str | Unset = UNSET
    findings: list[InvoiceControlFinding] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        at = self.at

        findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason is not UNSET:
            field_dict["reason"] = reason
        if at is not UNSET:
            field_dict["at"] = at
        if findings is not UNSET:
            field_dict["findings"] = findings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_control_finding import InvoiceControlFinding

        d = dict(src_dict)
        _reason = d.pop("reason", UNSET)
        reason: AddInvoiceReplacementLinksResultReceiptCheckSkippedReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = (
                check_add_invoice_replacement_links_result_receipt_check_skipped_reason(
                    _reason
                )
            )

        at = d.pop("at", UNSET)

        _findings = d.pop("findings", UNSET)
        findings: list[InvoiceControlFinding] | Unset = UNSET
        if _findings is not UNSET:
            findings = []
            for findings_item_data in _findings:
                findings_item = InvoiceControlFinding.from_dict(findings_item_data)

                findings.append(findings_item)

        add_invoice_replacement_links_result_receipt_check_skipped = cls(
            reason=reason,
            at=at,
            findings=findings,
        )

        add_invoice_replacement_links_result_receipt_check_skipped.additional_properties = d
        return add_invoice_replacement_links_result_receipt_check_skipped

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
