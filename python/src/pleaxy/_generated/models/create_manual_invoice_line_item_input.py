from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_ai_line_input import InvoiceAiLineInput


T = TypeVar("T", bound="CreateManualInvoiceLineItemInput")


@_attrs_define
class CreateManualInvoiceLineItemInput:
    """
    Attributes:
        description (str):
        qty (float): Greater than 0, at most 1,000,000
        unit_price (float): 0 or more, at most 1,000,000,000. A reduction is a discount, never a negative price.
        discount (float | Unset): Total discount on this line, with no more decimal places than the buyer's currency
            allows (at most 2). It can't be more than qty × unitPrice + charge. The line amount is qty × unitPrice + charge
            − discount.
        charge (float | Unset): Total charges on this line (freight, handling…), with no more decimal places than the
            buyer's currency allows (at most 2).
        ai (InvoiceAiLineInput | Unset):
    """

    description: str
    qty: float
    unit_price: float
    discount: float | Unset = UNSET
    charge: float | Unset = UNSET
    ai: InvoiceAiLineInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        qty = self.qty

        unit_price = self.unit_price

        discount = self.discount

        charge = self.charge

        ai: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai, Unset):
            ai = self.ai.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "qty": qty,
                "unitPrice": unit_price,
            }
        )
        if discount is not UNSET:
            field_dict["discount"] = discount
        if charge is not UNSET:
            field_dict["charge"] = charge
        if ai is not UNSET:
            field_dict["ai"] = ai

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_ai_line_input import InvoiceAiLineInput

        d = dict(src_dict)
        description = d.pop("description")

        qty = d.pop("qty")

        unit_price = d.pop("unitPrice")

        discount = d.pop("discount", UNSET)

        charge = d.pop("charge", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: InvoiceAiLineInput | Unset
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = InvoiceAiLineInput.from_dict(_ai)

        create_manual_invoice_line_item_input = cls(
            description=description,
            qty=qty,
            unit_price=unit_price,
            discount=discount,
            charge=charge,
            ai=ai,
        )

        create_manual_invoice_line_item_input.additional_properties = d
        return create_manual_invoice_line_item_input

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
