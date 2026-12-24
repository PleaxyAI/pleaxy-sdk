from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierRiskExpiringDocumentsDocumentsItem")


@_attrs_define
class SupplierRiskExpiringDocumentsDocumentsItem:
    """
    Attributes:
        label (str | Unset):
        expires_on (str | Unset):
        days_left (float | Unset):
    """

    label: str | Unset = UNSET
    expires_on: str | Unset = UNSET
    days_left: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        expires_on = self.expires_on

        days_left = self.days_left

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if expires_on is not UNSET:
            field_dict["expiresOn"] = expires_on
        if days_left is not UNSET:
            field_dict["daysLeft"] = days_left

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        label = d.pop("label", UNSET)

        expires_on = d.pop("expiresOn", UNSET)

        days_left = d.pop("daysLeft", UNSET)

        supplier_risk_expiring_documents_documents_item = cls(
            label=label,
            expires_on=expires_on,
            days_left=days_left,
        )

        supplier_risk_expiring_documents_documents_item.additional_properties = d
        return supplier_risk_expiring_documents_documents_item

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
