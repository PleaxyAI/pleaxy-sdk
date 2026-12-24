from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_receipt_view_returns_item_want import (
    SupplierReceiptViewReturnsItemWant,
    check_supplier_receipt_view_returns_item_want,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_attachment import ReceiptAttachment
    from ..models.receipt_line import ReceiptLine


T = TypeVar("T", bound="SupplierReceiptViewReturnsItem")


@_attrs_define
class SupplierReceiptViewReturnsItem:
    """
    Attributes:
        id (str):
        at (str | Unset):
        amount (float | Unset):
        reason (str | Unset):
        lines (list[ReceiptLine] | Unset):
        attachment (ReceiptAttachment | Unset):
        returned_at (str | Unset):
        want (SupplierReceiptViewReturnsItemWant | Unset):
    """

    id: str
    at: str | Unset = UNSET
    amount: float | Unset = UNSET
    reason: str | Unset = UNSET
    lines: list[ReceiptLine] | Unset = UNSET
    attachment: ReceiptAttachment | Unset = UNSET
    returned_at: str | Unset = UNSET
    want: SupplierReceiptViewReturnsItemWant | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        at = self.at

        amount = self.amount

        reason = self.reason

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        returned_at = self.returned_at

        want: str | Unset = UNSET
        if not isinstance(self.want, Unset):
            want = self.want

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if amount is not UNSET:
            field_dict["amount"] = amount
        if reason is not UNSET:
            field_dict["reason"] = reason
        if lines is not UNSET:
            field_dict["lines"] = lines
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if returned_at is not UNSET:
            field_dict["returnedAt"] = returned_at
        if want is not UNSET:
            field_dict["want"] = want

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.receipt_attachment import ReceiptAttachment
        from ..models.receipt_line import ReceiptLine

        d = dict(src_dict)
        id = d.pop("id")

        at = d.pop("at", UNSET)

        amount = d.pop("amount", UNSET)

        reason = d.pop("reason", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[ReceiptLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ReceiptLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _attachment = d.pop("attachment", UNSET)
        attachment: ReceiptAttachment | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachment.from_dict(_attachment)

        returned_at = d.pop("returnedAt", UNSET)

        _want = d.pop("want", UNSET)
        want: SupplierReceiptViewReturnsItemWant | Unset
        if isinstance(_want, Unset):
            want = UNSET
        else:
            want = check_supplier_receipt_view_returns_item_want(_want)

        supplier_receipt_view_returns_item = cls(
            id=id,
            at=at,
            amount=amount,
            reason=reason,
            lines=lines,
            attachment=attachment,
            returned_at=returned_at,
            want=want,
        )

        supplier_receipt_view_returns_item.additional_properties = d
        return supplier_receipt_view_returns_item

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
