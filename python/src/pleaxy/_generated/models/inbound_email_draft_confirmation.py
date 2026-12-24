from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.inbound_email_draft_confirmation_operation import (
    InboundEmailDraftConfirmationOperation,
    check_inbound_email_draft_confirmation_operation,
)
from ..models.inbound_email_draft_confirmation_type import (
    InboundEmailDraftConfirmationType,
    check_inbound_email_draft_confirmation_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inbound_email_draft_confirmation_lines_item import (
        InboundEmailDraftConfirmationLinesItem,
    )


T = TypeVar("T", bound="InboundEmailDraftConfirmation")


@_attrs_define
class InboundEmailDraftConfirmation:
    """
    Attributes:
        type_ (InboundEmailDraftConfirmationType | Unset):
        confirm_id (str | Unset):
        operation (InboundEmailDraftConfirmationOperation | Unset):
        delivery_date (str | Unset):
        note (str | Unset):
        lines (list[InboundEmailDraftConfirmationLinesItem] | Unset):
    """

    type_: InboundEmailDraftConfirmationType | Unset = UNSET
    confirm_id: str | Unset = UNSET
    operation: InboundEmailDraftConfirmationOperation | Unset = UNSET
    delivery_date: str | Unset = UNSET
    note: str | Unset = UNSET
    lines: list[InboundEmailDraftConfirmationLinesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        confirm_id = self.confirm_id

        operation: str | Unset = UNSET
        if not isinstance(self.operation, Unset):
            operation = self.operation

        delivery_date = self.delivery_date

        note = self.note

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if confirm_id is not UNSET:
            field_dict["confirmId"] = confirm_id
        if operation is not UNSET:
            field_dict["operation"] = operation
        if delivery_date is not UNSET:
            field_dict["deliveryDate"] = delivery_date
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inbound_email_draft_confirmation_lines_item import (
            InboundEmailDraftConfirmationLinesItem,
        )

        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: InboundEmailDraftConfirmationType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_inbound_email_draft_confirmation_type(_type_)

        confirm_id = d.pop("confirmId", UNSET)

        _operation = d.pop("operation", UNSET)
        operation: InboundEmailDraftConfirmationOperation | Unset
        if isinstance(_operation, Unset):
            operation = UNSET
        else:
            operation = check_inbound_email_draft_confirmation_operation(_operation)

        delivery_date = d.pop("deliveryDate", UNSET)

        note = d.pop("note", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[InboundEmailDraftConfirmationLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = InboundEmailDraftConfirmationLinesItem.from_dict(
                    lines_item_data
                )

                lines.append(lines_item)

        inbound_email_draft_confirmation = cls(
            type_=type_,
            confirm_id=confirm_id,
            operation=operation,
            delivery_date=delivery_date,
            note=note,
            lines=lines,
        )

        inbound_email_draft_confirmation.additional_properties = d
        return inbound_email_draft_confirmation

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
