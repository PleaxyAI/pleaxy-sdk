from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remove_invoice_replacement_link_result_receipt_tolerance_applied_lines_item import (
        RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem,
    )


T = TypeVar("T", bound="RemoveInvoiceReplacementLinkResultReceiptToleranceApplied")


@_attrs_define
class RemoveInvoiceReplacementLinkResultReceiptToleranceApplied:
    """
    Attributes:
        over (float | Unset):
        received (float | Unset):
        percent (float | Unset):
        max_amount (float | Unset):
        lines (list[RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem] | Unset):
        at (str | Unset):
    """

    over: float | Unset = UNSET
    received: float | Unset = UNSET
    percent: float | Unset = UNSET
    max_amount: float | Unset = UNSET
    lines: (
        list[RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem] | Unset
    ) = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        over = self.over

        received = self.received

        percent = self.percent

        max_amount = self.max_amount

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if over is not UNSET:
            field_dict["over"] = over
        if received is not UNSET:
            field_dict["received"] = received
        if percent is not UNSET:
            field_dict["percent"] = percent
        if max_amount is not UNSET:
            field_dict["maxAmount"] = max_amount
        if lines is not UNSET:
            field_dict["lines"] = lines
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.remove_invoice_replacement_link_result_receipt_tolerance_applied_lines_item import (
            RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem,
        )

        d = dict(src_dict)
        over = d.pop("over", UNSET)

        received = d.pop("received", UNSET)

        percent = d.pop("percent", UNSET)

        max_amount = d.pop("maxAmount", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: (
            list[RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem]
            | Unset
        ) = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem.from_dict(
                    lines_item_data
                )

                lines.append(lines_item)

        at = d.pop("at", UNSET)

        remove_invoice_replacement_link_result_receipt_tolerance_applied = cls(
            over=over,
            received=received,
            percent=percent,
            max_amount=max_amount,
            lines=lines,
            at=at,
        )

        remove_invoice_replacement_link_result_receipt_tolerance_applied.additional_properties = d
        return remove_invoice_replacement_link_result_receipt_tolerance_applied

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
