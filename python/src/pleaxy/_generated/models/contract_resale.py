from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        formula (ContractResaleFormula | Unset):
        percent (float | Unset):
        fee (float | Unset):
        pass_credits (bool | Unset):
    """

    formula: ContractResaleFormula | Unset = UNSET
    percent: float | Unset = UNSET
    fee: float | Unset = UNSET
    pass_credits: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        formula: str | Unset = UNSET
        if not isinstance(self.formula, Unset):
            formula = self.formula

        percent = self.percent

        fee = self.fee

        pass_credits = self.pass_credits

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _formula = d.pop("formula", UNSET)
        formula: ContractResaleFormula | Unset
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
