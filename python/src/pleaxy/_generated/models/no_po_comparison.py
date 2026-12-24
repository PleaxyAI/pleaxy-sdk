from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="NoPoComparison")


@_attrs_define
class NoPoComparison:
    """
    Attributes:
        average (float | Unset):
        invoice_ids (list[str] | Unset):
        difference_pct (float | Unset):
        tolerance_pct (float | Unset):
        at (str | Unset):
    """

    average: float | Unset = UNSET
    invoice_ids: list[str] | Unset = UNSET
    difference_pct: float | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        average = self.average

        invoice_ids: list[str] | Unset = UNSET
        if not isinstance(self.invoice_ids, Unset):
            invoice_ids = self.invoice_ids

        difference_pct = self.difference_pct

        tolerance_pct = self.tolerance_pct

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if average is not UNSET:
            field_dict["average"] = average
        if invoice_ids is not UNSET:
            field_dict["invoiceIds"] = invoice_ids
        if difference_pct is not UNSET:
            field_dict["differencePct"] = difference_pct
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        average = d.pop("average", UNSET)

        invoice_ids = cast(list[str], d.pop("invoiceIds", UNSET))

        difference_pct = d.pop("differencePct", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        at = d.pop("at", UNSET)

        no_po_comparison = cls(
            average=average,
            invoice_ids=invoice_ids,
            difference_pct=difference_pct,
            tolerance_pct=tolerance_pct,
            at=at,
        )

        no_po_comparison.additional_properties = d
        return no_po_comparison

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
