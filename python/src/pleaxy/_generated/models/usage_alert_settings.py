from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.usage_alert_settings_sensitivity import (
    UsageAlertSettingsSensitivity,
    check_usage_alert_settings_sensitivity,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_alert_settings_minimums import UsageAlertSettingsMinimums


T = TypeVar("T", bound="UsageAlertSettings")


@_attrs_define
class UsageAlertSettings:
    """
    Attributes:
        enabled (bool | Unset):
        sensitivity (UsageAlertSettingsSensitivity | Unset):
        minimums (UsageAlertSettingsMinimums | Unset):
        updated_at (str | Unset):
        updated_by (str | Unset):
    """

    enabled: bool | Unset = UNSET
    sensitivity: UsageAlertSettingsSensitivity | Unset = UNSET
    minimums: UsageAlertSettingsMinimums | Unset = UNSET
    updated_at: str | Unset = UNSET
    updated_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        sensitivity: str | Unset = UNSET
        if not isinstance(self.sensitivity, Unset):
            sensitivity = self.sensitivity

        minimums: dict[str, Any] | Unset = UNSET
        if not isinstance(self.minimums, Unset):
            minimums = self.minimums.to_dict()

        updated_at = self.updated_at

        updated_by = self.updated_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if sensitivity is not UNSET:
            field_dict["sensitivity"] = sensitivity
        if minimums is not UNSET:
            field_dict["minimums"] = minimums
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.usage_alert_settings_minimums import UsageAlertSettingsMinimums

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _sensitivity = d.pop("sensitivity", UNSET)
        sensitivity: UsageAlertSettingsSensitivity | Unset
        if isinstance(_sensitivity, Unset):
            sensitivity = UNSET
        else:
            sensitivity = check_usage_alert_settings_sensitivity(_sensitivity)

        _minimums = d.pop("minimums", UNSET)
        minimums: UsageAlertSettingsMinimums | Unset
        if isinstance(_minimums, Unset):
            minimums = UNSET
        else:
            minimums = UsageAlertSettingsMinimums.from_dict(_minimums)

        updated_at = d.pop("updatedAt", UNSET)

        updated_by = d.pop("updatedBy", UNSET)

        usage_alert_settings = cls(
            enabled=enabled,
            sensitivity=sensitivity,
            minimums=minimums,
            updated_at=updated_at,
            updated_by=updated_by,
        )

        usage_alert_settings.additional_properties = d
        return usage_alert_settings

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
