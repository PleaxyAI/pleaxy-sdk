from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditFindingShortfallCharge")


@_attrs_define
class BillingAuditFindingShortfallCharge:
    """
    Attributes:
        start (str | Unset):
        end (str | Unset):
        committed (float | Unset):
        spend (float | Unset):
    """

    start: str | Unset = UNSET
    end: str | Unset = UNSET
    committed: float | Unset = UNSET
    spend: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start = self.start

        end = self.end

        committed = self.committed

        spend = self.spend

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if committed is not UNSET:
            field_dict["committed"] = committed
        if spend is not UNSET:
            field_dict["spend"] = spend

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start = d.pop("start", UNSET)

        end = d.pop("end", UNSET)

        committed = d.pop("committed", UNSET)

        spend = d.pop("spend", UNSET)

        billing_audit_finding_shortfall_charge = cls(
            start=start,
            end=end,
            committed=committed,
            spend=spend,
        )

        billing_audit_finding_shortfall_charge.additional_properties = d
        return billing_audit_finding_shortfall_charge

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
