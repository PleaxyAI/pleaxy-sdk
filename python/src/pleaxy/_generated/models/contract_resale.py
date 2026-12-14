from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_resale_formula import (
    ContractResaleFormula,
    check_contract_resale_formula,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractResale")


@_attrs_define
class ContractResale:
    """
    Attributes:
        formula (Union[Unset, ContractResaleFormula]):
        percent (Union[Unset, float]):
        fee (Union[Unset, float]):
        pass_credits (Union[Unset, bool]):
    """

    formula: Union[Unset, ContractResaleFormula] = UNSET
    percent: Union[Unset, float] = UNSET
    fee: Union[Unset, float] = UNSET
    pass_credits: Union[Unset, bool] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        formula: Union[Unset, str] = UNSET
        if not isinstance(self.formula, Unset):
            formula = self.formula

        percent = self.percent

        fee = self.fee

        pass_credits = self.pass_credits

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if formula is not UNSET:
            field_dict["formula"] = formula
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
        _formula = d.pop("formula", UNSET)
        formula: Union[Unset, ContractResaleFormula]
        if isinstance(_formula, Unset):
            formula = UNSET
        else:
            formula = check_contract_resale_formula(_formula)

        percent = d.pop("percent", UNSET)

        fee = d.pop("fee", UNSET)

        pass_credits = d.pop("passCredits", UNSET)

        contract_resale = cls(
            formula=formula,
            percent=percent,
            fee=fee,
            pass_credits=pass_credits,
        )

        contract_resale.additional_properties = d
        return contract_resale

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
