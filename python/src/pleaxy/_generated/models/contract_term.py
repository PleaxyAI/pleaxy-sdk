from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_commitment import AiCommitment
    from ..models.contract_term_ai import ContractTermAi
    from ..models.contract_term_credit_price import ContractTermCreditPrice
    from ..models.contract_usage_scope import ContractUsageScope


T = TypeVar("T", bound="ContractTerm")


@_attrs_define
class ContractTerm:
    """
    Attributes:
        id (str):
        description (str | Unset):
        max_unit_price (float | Unset):
        max_amount (float | Unset):
        currency (str | Unset):
        catalog_item_id (str | Unset):
        negotiated_unit_price (float | Unset):
        ai (ContractTermAi | Unset):
        discount_pct (float | Unset):
        commitment (AiCommitment | Unset):
        credit_price (ContractTermCreditPrice | Unset):
        usage (ContractUsageScope | Unset):
    """

    id: str
    description: str | Unset = UNSET
    max_unit_price: float | Unset = UNSET
    max_amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    catalog_item_id: str | Unset = UNSET
    negotiated_unit_price: float | Unset = UNSET
    ai: ContractTermAi | Unset = UNSET
    discount_pct: float | Unset = UNSET
    commitment: AiCommitment | Unset = UNSET
    credit_price: ContractTermCreditPrice | Unset = UNSET
    usage: ContractUsageScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        description = self.description

        max_unit_price = self.max_unit_price

        max_amount = self.max_amount

        currency = self.currency

        catalog_item_id = self.catalog_item_id

        negotiated_unit_price = self.negotiated_unit_price

        ai: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai, Unset):
            ai = self.ai.to_dict()

        discount_pct = self.discount_pct

        commitment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.commitment, Unset):
            commitment = self.commitment.to_dict()

        credit_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_price, Unset):
            credit_price = self.credit_price.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if max_unit_price is not UNSET:
            field_dict["maxUnitPrice"] = max_unit_price
        if max_amount is not UNSET:
            field_dict["maxAmount"] = max_amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if catalog_item_id is not UNSET:
            field_dict["catalogItemId"] = catalog_item_id
        if negotiated_unit_price is not UNSET:
            field_dict["negotiatedUnitPrice"] = negotiated_unit_price
        if ai is not UNSET:
            field_dict["ai"] = ai
        if discount_pct is not UNSET:
            field_dict["discountPct"] = discount_pct
        if commitment is not UNSET:
            field_dict["commitment"] = commitment
        if credit_price is not UNSET:
            field_dict["creditPrice"] = credit_price
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_commitment import AiCommitment
        from ..models.contract_term_ai import ContractTermAi
        from ..models.contract_term_credit_price import ContractTermCreditPrice
        from ..models.contract_usage_scope import ContractUsageScope

        d = dict(src_dict)
        id = d.pop("id")

        description = d.pop("description", UNSET)

        max_unit_price = d.pop("maxUnitPrice", UNSET)

        max_amount = d.pop("maxAmount", UNSET)

        currency = d.pop("currency", UNSET)

        catalog_item_id = d.pop("catalogItemId", UNSET)

        negotiated_unit_price = d.pop("negotiatedUnitPrice", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: ContractTermAi | Unset
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = ContractTermAi.from_dict(_ai)

        discount_pct = d.pop("discountPct", UNSET)

        _commitment = d.pop("commitment", UNSET)
        commitment: AiCommitment | Unset
        if isinstance(_commitment, Unset):
            commitment = UNSET
        else:
            commitment = AiCommitment.from_dict(_commitment)

        _credit_price = d.pop("creditPrice", UNSET)
        credit_price: ContractTermCreditPrice | Unset
        if isinstance(_credit_price, Unset):
            credit_price = UNSET
        else:
            credit_price = ContractTermCreditPrice.from_dict(_credit_price)

        _usage = d.pop("usage", UNSET)
        usage: ContractUsageScope | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = ContractUsageScope.from_dict(_usage)

        contract_term = cls(
            id=id,
            description=description,
            max_unit_price=max_unit_price,
            max_amount=max_amount,
            currency=currency,
            catalog_item_id=catalog_item_id,
            negotiated_unit_price=negotiated_unit_price,
            ai=ai,
            discount_pct=discount_pct,
            commitment=commitment,
            credit_price=credit_price,
            usage=usage,
        )

        contract_term.additional_properties = d
        return contract_term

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
