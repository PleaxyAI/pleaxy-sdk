from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReconciliationResultRecordsUsagePeriodsItem")


@_attrs_define
class ReconciliationResultRecordsUsagePeriodsItem:
    """
    Attributes:
        invoice_line (float | Unset):
        period (str | Unset):
    """

    invoice_line: float | Unset = UNSET
    period: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_line = self.invoice_line

        period = self.period

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_line is not UNSET:
            field_dict["invoice_line"] = invoice_line
        if period is not UNSET:
            field_dict["period"] = period

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoice_line = d.pop("invoice_line", UNSET)

        period = d.pop("period", UNSET)

        reconciliation_result_records_usage_periods_item = cls(
            invoice_line=invoice_line,
            period=period,
        )

        reconciliation_result_records_usage_periods_item.additional_properties = d
        return reconciliation_result_records_usage_periods_item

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
