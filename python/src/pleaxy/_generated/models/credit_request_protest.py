from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestProtest")


@_attrs_define
class CreditRequestProtest:
    """
    Attributes:
        at (str | Unset):
        by_key (str | Unset):
        by_name (str | Unset):
        amount (float | Unset):
        payment_date (str | Unset):
        reference (str | Unset):
    """

    at: str | Unset = UNSET
    by_key: str | Unset = UNSET
    by_name: str | Unset = UNSET
    amount: float | Unset = UNSET
    payment_date: str | Unset = UNSET
    reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        by_key = self.by_key

        by_name = self.by_name

        amount = self.amount

        payment_date = self.payment_date

        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if by_key is not UNSET:
            field_dict["byKey"] = by_key
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if amount is not UNSET:
            field_dict["amount"] = amount
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = d.pop("at", UNSET)

        by_key = d.pop("byKey", UNSET)

        by_name = d.pop("byName", UNSET)

        amount = d.pop("amount", UNSET)

        payment_date = d.pop("paymentDate", UNSET)

        reference = d.pop("reference", UNSET)

        credit_request_protest = cls(
            at=at,
            by_key=by_key,
            by_name=by_name,
            amount=amount,
            payment_date=payment_date,
            reference=reference,
        )

        credit_request_protest.additional_properties = d
        return credit_request_protest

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
