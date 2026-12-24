from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_request_line_input_line_type import (
    PurchaseRequestLineInputLineType,
    check_purchase_request_line_input_line_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseRequestLineInput")


@_attrs_define
class PurchaseRequestLineInput:
    """
    Attributes:
        name (str): What is needed, e.g. 27-inch monitor.
        qty (float): How many.
        unit_price (float): Roughly what one costs, in the request's currency.
        line_type (PurchaseRequestLineInputLineType | Unset): goods (shipped, confirmed on a goods receipt) or service
            (work done, confirmed on a service entry sheet). Carried onto the order's line; absent, it is read from the line
            (a time unit is a service, anything else goods).
        unit (str | Unset): e.g. each, hour, month.
    """

    name: str
    qty: float
    unit_price: float
    line_type: PurchaseRequestLineInputLineType | Unset = UNSET
    unit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        qty = self.qty

        unit_price = self.unit_price

        line_type: str | Unset = UNSET
        if not isinstance(self.line_type, Unset):
            line_type = self.line_type

        unit = self.unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "qty": qty,
                "unitPrice": unit_price,
            }
        )
        if line_type is not UNSET:
            field_dict["lineType"] = line_type
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        qty = d.pop("qty")

        unit_price = d.pop("unitPrice")

        _line_type = d.pop("lineType", UNSET)
        line_type: PurchaseRequestLineInputLineType | Unset
        if isinstance(_line_type, Unset):
            line_type = UNSET
        else:
            line_type = check_purchase_request_line_input_line_type(_line_type)

        unit = d.pop("unit", UNSET)

        purchase_request_line_input = cls(
            name=name,
            qty=qty,
            unit_price=unit_price,
            line_type=line_type,
            unit=unit,
        )

        purchase_request_line_input.additional_properties = d
        return purchase_request_line_input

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
