from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_resale_input_formula import (
    ContractResaleInputFormula,
    check_contract_resale_input_formula,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractResaleInput")


@_attrs_define
class ContractResaleInput:
    """
    Attributes:
        formula (ContractResaleInputFormula): How the reseller prices the usage: the public price less percent, its own
            cost plus percent (checked as a ceiling only), or the contract's usage terms.
        percent (Union[Unset, float]): The percentage off the public price (public_less) or on top of the reseller's
            cost (cost_plus), 0-100.
        fee (Union[Unset, float]): A fixed management fee per month, in the contract's currency.
        pass_credits (Union[Unset, bool]): Whether credits the provider gives on the buyer's usage must reach the
            buyer's invoice.
    """

    formula: ContractResaleInputFormula
    percent: Union[Unset, float] = UNSET
    fee: Union[Unset, float] = UNSET
    pass_credits: Union[Unset, bool] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        formula: str = self.formula

        percent = self.percent

        fee = self.fee

        pass_credits = self.pass_credits

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "formula": formula,
            }
        )
        if percent is not UNSET:
            field_dict["percent"] = percent
        if fee is not UNSET:
            field_dict["fee"] = fee
        if pass_credits is not UNSET:
            field_dict["passCredits"] = pass_credits

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        formula = check_contract_resale_input_formula(d.pop("formula"))

        percent = d.pop("percent", UNSET)

        fee = d.pop("fee", UNSET)

        pass_credits = d.pop("passCredits", UNSET)

        contract_resale_input = cls(
            formula=formula,
            percent=percent,
            fee=fee,
            pass_credits=pass_credits,
        )

        contract_resale_input.additional_properties = d
        return contract_resale_input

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
