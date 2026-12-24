from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_confirmation_substitute_line_type import (
    OrderConfirmationSubstituteLineType,
    check_order_confirmation_substitute_line_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderConfirmationSubstitute")


@_attrs_define
class OrderConfirmationSubstitute:
    """
    Attributes:
        supplier_part_id (str | Unset):
        name (str | Unset):
        catalog_item_id (str | Unset):
        unit (str | Unset):
        line_type (OrderConfirmationSubstituteLineType | Unset):
    """

    supplier_part_id: str | Unset = UNSET
    name: str | Unset = UNSET
    catalog_item_id: str | Unset = UNSET
    unit: str | Unset = UNSET
    line_type: OrderConfirmationSubstituteLineType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_part_id = self.supplier_part_id

        name = self.name

        catalog_item_id = self.catalog_item_id

        unit = self.unit

        line_type: str | Unset = UNSET
        if not isinstance(self.line_type, Unset):
            line_type = self.line_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_part_id is not UNSET:
            field_dict["supplierPartId"] = supplier_part_id
        if name is not UNSET:
            field_dict["name"] = name
        if catalog_item_id is not UNSET:
            field_dict["catalogItemId"] = catalog_item_id
        if unit is not UNSET:
            field_dict["unit"] = unit
        if line_type is not UNSET:
            field_dict["lineType"] = line_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_part_id = d.pop("supplierPartId", UNSET)

        name = d.pop("name", UNSET)

        catalog_item_id = d.pop("catalogItemId", UNSET)

        unit = d.pop("unit", UNSET)

        _line_type = d.pop("lineType", UNSET)
        line_type: OrderConfirmationSubstituteLineType | Unset
        if isinstance(_line_type, Unset):
            line_type = UNSET
        else:
            line_type = check_order_confirmation_substitute_line_type(_line_type)

        order_confirmation_substitute = cls(
            supplier_part_id=supplier_part_id,
            name=name,
            catalog_item_id=catalog_item_id,
            unit=unit,
            line_type=line_type,
        )

        order_confirmation_substitute.additional_properties = d
        return order_confirmation_substitute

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
