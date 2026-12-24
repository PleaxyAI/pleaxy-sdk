from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_confirmation_line_input_status import (
    OrderConfirmationLineInputStatus,
    check_order_confirmation_line_input_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.substitute_item_input import SubstituteItemInput


T = TypeVar("T", bound="OrderConfirmationLineInput")


@_attrs_define
class OrderConfirmationLineInput:
    """
    Attributes:
        line_no (float):
        status (OrderConfirmationLineInputStatus):
        qty (float | Unset):
        unit_price (float | Unset):
        substitute (SubstituteItemInput | Unset):
        shipment_date (str | Unset):
        delivery_date (str | Unset):
        reason (str | Unset):
    """

    line_no: float
    status: OrderConfirmationLineInputStatus
    qty: float | Unset = UNSET
    unit_price: float | Unset = UNSET
    substitute: SubstituteItemInput | Unset = UNSET
    shipment_date: str | Unset = UNSET
    delivery_date: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_no = self.line_no

        status: str = self.status

        qty = self.qty

        unit_price = self.unit_price

        substitute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.substitute, Unset):
            substitute = self.substitute.to_dict()

        shipment_date = self.shipment_date

        delivery_date = self.delivery_date

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lineNo": line_no,
                "status": status,
            }
        )
        if qty is not UNSET:
            field_dict["qty"] = qty
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if substitute is not UNSET:
            field_dict["substitute"] = substitute
        if shipment_date is not UNSET:
            field_dict["shipmentDate"] = shipment_date
        if delivery_date is not UNSET:
            field_dict["deliveryDate"] = delivery_date
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.substitute_item_input import SubstituteItemInput

        d = dict(src_dict)
        line_no = d.pop("lineNo")

        status = check_order_confirmation_line_input_status(d.pop("status"))

        qty = d.pop("qty", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        _substitute = d.pop("substitute", UNSET)
        substitute: SubstituteItemInput | Unset
        if isinstance(_substitute, Unset):
            substitute = UNSET
        else:
            substitute = SubstituteItemInput.from_dict(_substitute)

        shipment_date = d.pop("shipmentDate", UNSET)

        delivery_date = d.pop("deliveryDate", UNSET)

        reason = d.pop("reason", UNSET)

        order_confirmation_line_input = cls(
            line_no=line_no,
            status=status,
            qty=qty,
            unit_price=unit_price,
            substitute=substitute,
            shipment_date=shipment_date,
            delivery_date=delivery_date,
            reason=reason,
        )

        order_confirmation_line_input.additional_properties = d
        return order_confirmation_line_input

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
