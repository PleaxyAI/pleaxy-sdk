from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_directory_listing_regions_item import (
        SupplierDirectoryListingRegionsItem,
    )


T = TypeVar("T", bound="SupplierDirectoryListing")


@_attrs_define
class SupplierDirectoryListing:
    """
    Attributes:
        company_name (str | Unset):
        verified (bool | Unset):
        regions (list[SupplierDirectoryListingRegionsItem] | Unset):
        categories (list[str] | Unset):
        segments (list[str] | Unset):
        countries (list[str] | Unset):
        sponsored (bool | Unset):
        connection_id (str | Unset):
    """

    company_name: str | Unset = UNSET
    verified: bool | Unset = UNSET
    regions: list[SupplierDirectoryListingRegionsItem] | Unset = UNSET
    categories: list[str] | Unset = UNSET
    segments: list[str] | Unset = UNSET
    countries: list[str] | Unset = UNSET
    sponsored: bool | Unset = UNSET
    connection_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_name = self.company_name

        verified = self.verified

        regions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = []
            for regions_item_data in self.regions:
                regions_item = regions_item_data.to_dict()
                regions.append(regions_item)

        categories: list[str] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = self.categories

        segments: list[str] | Unset = UNSET
        if not isinstance(self.segments, Unset):
            segments = self.segments

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        sponsored = self.sponsored

        connection_id = self.connection_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if verified is not UNSET:
            field_dict["verified"] = verified
        if regions is not UNSET:
            field_dict["regions"] = regions
        if categories is not UNSET:
            field_dict["categories"] = categories
        if segments is not UNSET:
            field_dict["segments"] = segments
        if countries is not UNSET:
            field_dict["countries"] = countries
        if sponsored is not UNSET:
            field_dict["sponsored"] = sponsored
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_directory_listing_regions_item import (
            SupplierDirectoryListingRegionsItem,
        )

        d = dict(src_dict)
        company_name = d.pop("companyName", UNSET)

        verified = d.pop("verified", UNSET)

        _regions = d.pop("regions", UNSET)
        regions: list[SupplierDirectoryListingRegionsItem] | Unset = UNSET
        if _regions is not UNSET:
            regions = []
            for regions_item_data in _regions:
                regions_item = SupplierDirectoryListingRegionsItem.from_dict(
                    regions_item_data
                )

                regions.append(regions_item)

        categories = cast(list[str], d.pop("categories", UNSET))

        segments = cast(list[str], d.pop("segments", UNSET))

        countries = cast(list[str], d.pop("countries", UNSET))

        sponsored = d.pop("sponsored", UNSET)

        connection_id = d.pop("connectionId", UNSET)

        supplier_directory_listing = cls(
            company_name=company_name,
            verified=verified,
            regions=regions,
            categories=categories,
            segments=segments,
            countries=countries,
            sponsored=sponsored,
            connection_id=connection_id,
        )

        supplier_directory_listing.additional_properties = d
        return supplier_directory_listing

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
