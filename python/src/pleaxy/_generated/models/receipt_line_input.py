from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReceiptLineInput")


@_attrs_define
class ReceiptLineInput:
    """
    Attributes:
        line_no (float): The PO line received on.
        qty (float | Unset): For a line ordered by quantity: how many, in the line's unit.
        amount (float | Unset): For a line ordered by amount (not to exceed): the amount received, before tax, in the
            order's currency.
    """

    line_no: float
    qty: float | Unset = UNSET
    amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_no = self.line_no

        qty = self.qty

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lineNo": line_no,
            }
        )
        if qty is not UNSET:
            field_dict["qty"] = qty
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        line_no = d.pop("lineNo")

        qty = d.pop("qty", UNSET)

        amount = d.pop("amount", UNSET)

        receipt_line_input = cls(
            line_no=line_no,
            qty=qty,
            amount=amount,
        )

        receipt_line_input.additional_properties = d
        return receipt_line_input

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
