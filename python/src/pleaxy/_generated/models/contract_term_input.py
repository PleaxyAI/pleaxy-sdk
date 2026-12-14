from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        max_unit_price (Union[Unset, float]):
        max_amount (Union[Unset, float]):
        catalog_item_id (Union[Unset, str]): The supplier catalog item this term prices - an id from GET
            /catalog/browse/items for this contract's supplier.
        negotiated_unit_price (Union[Unset, float]): The agreed per-unit rate for `catalogItemId`, in this term's
            currency. A price, not a ceiling - requesters see it instead of the supplier's list price.
        ai (Union[Unset, ContractAiScopeInput]):
        discount_pct (Union[Unset, float]): Percent off the public rate card for what `ai` covers, e.g. 20 for 20% off
            list.
        commitment (Union[Unset, AiCommitmentInput]):
        credit_price (Union[Unset, CreditPriceInput]):
        usage (Union[Unset, ContractUsageScopeInput]):
    """

    description: str
    currency: str
    max_unit_price: Union[Unset, float] = UNSET
    max_amount: Union[Unset, float] = UNSET
    catalog_item_id: Union[Unset, str] = UNSET
    negotiated_unit_price: Union[Unset, float] = UNSET
    ai: Union[Unset, "ContractAiScopeInput"] = UNSET
    discount_pct: Union[Unset, float] = UNSET
    commitment: Union[Unset, "AiCommitmentInput"] = UNSET
    credit_price: Union[Unset, "CreditPriceInput"] = UNSET
    usage: Union[Unset, "ContractUsageScopeInput"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        description = self.description

        currency = self.currency

        max_unit_price = self.max_unit_price

        max_amount = self.max_amount

        catalog_item_id = self.catalog_item_id

        negotiated_unit_price = self.negotiated_unit_price

        ai: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.ai, Unset):
            ai = self.ai.to_dict()

        discount_pct = self.discount_pct

        commitment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.commitment, Unset):
            commitment = self.commitment.to_dict()

        credit_price: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_price, Unset):
            credit_price = self.credit_price.to_dict()

        usage: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.ai_commitment_input import AiCommitmentInput
        from ..models.contract_ai_scope_input import ContractAiScopeInput
        from ..models.contract_usage_scope_input import ContractUsageScopeInput
        from ..models.credit_price_input import CreditPriceInput

        d = src_dict.copy()
        description = d.pop("description")

        currency = d.pop("currency")

        max_unit_price = d.pop("maxUnitPrice", UNSET)

        max_amount = d.pop("maxAmount", UNSET)

        catalog_item_id = d.pop("catalogItemId", UNSET)

        negotiated_unit_price = d.pop("negotiatedUnitPrice", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: Union[Unset, ContractAiScopeInput]
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = ContractAiScopeInput.from_dict(_ai)

        discount_pct = d.pop("discountPct", UNSET)

        _commitment = d.pop("commitment", UNSET)
        commitment: Union[Unset, AiCommitmentInput]
        if isinstance(_commitment, Unset):
            commitment = UNSET
        else:
            commitment = AiCommitmentInput.from_dict(_commitment)

        _credit_price = d.pop("creditPrice", UNSET)
        credit_price: Union[Unset, CreditPriceInput]
        if isinstance(_credit_price, Unset):
            credit_price = UNSET
        else:
            credit_price = CreditPriceInput.from_dict(_credit_price)

        _usage = d.pop("usage", UNSET)
        usage: Union[Unset, ContractUsageScopeInput]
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
