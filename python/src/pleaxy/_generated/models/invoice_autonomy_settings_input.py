from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceAutonomySettingsInput")


@_attrs_define
class InvoiceAutonomySettingsInput:
    """
    Attributes:
        enabled (bool | Unset):
        max_auto_approve_amount (float | Unset):
    """

    enabled: bool | Unset = UNSET
    max_auto_approve_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        max_auto_approve_amount = self.max_auto_approve_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if max_auto_approve_amount is not UNSET:
            field_dict["maxAutoApproveAmount"] = max_auto_approve_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        max_auto_approve_amount = d.pop("maxAutoApproveAmount", UNSET)

        invoice_autonomy_settings_input = cls(
            enabled=enabled,
            max_auto_approve_amount=max_auto_approve_amount,
        )

        invoice_autonomy_settings_input.additional_properties = d
        return invoice_autonomy_settings_input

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
