from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_line_item_ai import InvoiceLineItemAi


T = TypeVar("T", bound="InvoiceLineItem")


@_attrs_define
class InvoiceLineItem:
    """
    Attributes:
        description (str | Unset):
        qty (float | Unset):
        unit_price (float | Unset):
        amount (float | Unset):
        discount (float | Unset):
        charge (float | Unset):
        ai (InvoiceLineItemAi | Unset):
    """

    description: str | Unset = UNSET
    qty: float | Unset = UNSET
    unit_price: float | Unset = UNSET
    amount: float | Unset = UNSET
    discount: float | Unset = UNSET
    charge: float | Unset = UNSET
    ai: InvoiceLineItemAi | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        qty = self.qty

        unit_price = self.unit_price

        amount = self.amount

        discount = self.discount

        charge = self.charge

        ai: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai, Unset):
            ai = self.ai.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if qty is not UNSET:
            field_dict["qty"] = qty
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if amount is not UNSET:
            field_dict["amount"] = amount
        if discount is not UNSET:
            field_dict["discount"] = discount
        if charge is not UNSET:
            field_dict["charge"] = charge
        if ai is not UNSET:
            field_dict["ai"] = ai

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_line_item_ai import InvoiceLineItemAi

        d = dict(src_dict)
        description = d.pop("description", UNSET)

        qty = d.pop("qty", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        amount = d.pop("amount", UNSET)

        discount = d.pop("discount", UNSET)

        charge = d.pop("charge", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: InvoiceLineItemAi | Unset
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = InvoiceLineItemAi.from_dict(_ai)

        invoice_line_item = cls(
            description=description,
            qty=qty,
            unit_price=unit_price,
            amount=amount,
            discount=discount,
            charge=charge,
            ai=ai,
        )

        invoice_line_item.additional_properties = d
        return invoice_line_item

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
