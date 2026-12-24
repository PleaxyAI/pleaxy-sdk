from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.store_order_confirmation_lines_item_status import (
    StoreOrderConfirmationLinesItemStatus,
    check_store_order_confirmation_lines_item_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StoreOrderConfirmationLinesItem")


@_attrs_define
class StoreOrderConfirmationLinesItem:
    """
    Attributes:
        line_no (float | Unset):
        status (StoreOrderConfirmationLinesItemStatus | Unset):
        quantity (float | Unset):
        reason (str | Unset):
    """

    line_no: float | Unset = UNSET
    status: StoreOrderConfirmationLinesItemStatus | Unset = UNSET
    quantity: float | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_no = self.line_no

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        quantity = self.quantity

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if line_no is not UNSET:
            field_dict["lineNo"] = line_no
        if status is not UNSET:
            field_dict["status"] = status
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        line_no = d.pop("lineNo", UNSET)

        _status = d.pop("status", UNSET)
        status: StoreOrderConfirmationLinesItemStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_store_order_confirmation_lines_item_status(_status)

        quantity = d.pop("quantity", UNSET)

        reason = d.pop("reason", UNSET)

        store_order_confirmation_lines_item = cls(
            line_no=line_no,
            status=status,
            quantity=quantity,
            reason=reason,
        )

        store_order_confirmation_lines_item.additional_properties = d
        return store_order_confirmation_lines_item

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
