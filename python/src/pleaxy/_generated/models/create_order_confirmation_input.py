from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_order_confirmation_input_type import (
    CreateOrderConfirmationInputType,
    check_create_order_confirmation_input_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_confirmation_line_input import OrderConfirmationLineInput


T = TypeVar("T", bound="CreateOrderConfirmationInput")


@_attrs_define
class CreateOrderConfirmationInput:
    """
    Attributes:
        type_ (CreateOrderConfirmationInputType):
        confirm_id (str | Unset):
        delivery_date (str | Unset):
        note (str | Unset):
        lines (list[OrderConfirmationLineInput] | Unset):
    """

    type_: CreateOrderConfirmationInputType
    confirm_id: str | Unset = UNSET
    delivery_date: str | Unset = UNSET
    note: str | Unset = UNSET
    lines: list[OrderConfirmationLineInput] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        confirm_id = self.confirm_id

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
        field_dict.update(
            {
                "type": type_,
            }
        )
        if confirm_id is not UNSET:
            field_dict["confirmId"] = confirm_id
        if delivery_date is not UNSET:
            field_dict["deliveryDate"] = delivery_date
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_confirmation_line_input import OrderConfirmationLineInput

        d = dict(src_dict)
        type_ = check_create_order_confirmation_input_type(d.pop("type"))

        confirm_id = d.pop("confirmId", UNSET)

        delivery_date = d.pop("deliveryDate", UNSET)

        note = d.pop("note", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[OrderConfirmationLineInput] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderConfirmationLineInput.from_dict(lines_item_data)

                lines.append(lines_item)

        create_order_confirmation_input = cls(
            type_=type_,
            confirm_id=confirm_id,
            delivery_date=delivery_date,
            note=note,
            lines=lines,
        )

        create_order_confirmation_input.additional_properties = d
        return create_order_confirmation_input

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
