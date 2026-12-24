from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_commitment_input_kind import (
    AiCommitmentInputKind,
    check_ai_commitment_input_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiCommitmentInput")


@_attrs_define
class AiCommitmentInput:
    """
    Attributes:
        kind (AiCommitmentInputKind): seats: `units` seats a month for the term.
        term_start (str): YYYY-MM-DD
        term_end (str): YYYY-MM-DD
        amount (float | Unset): Committed spend, in the term's currency.
        units (float | Unset): Reserved units (GPUs, PTUs, model units) for a capacity commitment.
        unit (str | Unset): What a unit is, e.g. H100 GPU, PTU.
        price (float | Unset): For capacity: the price per unit-hour.
        overage_price (float | Unset): The rate per meter unit past the commitment.
    """

    kind: AiCommitmentInputKind
    term_start: str
    term_end: str
    amount: float | Unset = UNSET
    units: float | Unset = UNSET
    unit: str | Unset = UNSET
    price: float | Unset = UNSET
    overage_price: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        term_start = self.term_start

        term_end = self.term_end

        amount = self.amount

        units = self.units

        unit = self.unit

        price = self.price

        overage_price = self.overage_price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "termStart": term_start,
                "termEnd": term_end,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if units is not UNSET:
            field_dict["units"] = units
        if unit is not UNSET:
            field_dict["unit"] = unit
        if price is not UNSET:
            field_dict["price"] = price
        if overage_price is not UNSET:
            field_dict["overagePrice"] = overage_price

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_ai_commitment_input_kind(d.pop("kind"))

        term_start = d.pop("termStart")

        term_end = d.pop("termEnd")

        amount = d.pop("amount", UNSET)

        units = d.pop("units", UNSET)

        unit = d.pop("unit", UNSET)

        price = d.pop("price", UNSET)

        overage_price = d.pop("overagePrice", UNSET)

        ai_commitment_input = cls(
            kind=kind,
            term_start=term_start,
            term_end=term_end,
            amount=amount,
            units=units,
            unit=unit,
            price=price,
            overage_price=overage_price,
        )

        ai_commitment_input.additional_properties = d
        return ai_commitment_input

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
