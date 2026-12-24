from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_commitment_input import AiCommitmentInput
    from ..models.contract_ai_scope_input import ContractAiScopeInput
    from ..models.contract_usage_scope_input import ContractUsageScopeInput
    from ..models.credit_price_input import CreditPriceInput


T = TypeVar("T", bound="ContractTermInput")


@_attrs_define
class ContractTermInput:
    """
    Attributes:
        description (str):
        currency (str): ISO 4217, case-insensitive (stored uppercase). Must be the contract's currency.
        max_unit_price (float | Unset):
        max_amount (float | Unset):
        catalog_item_id (str | Unset): The supplier catalog item this term prices - an id from GET /catalog/browse/items
            for this contract's supplier.
        negotiated_unit_price (float | Unset): The agreed per-unit rate for `catalogItemId`, in this term's currency. A
            price, not a ceiling - requesters see it instead of the supplier's list price.
        ai (ContractAiScopeInput | Unset):
        discount_pct (float | Unset): Percent off the public rate card for what `ai` covers, e.g. 20 for 20% off list.
        commitment (AiCommitmentInput | Unset):
        credit_price (CreditPriceInput | Unset):
        usage (ContractUsageScopeInput | Unset):
    """

    description: str
    currency: str
    max_unit_price: float | Unset = UNSET
    max_amount: float | Unset = UNSET
    catalog_item_id: str | Unset = UNSET
    negotiated_unit_price: float | Unset = UNSET
    ai: ContractAiScopeInput | Unset = UNSET
    discount_pct: float | Unset = UNSET
    commitment: AiCommitmentInput | Unset = UNSET
    credit_price: CreditPriceInput | Unset = UNSET
    usage: ContractUsageScopeInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        currency = self.currency

        max_unit_price = self.max_unit_price

        max_amount = self.max_amount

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
                "description": description,
                "currency": currency,
            }
        )
        if max_unit_price is not UNSET:
            field_dict["maxUnitPrice"] = max_unit_price
        if max_amount is not UNSET:
            field_dict["maxAmount"] = max_amount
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
        from ..models.ai_commitment_input import AiCommitmentInput
        from ..models.contract_ai_scope_input import ContractAiScopeInput
        from ..models.contract_usage_scope_input import ContractUsageScopeInput
        from ..models.credit_price_input import CreditPriceInput

        d = dict(src_dict)
        description = d.pop("description")

        currency = d.pop("currency")

        max_unit_price = d.pop("maxUnitPrice", UNSET)

        max_amount = d.pop("maxAmount", UNSET)

        catalog_item_id = d.pop("catalogItemId", UNSET)

        negotiated_unit_price = d.pop("negotiatedUnitPrice", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: ContractAiScopeInput | Unset
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = ContractAiScopeInput.from_dict(_ai)

        discount_pct = d.pop("discountPct", UNSET)

        _commitment = d.pop("commitment", UNSET)
        commitment: AiCommitmentInput | Unset
        if isinstance(_commitment, Unset):
            commitment = UNSET
        else:
            commitment = AiCommitmentInput.from_dict(_commitment)

        _credit_price = d.pop("creditPrice", UNSET)
        credit_price: CreditPriceInput | Unset
        if isinstance(_credit_price, Unset):
            credit_price = UNSET
        else:
            credit_price = CreditPriceInput.from_dict(_credit_price)

        _usage = d.pop("usage", UNSET)
        usage: ContractUsageScopeInput | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = ContractUsageScopeInput.from_dict(_usage)

        contract_term_input = cls(
            description=description,
            currency=currency,
            max_unit_price=max_unit_price,
            max_amount=max_amount,
            catalog_item_id=catalog_item_id,
            negotiated_unit_price=negotiated_unit_price,
            ai=ai,
            discount_pct=discount_pct,
            commitment=commitment,
            credit_price=credit_price,
            usage=usage,
        )

        contract_term_input.additional_properties = d
        return contract_term_input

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
