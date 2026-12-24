from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingComparisonOffer")


@_attrs_define
class SourcingComparisonOffer:
    """
    Attributes:
        supplier_key (str | Unset):
        unit_price (float | None | Unset):
        line_total (float | None | Unset):
        lead_time_days (float | None | Unset):
        note (str | Unset):
        lowest (bool | Unset):
        meets_needed_by (bool | None | Unset):
    """

    supplier_key: str | Unset = UNSET
    unit_price: float | None | Unset = UNSET
    line_total: float | None | Unset = UNSET
    lead_time_days: float | None | Unset = UNSET
    note: str | Unset = UNSET
    lowest: bool | Unset = UNSET
    meets_needed_by: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_key = self.supplier_key

        unit_price: float | None | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        line_total: float | None | Unset
        if isinstance(self.line_total, Unset):
            line_total = UNSET
        else:
            line_total = self.line_total

        lead_time_days: float | None | Unset
        if isinstance(self.lead_time_days, Unset):
            lead_time_days = UNSET
        else:
            lead_time_days = self.lead_time_days

        note = self.note

        lowest = self.lowest

        meets_needed_by: bool | None | Unset
        if isinstance(self.meets_needed_by, Unset):
            meets_needed_by = UNSET
        else:
            meets_needed_by = self.meets_needed_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if line_total is not UNSET:
            field_dict["lineTotal"] = line_total
        if lead_time_days is not UNSET:
            field_dict["leadTimeDays"] = lead_time_days
        if note is not UNSET:
            field_dict["note"] = note
        if lowest is not UNSET:
            field_dict["lowest"] = lowest
        if meets_needed_by is not UNSET:
            field_dict["meetsNeededBy"] = meets_needed_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_key = d.pop("supplierKey", UNSET)

        def _parse_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))

        def _parse_line_total(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        line_total = _parse_line_total(d.pop("lineTotal", UNSET))

        def _parse_lead_time_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lead_time_days = _parse_lead_time_days(d.pop("leadTimeDays", UNSET))

        note = d.pop("note", UNSET)

        lowest = d.pop("lowest", UNSET)

        def _parse_meets_needed_by(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        meets_needed_by = _parse_meets_needed_by(d.pop("meetsNeededBy", UNSET))

        sourcing_comparison_offer = cls(
            supplier_key=supplier_key,
            unit_price=unit_price,
            line_total=line_total,
            lead_time_days=lead_time_days,
            note=note,
            lowest=lowest,
            meets_needed_by=meets_needed_by,
        )

        sourcing_comparison_offer.additional_properties = d
        return sourcing_comparison_offer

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
