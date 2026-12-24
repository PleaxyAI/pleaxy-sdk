from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_directory_listing import SupplierDirectoryListing


T = TypeVar("T", bound="SupplierDirectoryPage")


@_attrs_define
class SupplierDirectoryPage:
    """
    Attributes:
        suppliers (list[SupplierDirectoryListing] | Unset):
        total (float | Unset):
        next_offset (float | Unset):
    """

    suppliers: list[SupplierDirectoryListing] | Unset = UNSET
    total: float | Unset = UNSET
    next_offset: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        suppliers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.suppliers, Unset):
            suppliers = []
            for suppliers_item_data in self.suppliers:
                suppliers_item = suppliers_item_data.to_dict()
                suppliers.append(suppliers_item)

        total = self.total

        next_offset = self.next_offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if suppliers is not UNSET:
            field_dict["suppliers"] = suppliers
        if total is not UNSET:
            field_dict["total"] = total
        if next_offset is not UNSET:
            field_dict["nextOffset"] = next_offset

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_directory_listing import SupplierDirectoryListing

        d = dict(src_dict)
        _suppliers = d.pop("suppliers", UNSET)
        suppliers: list[SupplierDirectoryListing] | Unset = UNSET
        if _suppliers is not UNSET:
            suppliers = []
            for suppliers_item_data in _suppliers:
                suppliers_item = SupplierDirectoryListing.from_dict(suppliers_item_data)

                suppliers.append(suppliers_item)

        total = d.pop("total", UNSET)

        next_offset = d.pop("nextOffset", UNSET)

        supplier_directory_page = cls(
            suppliers=suppliers,
            total=total,
            next_offset=next_offset,
        )

        supplier_directory_page.additional_properties = d
        return supplier_directory_page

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
