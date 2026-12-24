from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderCommitment")


@_attrs_define
class ProviderCommitment:
    """
    Attributes:
        id (str):
        contract_id (str | Unset):
        category (str | Unset):
        type_ (str | Unset):
        description (str | Unset):
        issuer (str | Unset):
        provider (str | Unset):
        period_start (str | Unset):
        period_end (str | Unset):
        cost (float | Unset):
        currency (str | Unset):
        quantity (float | Unset):
        unit (str | Unset):
        status (str | Unset):
    """

    id: str
    contract_id: str | Unset = UNSET
    category: str | Unset = UNSET
    type_: str | Unset = UNSET
    description: str | Unset = UNSET
    issuer: str | Unset = UNSET
    provider: str | Unset = UNSET
    period_start: str | Unset = UNSET
    period_end: str | Unset = UNSET
    cost: float | Unset = UNSET
    currency: str | Unset = UNSET
    quantity: float | Unset = UNSET
    unit: str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        contract_id = self.contract_id

        category = self.category

        type_ = self.type_

        description = self.description

        issuer = self.issuer

        provider = self.provider

        period_start = self.period_start

        period_end = self.period_end

        cost = self.cost

        currency = self.currency

        quantity = self.quantity

        unit = self.unit

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if category is not UNSET:
            field_dict["category"] = category
        if type_ is not UNSET:
            field_dict["type"] = type_
        if description is not UNSET:
            field_dict["description"] = description
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if provider is not UNSET:
            field_dict["provider"] = provider
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if cost is not UNSET:
            field_dict["cost"] = cost
        if currency is not UNSET:
            field_dict["currency"] = currency
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        contract_id = d.pop("contractId", UNSET)

        category = d.pop("category", UNSET)

        type_ = d.pop("type", UNSET)

        description = d.pop("description", UNSET)

        issuer = d.pop("issuer", UNSET)

        provider = d.pop("provider", UNSET)

        period_start = d.pop("periodStart", UNSET)

        period_end = d.pop("periodEnd", UNSET)

        cost = d.pop("cost", UNSET)

        currency = d.pop("currency", UNSET)

        quantity = d.pop("quantity", UNSET)

        unit = d.pop("unit", UNSET)

        status = d.pop("status", UNSET)

        provider_commitment = cls(
            id=id,
            contract_id=contract_id,
            category=category,
            type_=type_,
            description=description,
            issuer=issuer,
            provider=provider,
            period_start=period_start,
            period_end=period_end,
            cost=cost,
            currency=currency,
            quantity=quantity,
            unit=unit,
            status=status,
        )

        provider_commitment.additional_properties = d
        return provider_commitment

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
