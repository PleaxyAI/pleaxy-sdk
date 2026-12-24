from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.receipt_return_want import ReceiptReturnWant, check_receipt_return_want
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_attachment import ReceiptAttachment
    from ..models.receipt_line import ReceiptLine


T = TypeVar("T", bound="ReceiptReturn")


@_attrs_define
class ReceiptReturn:
    """
    Attributes:
        id (str):
        lines (list[ReceiptLine] | Unset):
        amount (float | Unset):
        returned_at (str | Unset):
        reason (str | Unset):
        want (ReceiptReturnWant | Unset):
        attachment (ReceiptAttachment | Unset):
        by (str | Unset):
        by_name (str | Unset):
        at (str | Unset):
    """

    id: str
    lines: list[ReceiptLine] | Unset = UNSET
    amount: float | Unset = UNSET
    returned_at: str | Unset = UNSET
    reason: str | Unset = UNSET
    want: ReceiptReturnWant | Unset = UNSET
    attachment: ReceiptAttachment | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        amount = self.amount

        returned_at = self.returned_at

        reason = self.reason

        want: str | Unset = UNSET
        if not isinstance(self.want, Unset):
            want = self.want

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        by = self.by

        by_name = self.by_name

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if lines is not UNSET:
            field_dict["lines"] = lines
        if amount is not UNSET:
            field_dict["amount"] = amount
        if returned_at is not UNSET:
            field_dict["returnedAt"] = returned_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if want is not UNSET:
            field_dict["want"] = want
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.receipt_attachment import ReceiptAttachment
        from ..models.receipt_line import ReceiptLine

        d = dict(src_dict)
        id = d.pop("id")

        _lines = d.pop("lines", UNSET)
        lines: list[ReceiptLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ReceiptLine.from_dict(lines_item_data)

                lines.append(lines_item)

        amount = d.pop("amount", UNSET)

        returned_at = d.pop("returnedAt", UNSET)

        reason = d.pop("reason", UNSET)

        _want = d.pop("want", UNSET)
        want: ReceiptReturnWant | Unset
        if isinstance(_want, Unset):
            want = UNSET
        else:
            want = check_receipt_return_want(_want)

        _attachment = d.pop("attachment", UNSET)
        attachment: ReceiptAttachment | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachment.from_dict(_attachment)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        at = d.pop("at", UNSET)

        receipt_return = cls(
            id=id,
            lines=lines,
            amount=amount,
            returned_at=returned_at,
            reason=reason,
            want=want,
            attachment=attachment,
            by=by,
            by_name=by_name,
            at=at,
        )

        receipt_return.additional_properties = d
        return receipt_return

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
