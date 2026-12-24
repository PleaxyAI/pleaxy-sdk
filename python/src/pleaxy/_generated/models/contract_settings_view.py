from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractSettingsView")


@_attrs_define
class ContractSettingsView:
    """
    Attributes:
        default_tolerance_pct (float | Unset):
        acknowledgement_required (bool | Unset):
        version (float | Unset):
        updated_by (str | Unset):
        updated_at (str | Unset):
    """

    default_tolerance_pct: float | Unset = UNSET
    acknowledgement_required: bool | Unset = UNSET
    version: float | Unset = UNSET
    updated_by: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_tolerance_pct = self.default_tolerance_pct

        acknowledgement_required = self.acknowledgement_required

        version = self.version

        updated_by = self.updated_by

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_tolerance_pct is not UNSET:
            field_dict["defaultTolerancePct"] = default_tolerance_pct
        if acknowledgement_required is not UNSET:
            field_dict["acknowledgementRequired"] = acknowledgement_required
        if version is not UNSET:
            field_dict["version"] = version
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        default_tolerance_pct = d.pop("defaultTolerancePct", UNSET)

        acknowledgement_required = d.pop("acknowledgementRequired", UNSET)

        version = d.pop("version", UNSET)

        updated_by = d.pop("updatedBy", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        contract_settings_view = cls(
            default_tolerance_pct=default_tolerance_pct,
            acknowledgement_required=acknowledgement_required,
            version=version,
            updated_by=updated_by,
            updated_at=updated_at,
        )

        contract_settings_view.additional_properties = d
        return contract_settings_view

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
