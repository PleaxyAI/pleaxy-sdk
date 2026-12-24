from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_comparison_offer import SourcingComparisonOffer


T = TypeVar("T", bound="SourcingComparisonLine")


@_attrs_define
class SourcingComparisonLine:
    """
    Attributes:
        line_id (str | Unset):
        name (str | Unset):
        qty (float | Unset):
        unit (str | Unset):
        needed_by (str | Unset):
        target_unit_price (float | Unset):
        offers (list[SourcingComparisonOffer] | Unset):
    """

    line_id: str | Unset = UNSET
    name: str | Unset = UNSET
    qty: float | Unset = UNSET
    unit: str | Unset = UNSET
    needed_by: str | Unset = UNSET
    target_unit_price: float | Unset = UNSET
    offers: list[SourcingComparisonOffer] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_id = self.line_id

        name = self.name

        qty = self.qty

        unit = self.unit

        needed_by = self.needed_by

        target_unit_price = self.target_unit_price

        offers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.offers, Unset):
            offers = []
            for offers_item_data in self.offers:
                offers_item = offers_item_data.to_dict()
                offers.append(offers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if name is not UNSET:
            field_dict["name"] = name
        if qty is not UNSET:
            field_dict["qty"] = qty
        if unit is not UNSET:
            field_dict["unit"] = unit
        if needed_by is not UNSET:
            field_dict["neededBy"] = needed_by
        if target_unit_price is not UNSET:
            field_dict["targetUnitPrice"] = target_unit_price
        if offers is not UNSET:
            field_dict["offers"] = offers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_comparison_offer import SourcingComparisonOffer

        d = dict(src_dict)
        line_id = d.pop("lineId", UNSET)

        name = d.pop("name", UNSET)

        qty = d.pop("qty", UNSET)

        unit = d.pop("unit", UNSET)

        needed_by = d.pop("neededBy", UNSET)

        target_unit_price = d.pop("targetUnitPrice", UNSET)

        _offers = d.pop("offers", UNSET)
        offers: list[SourcingComparisonOffer] | Unset = UNSET
        if _offers is not UNSET:
            offers = []
            for offers_item_data in _offers:
                offers_item = SourcingComparisonOffer.from_dict(offers_item_data)

                offers.append(offers_item)

        sourcing_comparison_line = cls(
            line_id=line_id,
            name=name,
            qty=qty,
            unit=unit,
            needed_by=needed_by,
            target_unit_price=target_unit_price,
            offers=offers,
        )

        sourcing_comparison_line.additional_properties = d
        return sourcing_comparison_line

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
