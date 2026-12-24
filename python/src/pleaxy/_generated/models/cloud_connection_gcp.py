from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CloudConnectionGcp")


@_attrs_define
class CloudConnectionGcp:
    """
    Attributes:
        billing_account_id (str | Unset):
        provider_id (str | Unset):
    """

    billing_account_id: str | Unset = UNSET
    provider_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_account_id = self.billing_account_id

        provider_id = self.provider_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_account_id is not UNSET:
            field_dict["billingAccountId"] = billing_account_id
        if provider_id is not UNSET:
            field_dict["providerId"] = provider_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        billing_account_id = d.pop("billingAccountId", UNSET)

        provider_id = d.pop("providerId", UNSET)

        cloud_connection_gcp = cls(
            billing_account_id=billing_account_id,
            provider_id=provider_id,
        )

        cloud_connection_gcp.additional_properties = d
        return cloud_connection_gcp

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
