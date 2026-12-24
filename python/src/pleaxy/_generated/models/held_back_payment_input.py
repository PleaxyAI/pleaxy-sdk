from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="HeldBackPaymentInput")


@_attrs_define
class HeldBackPaymentInput:
    """
    Attributes:
        payment_date (str): YYYY-MM-DD the amount was paid. Today at the latest.
        reference (str | Unset): The payment's reference, as your bank or ledger shows it. Up to 140 characters.
    """

    payment_date: str
    reference: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payment_date = self.payment_date

        reference = self.reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "paymentDate": payment_date,
            }
        )
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        payment_date = d.pop("paymentDate")

        reference = d.pop("reference", UNSET)

        held_back_payment_input = cls(
            payment_date=payment_date,
            reference=reference,
        )

        held_back_payment_input.additional_properties = d
        return held_back_payment_input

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
