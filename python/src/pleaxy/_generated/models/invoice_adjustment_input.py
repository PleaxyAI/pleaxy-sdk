from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_adjustment_input_type import (
    InvoiceAdjustmentInputType,
    check_invoice_adjustment_input_type,
)

T = TypeVar("T", bound="InvoiceAdjustmentInput")


@_attrs_define
class InvoiceAdjustmentInput:
    """
    Attributes:
        type_ (InvoiceAdjustmentInputType):
        description (str): What the discount or charge is for, 1–200 characters
        amount (float): A positive amount, with no more decimal places than the buyer's currency allows (at most 2).
            `type` says whether it reduces or adds to the total.
    """

    type_: InvoiceAdjustmentInputType
    description: str
    amount: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        description = self.description

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "description": description,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = check_invoice_adjustment_input_type(d.pop("type"))

        description = d.pop("description")

        amount = d.pop("amount")

        invoice_adjustment_input = cls(
            type_=type_,
            description=description,
            amount=amount,
        )

        invoice_adjustment_input.additional_properties = d
        return invoice_adjustment_input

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
