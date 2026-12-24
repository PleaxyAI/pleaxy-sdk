from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_provider_credit_price_kind import (
    AiProviderCreditPriceKind,
    check_ai_provider_credit_price_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiProviderCreditPrice")


@_attrs_define
class AiProviderCreditPrice:
    """
    Attributes:
        amount (float | Unset):
        currency (str | Unset):
        kind (AiProviderCreditPriceKind | Unset):
    """

    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    kind: AiProviderCreditPriceKind | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency = self.currency

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: AiProviderCreditPriceKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_ai_provider_credit_price_kind(_kind)

        ai_provider_credit_price = cls(
            amount=amount,
            currency=currency,
            kind=kind,
        )

        ai_provider_credit_price.additional_properties = d
        return ai_provider_credit_price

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
