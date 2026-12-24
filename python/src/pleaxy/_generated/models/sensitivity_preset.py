from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensitivity_preset_minimums import SensitivityPresetMinimums


T = TypeVar("T", bound="SensitivityPreset")


@_attrs_define
class SensitivityPreset:
    """
    Attributes:
        spike_pct (float | Unset):
        pace_pct (float | Unset):
        min_amount (float | Unset):
        minimums (SensitivityPresetMinimums | Unset):
    """

    spike_pct: float | Unset = UNSET
    pace_pct: float | Unset = UNSET
    min_amount: float | Unset = UNSET
    minimums: SensitivityPresetMinimums | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        spike_pct = self.spike_pct

        pace_pct = self.pace_pct

        min_amount = self.min_amount

        minimums: dict[str, Any] | Unset = UNSET
        if not isinstance(self.minimums, Unset):
            minimums = self.minimums.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if spike_pct is not UNSET:
            field_dict["spikePct"] = spike_pct
        if pace_pct is not UNSET:
            field_dict["pacePct"] = pace_pct
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if minimums is not UNSET:
            field_dict["minimums"] = minimums

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sensitivity_preset_minimums import SensitivityPresetMinimums

        d = dict(src_dict)
        spike_pct = d.pop("spikePct", UNSET)

        pace_pct = d.pop("pacePct", UNSET)

        min_amount = d.pop("minAmount", UNSET)

        _minimums = d.pop("minimums", UNSET)
        minimums: SensitivityPresetMinimums | Unset
        if isinstance(_minimums, Unset):
            minimums = UNSET
        else:
            minimums = SensitivityPresetMinimums.from_dict(_minimums)

        sensitivity_preset = cls(
            spike_pct=spike_pct,
            pace_pct=pace_pct,
            min_amount=min_amount,
            minimums=minimums,
        )

        sensitivity_preset.additional_properties = d
        return sensitivity_preset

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
