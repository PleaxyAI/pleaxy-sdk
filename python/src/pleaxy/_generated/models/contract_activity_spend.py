from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractActivitySpend")


@_attrs_define
class ContractActivitySpend:
    """
    Attributes:
        invoiced (float | Unset):
        currency (str | Unset):
        cap (float | Unset):
        tolerance_pct (float | Unset):
        other_currency_count (float | Unset):
    """

    invoiced: float | Unset = UNSET
    currency: str | Unset = UNSET
    cap: float | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    other_currency_count: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoiced = self.invoiced

        currency = self.currency

        cap = self.cap

        tolerance_pct = self.tolerance_pct

        other_currency_count = self.other_currency_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoiced is not UNSET:
            field_dict["invoiced"] = invoiced
        if currency is not UNSET:
            field_dict["currency"] = currency
        if cap is not UNSET:
            field_dict["cap"] = cap
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if other_currency_count is not UNSET:
            field_dict["otherCurrencyCount"] = other_currency_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoiced = d.pop("invoiced", UNSET)

        currency = d.pop("currency", UNSET)

        cap = d.pop("cap", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        other_currency_count = d.pop("otherCurrencyCount", UNSET)

        contract_activity_spend = cls(
            invoiced=invoiced,
            currency=currency,
            cap=cap,
            tolerance_pct=tolerance_pct,
            other_currency_count=other_currency_count,
        )

        contract_activity_spend.additional_properties = d
        return contract_activity_spend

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
