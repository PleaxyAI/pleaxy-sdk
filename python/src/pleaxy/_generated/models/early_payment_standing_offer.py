from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="EarlyPaymentStandingOffer")


@_attrs_define
class EarlyPaymentStandingOffer:
    """
    Attributes:
        percent (float | Unset):
        days_before_due (float | Unset):
        updated_at (str | Unset):
    """

    percent: float | Unset = UNSET
    days_before_due: float | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        days_before_due = self.days_before_due

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if percent is not UNSET:
            field_dict["percent"] = percent
        if days_before_due is not UNSET:
            field_dict["daysBeforeDue"] = days_before_due
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        percent = d.pop("percent", UNSET)

        days_before_due = d.pop("daysBeforeDue", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        early_payment_standing_offer = cls(
            percent=percent,
            days_before_due=days_before_due,
            updated_at=updated_at,
        )

        early_payment_standing_offer.additional_properties = d
        return early_payment_standing_offer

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
