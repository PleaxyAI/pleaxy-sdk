from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.return_receipt_input_want import (
    ReturnReceiptInputWant,
    check_return_receipt_input_want,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_attachment_input import ReceiptAttachmentInput
    from ..models.receipt_line_input import ReceiptLineInput


T = TypeVar("T", bound="ReturnReceiptInput")


@_attrs_define
class ReturnReceiptInput:
    """
    Attributes:
        returned_at (str): The day the goods were sent back (YYYY-MM-DD). Not in the future.
        lines (list[ReceiptLineInput]): What goes back, per line of the receipt: qty on a line ordered by quantity,
            amount on one ordered by amount.
        reason (str): Why, e.g. damaged on arrival. The supplier sees it.
        want (ReturnReceiptInputWant): What the buyer asks the supplier for.
        attachment (ReceiptAttachmentInput | Unset):
    """

    returned_at: str
    lines: list[ReceiptLineInput]
    reason: str
    want: ReturnReceiptInputWant
    attachment: ReceiptAttachmentInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        returned_at = self.returned_at

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        reason = self.reason

        want: str = self.want

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "returnedAt": returned_at,
                "lines": lines,
                "reason": reason,
                "want": want,
            }
        )
        if attachment is not UNSET:
            field_dict["attachment"] = attachment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.receipt_attachment_input import ReceiptAttachmentInput
        from ..models.receipt_line_input import ReceiptLineInput

        d = dict(src_dict)
        returned_at = d.pop("returnedAt")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ReceiptLineInput.from_dict(lines_item_data)

            lines.append(lines_item)

        reason = d.pop("reason")

        want = check_return_receipt_input_want(d.pop("want"))

        _attachment = d.pop("attachment", UNSET)
        attachment: ReceiptAttachmentInput | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachmentInput.from_dict(_attachment)

        return_receipt_input = cls(
            returned_at=returned_at,
            lines=lines,
            reason=reason,
            want=want,
            attachment=attachment,
        )

        return_receipt_input.additional_properties = d
        return return_receipt_input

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
