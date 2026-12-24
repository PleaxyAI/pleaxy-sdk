from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefSavingsItem")


@_attrs_define
class RenewalBriefSavingsItem:
    """
    Attributes:
        currency (str | Unset):
        stopped (float | Unset):
        recovered (float | Unset):
        early_payment (float | Unset):
        saved (float | Unset):
    """

    currency: str | Unset = UNSET
    stopped: float | Unset = UNSET
    recovered: float | Unset = UNSET
    early_payment: float | Unset = UNSET
    saved: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        stopped = self.stopped

        recovered = self.recovered

        early_payment = self.early_payment

        saved = self.saved

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if stopped is not UNSET:
            field_dict["stopped"] = stopped
        if recovered is not UNSET:
            field_dict["recovered"] = recovered
        if early_payment is not UNSET:
            field_dict["earlyPayment"] = early_payment
        if saved is not UNSET:
            field_dict["saved"] = saved

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        stopped = d.pop("stopped", UNSET)

        recovered = d.pop("recovered", UNSET)

        early_payment = d.pop("earlyPayment", UNSET)

        saved = d.pop("saved", UNSET)

        renewal_brief_savings_item = cls(
            currency=currency,
            stopped=stopped,
            recovered=recovered,
            early_payment=early_payment,
            saved=saved,
        )

        renewal_brief_savings_item.additional_properties = d
        return renewal_brief_savings_item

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
