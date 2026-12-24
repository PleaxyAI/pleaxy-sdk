from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem"
)


@_attrs_define
class RemoveInvoiceReplacementLinkResultReceiptToleranceAppliedLinesItem:
    """
    Attributes:
        po_line_no (float | Unset):
        over (float | Unset):
    """

    po_line_no: float | Unset = UNSET
    over: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        po_line_no = self.po_line_no

        over = self.over

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if over is not UNSET:
            field_dict["over"] = over

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        po_line_no = d.pop("poLineNo", UNSET)

        over = d.pop("over", UNSET)

        remove_invoice_replacement_link_result_receipt_tolerance_applied_lines_item = (
            cls(
                po_line_no=po_line_no,
                over=over,
            )
        )

        remove_invoice_replacement_link_result_receipt_tolerance_applied_lines_item.additional_properties = d
        return (
            remove_invoice_replacement_link_result_receipt_tolerance_applied_lines_item
        )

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
