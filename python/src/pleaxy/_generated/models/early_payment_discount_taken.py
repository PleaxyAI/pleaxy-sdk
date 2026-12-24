from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.early_payment_discount_taken_source import (
    EarlyPaymentDiscountTakenSource,
    check_early_payment_discount_taken_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="EarlyPaymentDiscountTaken")


@_attrs_define
class EarlyPaymentDiscountTaken:
    """
    Attributes:
        percent (float | Unset):
        amount (float | Unset):
        deadline (str | Unset):
        source (EarlyPaymentDiscountTakenSource | Unset):
    """

    percent: float | Unset = UNSET
    amount: float | Unset = UNSET
    deadline: str | Unset = UNSET
    source: EarlyPaymentDiscountTakenSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        amount = self.amount

        deadline = self.deadline

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if percent is not UNSET:
            field_dict["percent"] = percent
        if amount is not UNSET:
            field_dict["amount"] = amount
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        percent = d.pop("percent", UNSET)

        amount = d.pop("amount", UNSET)

        deadline = d.pop("deadline", UNSET)

        _source = d.pop("source", UNSET)
        source: EarlyPaymentDiscountTakenSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_early_payment_discount_taken_source(_source)

        early_payment_discount_taken = cls(
            percent=percent,
            amount=amount,
            deadline=deadline,
            source=source,
        )

        early_payment_discount_taken.additional_properties = d
        return early_payment_discount_taken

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
