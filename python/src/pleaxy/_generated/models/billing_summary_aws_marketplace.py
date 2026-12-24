from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingSummaryAwsMarketplace")


@_attrs_define
class BillingSummaryAwsMarketplace:
    """
    Attributes:
        regions_covered (float | Unset):
        ends_at (str | Unset):
    """

    regions_covered: float | Unset = UNSET
    ends_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        regions_covered = self.regions_covered

        ends_at = self.ends_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if regions_covered is not UNSET:
            field_dict["regionsCovered"] = regions_covered
        if ends_at is not UNSET:
            field_dict["endsAt"] = ends_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        regions_covered = d.pop("regionsCovered", UNSET)

        ends_at = d.pop("endsAt", UNSET)

        billing_summary_aws_marketplace = cls(
            regions_covered=regions_covered,
            ends_at=ends_at,
        )

        billing_summary_aws_marketplace.additional_properties = d
        return billing_summary_aws_marketplace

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
